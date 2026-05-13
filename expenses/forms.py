# forms.py lets us create HTML forms directly from our model
# ModelForm automatically creates form fields from the Expense model
from django import forms
from .models import Expense


class ExpenseForm(forms.ModelForm):
    """
    A form for creating and editing an Expense.
    Django will automatically generate fields for:
    title, amount, category, and date
    """

    class Meta:
        # Tell Django which model this form is based on
        model = Expense

        # Which fields to show in the form
        fields = ['title', 'amount', 'category', 'date']

        # widgets let us customize how each field looks in HTML
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',        # Bootstrap styling class
                'placeholder': 'e.g. Lunch at cafe'
            }),

            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 150.00'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control',        # Shows as a dropdown
            }),

            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'                  # Shows a date picker in browser
            }),
        }

        # labels are the text shown above each field in the form
        labels = {
            'title':    'Expense Title',
            'amount':   'Amount Spent',
            'category': 'Category',
            'date':     'Date of Expense',
        }

        # help_texts are small hints shown below each field
        help_texts = {
            'title':  'Enter a short name for the expense.',
            'amount': 'Enter the amount in rupees (e.g. 250.00).',
            'date':   'Select the date when this expense occurred.',
        }