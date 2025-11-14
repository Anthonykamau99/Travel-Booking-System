from django.urls import path
from . import views

urlpatterns = [
    path('make/', views.make_payment, name='make-payment'),
    path('success/<str:reference>/', views.payment_success, name='payment-success'),
    path('failed/', views.payment_failed, name='payment-failed'),
]