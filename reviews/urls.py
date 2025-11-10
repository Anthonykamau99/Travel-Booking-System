
from django.urls import path
from . import views

urlpatterns = [
    path('', views.review_list, name='review_list'),
    path('<int:review_id>/', views.review_detail, name='review_detail'),
    path('add/', views.add_review, name='add_review'),
    path('add/<int:booking_id>/', views.add_review, name='add_review_for_booking'),
    path('<int:pk>/', views.review_detail, name='review_detail'),
]
