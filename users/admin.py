from django.contrib import admin
from .models import Destination, Booking

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'destination', 'travel_date', 'number_of_people']
    list_filter = ['destination', 'travel_date']
    search_fields = ['full_name', 'email']