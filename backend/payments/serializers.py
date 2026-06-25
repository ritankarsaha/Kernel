from rest_framework import serializers
from .models import Order, CourseAccess


class OrderSerializer(serializers.ModelSerializer):
    amount_display = serializers.CharField(read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'course_type', 'course_id', 'course_name',
            'amount_inr', 'amount_display', 'status',
            'razorpay_order_id', 'razorpay_payment_id',
            'created_at', 'paid_at',
        ]
        read_only_fields = fields


class CourseAccessSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseAccess
        fields = ['id', 'course_type', 'course_id', 'granted_at']
        read_only_fields = fields
