# filters.py
import django_filters
from django import forms
from .models import Ticket

STATUS_CHOICES = [
    ('', 'All'),  # allow blank for 'any status'
    ('open', 'Open'),
    ('closed', 'Closed'),
    ('pending', 'Pending'),
]

class TicketFilter(django_filters.FilterSet):
    subject = django_filters.CharFilter(
        lookup_expr='icontains',
        label='',
        widget=forms.TextInput(attrs={
            'placeholder': 'Search by subject...',
            'class': 'form-control',
        })
    )
    status = django_filters.ChoiceFilter(
        choices=STATUS_CHOICES,
        label='',
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Ticket
        fields = ['subject', 'status']
