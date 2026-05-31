from django import forms
from .models import DateInvitation

class InvitationForm(forms.ModelForm):

    class Meta:
        model = DateInvitation

        fields = [
            'accepted',
            'date_choice',
            'food_choice',
            'restaurant',
            'message'
        ]

        widgets = {
            'date_choice': forms.DateInput(
                attrs={'type': 'date'}
            )
        }