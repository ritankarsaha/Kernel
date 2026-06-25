from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Order, CourseAccess


@admin.register(Order)
class OrderAdmin(ModelAdmin):
    list_display = ['user', 'course_type', 'course_name', 'amount_display', 'status', 'created_at', 'paid_at']
    list_filter = ['status', 'course_type']
    search_fields = ['user__email', 'course_name', 'razorpay_order_id', 'razorpay_payment_id']
    readonly_fields = [
        'razorpay_order_id', 'razorpay_payment_id', 'razorpay_signature',
        'created_at', 'paid_at', 'amount_inr',
    ]
    ordering = ['-created_at']

    def has_add_permission(self, request):
        return False


@admin.register(CourseAccess)
class CourseAccessAdmin(ModelAdmin):
    list_display = ['user', 'course_type', 'course_id', 'order', 'granted_at']
    list_filter = ['course_type']
    search_fields = ['user__email']
    readonly_fields = ['granted_at']
    raw_id_fields = ['order']
