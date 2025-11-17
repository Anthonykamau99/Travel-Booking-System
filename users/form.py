from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    travel_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'placeholder': 'dd/mm/yyyy'})
    )
    
    class Meta:
        model = Booking
        fields = ['full_name', 'email', 'phone', 'departure_location', 'travel_date', 'number_of_people']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter your phone number'}),
            'departure_location': forms.TextInput(attrs={'placeholder': 'Where are you travelling from?'}),
            'number_of_people': forms.NumberInput(attrs={'min': 1}),
        }