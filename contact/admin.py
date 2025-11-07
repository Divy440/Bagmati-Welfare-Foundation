from django.contrib import admin
from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """
    एडमिन पैनल में ContactMessage मॉडल के प्रदर्शन को कॉन्फ़िगर करता है।
    """
    # लिस्ट व्यू में दिखाई देने वाले फ़ील्ड
    list_display = ('name', 'email', 'subject', 'received_at', 'was_responded')

    # फ़िल्टर करने की सुविधा
    list_filter = ('received_at', 'was_responded')

    # खोजने की सुविधा
    search_fields = ('name', 'email', 'subject', 'message')

    # केवल पढ़ने के लिए फ़ील्ड
    readonly_fields = ('name', 'email', 'subject', 'message', 'received_at')