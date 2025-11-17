from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Booking, Destination
from .forms import BookingForm

def home(request):
    destinations = Destination.objects.all()
    return render(request, 'home.html', {'destinations': destinations})

def booking_form(request, destination_id):
    destination = Destination.objects.get(id=destination_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.destination = destination
            booking.save()
            messages.success(request, 'Booking submitted successfully!')
            return redirect('booking_success', booking_id=booking.id)
    else:
        form = BookingForm()
    
    return render(request, 'booking_form.html', {
        'form': form,
        'destination': destination
    })

def booking_success(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    return render(request, 'booking_success.html', {'booking': booking})