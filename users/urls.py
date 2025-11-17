from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/<int:destination_id>/', views.booking_form, name='booking_form'),
    path('booking-success/<int:booking_id>/', views.booking_success, name='booking_success'),
]