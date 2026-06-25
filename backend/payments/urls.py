from django.urls import path
from . import views

urlpatterns = [
    path('create-order/', views.create_order, name='payments-create-order'),
    path('verify/', views.verify_payment, name='payments-verify'),
    path('webhook/', views.razorpay_webhook, name='payments-webhook'),
    path('my-orders/', views.my_orders, name='payments-my-orders'),
    path('my-access/', views.my_access, name='payments-my-access'),
]
