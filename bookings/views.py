from django.shortcuts import render, get_object_or_404, redirect
from .models import Destination
from .forms import BookingForm

def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'bookings/destinations.html', {'destinations': destinations})

def book_destination(request, destination_id):
    destination = get_object_or_404(Destination, pk=destination_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.destination = destination
            booking.save()
            return render(request, 'bookings/booking_success.html', {'destination': destination})
    else:
        form = BookingForm()
    return render(request, 'bookings/book_destination.html', {
        'form': form,
        'destination': destination
    })
