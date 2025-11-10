# reviews/forms.py
from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    rating = forms.IntegerField(
        min_value=0,
        max_value=5,
        widget=forms.NumberInput(attrs={
            'min': '0',
            'max': '5',
            'step': '1'
        }),
        help_text='Please enter a rating between 0 and 5.'
    )
    
    class Meta:
        model = Review
        fields = ['rating', 'comment', 'booking']  
        widgets = {
            'booking': forms.HiddenInput(),
            'comment': forms.Textarea(attrs={
                'rows': 5
            }),
        }
    
    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if rating is None:
            return rating
        if rating < 0:
            raise forms.ValidationError('Rating cannot be less than 0.')
        if rating > 5:
            raise forms.ValidationError('Rating cannot be greater than 5.')
        return rating
