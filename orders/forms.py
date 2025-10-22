from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    new_customer_name = forms.CharField(
        max_length=255,
        label="Customer Name",
        widget=forms.TextInput(attrs={
            'class': 'w-full px-3 py-2 rounded bg-gray-900 border border-gray-700 text-white',
            'placeholder': 'Enter customer name'
        })
    )

    class Meta:
        model = Order
        fields = ['new_customer_name', 'status', 'total_amount', 'remaining_amount', 'note']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'w-full px-3 py-2 rounded bg-gray-900 border border-gray-700 text-white'
            }),
            'total_amount': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 rounded bg-gray-900 border border-gray-700 text-white',
                'step': '0.01'
            }),
            'remaining_amount': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 rounded bg-gray-900 border border-gray-700 text-white',
                'step': '0.01'
            }),
            'note': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 rounded bg-gray-900 border border-gray-700 text-white',
                'rows': 3
            }),
        }
