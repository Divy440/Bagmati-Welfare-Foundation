from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    """
    ContactMessage मॉडल पर आधारित फॉर्म।
    """
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'आपका नाम'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'ईमेल पता'}),
            'subject': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'संदेश का विषय'}),
            'message': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'आपका संदेश...', 'rows': 4}),
        }