import hashlib
import hmac

import razorpay
from django.conf import settings
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import Order, CourseAccess
from .serializers import OrderSerializer, CourseAccessSerializer


def _razorpay_client():
    return razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def _resolve_course(course_type, course_id):
    """Return (display_name, price_inr) or (None, None) if not found."""
    if course_type == 'crypto_course':
        from crypto.models import CryptoCourse
        try:
            c = CryptoCourse.objects.get(pk=course_id, is_active=True)
            return c.display_name, c.price_inr
        except CryptoCourse.DoesNotExist:
            return None, None

    if course_type == 'warroom_program':
        from warroom.models import Program
        try:
            p = Program.objects.get(pk=course_id, is_active=True)
            return p.display_name, p.price_inr
        except Program.DoesNotExist:
            return None, None

    return None, None


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    """
    Step 1 of checkout: create a Razorpay order.

    Request body: { "course_type": "crypto_course", "course_id": 3 }
    Response:     { razorpay_order_id, razorpay_key_id, amount_paise, currency, course_name }
    """
    course_type = request.data.get('course_type')
    course_id = request.data.get('course_id')
    if not course_type or not course_id:
        return Response({'error': 'course_type and course_id are required'}, status=400)

    try:
        course_id = int(course_id)
    except (TypeError, ValueError):
        return Response({'error': 'course_id must be an integer'}, status=400)

    if CourseAccess.objects.filter(
        user=request.user, course_type=course_type, course_id=course_id,
    ).exists():
        return Response({'error': 'you already have access to this course'}, status=400)

    course_name, price_inr = _resolve_course(course_type, course_id)
    if not course_name:
        return Response({'error': 'course not found'}, status=404)

    client = _razorpay_client()
    rp_order = client.order.create({
        'amount': price_inr * 100,
        'currency': 'INR',
        'receipt': f'u{request.user.id}_{course_type}_{course_id}',
        'payment_capture': 1,
    })

    order = Order.objects.create(
        user=request.user,
        course_type=course_type,
        course_id=course_id,
        course_name=course_name,
        amount_inr=price_inr,
        razorpay_order_id=rp_order['id'],
    )

    return Response({
        'order_db_id': order.id,
        'razorpay_order_id': rp_order['id'],
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
        'amount_paise': price_inr * 100,
        'currency': 'INR',
        'course_name': course_name,
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_payment(request):
    """
    Step 2 of checkout: verify Razorpay signature and grant course access.

    Request body: { razorpay_order_id, razorpay_payment_id, razorpay_signature }
    """
    rp_order_id = request.data.get('razorpay_order_id', '')
    rp_payment_id = request.data.get('razorpay_payment_id', '')
    rp_signature = request.data.get('razorpay_signature', '')

    if not all([rp_order_id, rp_payment_id, rp_signature]):
        return Response(
            {'error': 'razorpay_order_id, razorpay_payment_id, razorpay_signature required'},
            status=400,
        )

    try:
        order = Order.objects.get(
            razorpay_order_id=rp_order_id,
            user=request.user,
            status='pending',
        )
    except Order.DoesNotExist:
        return Response({'error': 'order not found or already processed'}, status=404)

    # HMAC-SHA256 signature check
    msg = f'{rp_order_id}|{rp_payment_id}'.encode()
    expected = hmac.new(
        settings.RAZORPAY_KEY_SECRET.encode(), msg, hashlib.sha256,
    ).hexdigest()

    if not hmac.compare_digest(expected, rp_signature):
        order.status = 'failed'
        order.save(update_fields=['status'])
        return Response({'error': 'payment verification failed'}, status=400)

    order.status = 'paid'
    order.razorpay_payment_id = rp_payment_id
    order.razorpay_signature = rp_signature
    order.paid_at = timezone.now()
    order.save(update_fields=['status', 'razorpay_payment_id', 'razorpay_signature', 'paid_at'])

    CourseAccess.objects.get_or_create(
        user=request.user,
        course_type=order.course_type,
        course_id=order.course_id,
        defaults={'order': order},
    )

    return Response({
        'status': 'paid',
        'course_type': order.course_type,
        'course_id': order.course_id,
        'course_name': order.course_name,
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def razorpay_webhook(request):
    """
    Async webhook from Razorpay — backup path for when the frontend verify call fails.
    Configure this URL in Razorpay Dashboard → Developer → Webhooks.
    Event to enable: payment.captured
    """
    webhook_secret = getattr(settings, 'RAZORPAY_WEBHOOK_SECRET', '')
    if webhook_secret:
        sig = request.headers.get('X-Razorpay-Signature', '')
        expected = hmac.new(
            webhook_secret.encode(), request.body, hashlib.sha256,
        ).hexdigest()
        if not hmac.compare_digest(expected, sig):
            return Response({'error': 'invalid signature'}, status=400)

    event = request.data.get('event')
    if event != 'payment.captured':
        return Response({'status': 'ignored'})

    payment = request.data.get('payload', {}).get('payment', {}).get('entity', {})
    rp_order_id = payment.get('order_id', '')
    rp_payment_id = payment.get('id', '')

    try:
        order = Order.objects.get(razorpay_order_id=rp_order_id, status='pending')
    except Order.DoesNotExist:
        return Response({'status': 'ok'})

    order.status = 'paid'
    order.razorpay_payment_id = rp_payment_id
    order.paid_at = timezone.now()
    order.save(update_fields=['status', 'razorpay_payment_id', 'paid_at'])

    CourseAccess.objects.get_or_create(
        user=order.user,
        course_type=order.course_type,
        course_id=order.course_id,
        defaults={'order': order},
    )

    return Response({'status': 'ok'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return Response(OrderSerializer(orders, many=True).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_access(request):
    accesses = CourseAccess.objects.filter(user=request.user)
    return Response(CourseAccessSerializer(accesses, many=True).data)
