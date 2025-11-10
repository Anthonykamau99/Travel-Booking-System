# reviews/models.py
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.contrib.auth.models import User
from bookings.models import Booking

phone_validator = RegexValidator(
    regex=r'^[0-9]+$',
    message='Phone number must contain only digits.'
)

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='reviews')
    phone = models.CharField(
        max_length=15, 
        default='0000000000',
        validators=[phone_validator],
        help_text='Phone number must contain only digits (10-15 digits).'
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    rating = models.IntegerField(
        validators=[
            MinValueValidator(0, message='Rating cannot be less than 0.'),
            MaxValueValidator(5, message='Rating cannot be greater than 5.')
        ]
    )
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Show booking id if present for clarity
        if self.booking:
            return f"{self.user.username} - {self.rating}/5 (Booking {self.booking.id})"
        return f"{self.user.username} - {self.rating}/5"
