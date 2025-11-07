from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm
from django.contrib import messages  # मैसेज फ्रेमवर्क का उपयोग करेंगे


def contact_view(request):
    """
    कांटेक्ट फॉर्म को हैंडल करता है।
    फॉर्म सबमिट होने पर, डेटा सेव करता है और सफलता मैसेज दिखाता है।
    """
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # फॉर्म डेटा को डेटाबेस में सेव करें
            form.save()

            # मैसेज फ्रेमवर्क के माध्यम से सफलता संदेश दिखाएँ
            messages.success(request, "आपका संदेश सफलतापूर्वक भेज दिया गया है। हम जल्द ही आपसे संपर्क करेंगे!")

            # फॉर्म को साफ़ करने के लिए रीडायरेक्ट करें
            return redirect(reverse('contact:contact_us'))
    else:
        # GET रिक्वेस्ट: खाली फॉर्म दिखाएँ
        form = ContactForm()

    context = {
        'form': form,
        'page_title': "हमसे संपर्क करें"
    }
    return render(request, 'contact_us/contact_form.html', context)