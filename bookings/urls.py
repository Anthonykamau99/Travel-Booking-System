from django.urls import path
from . import views

urlpatterns = [
    path('', views.destination_list, name='destination_list'),
    path('book/<int:destination_id>/', views.book_destination, name='book_destination'),
    
]
