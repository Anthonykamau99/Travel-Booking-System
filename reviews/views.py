from django.shortcuts import render, redirect, get_object_or_404
from .forms import ReviewForm
from .models import Review
from bookings.models import Booking

def review_list(request):
    reviews = Review.objects.select_related('user','booking').order_by('-created_at')
    return render(request, 'reviews/review_list.html', {'reviews': reviews})

def review_detail(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    return render(request, 'reviews/review_detail.html', {'review': review})

def add_review(request, booking_id=None):
    """
    If booking_id is provided, link the new review to that booking.
    """
    booking = None
    if booking_id:
        booking = get_object_or_404(Booking, pk=booking_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            if booking:
                review.booking = booking
            
            # Set logged-in user automatically
            if request.user.is_authenticated:
                review.user = request.user

            review.save()

           
            if booking:
                return redirect('/bookings/')
            return redirect('review_list')

    else:
        form = ReviewForm(initial={'booking': booking.id if booking else None})

    return render(request, 'reviews/add_review.html', {
        'form': form,
        'booking': booking
    })
