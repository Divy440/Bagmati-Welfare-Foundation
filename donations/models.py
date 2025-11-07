from django.db import models
import uuid


class Donation(models.Model):
    """
    दान (Donation) का रिकॉर्ड रखने के लिए मॉडल।
    """
    # दानकर्ता का विवरण
    donor_name = models.CharField(max_length=255, default="Anonymous")
    donor_email = models.EmailField()
    donor_phone = models.CharField(max_length=15, null=True, blank=True)

    # दान का विवरण
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    donation_type = models.CharField(max_length=50, default="General")

    # पेमेंट का विवरण
    order_id = models.CharField(max_length=100, unique=True, null=True, blank=True)  # Razorpay Order ID
    payment_id = models.CharField(max_length=100, null=True, blank=True)  # Razorpay Payment ID

    # स्थिति
    is_successful = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    # रसीद विवरण
    receipt_number = models.CharField(max_length=50, unique=True, null=True, blank=True)

    def __str__(self):
        return f"Donation by {self.donor_name} - {self.amount}"

    def save(self, *args, **kwargs):
        """
        रसीद संख्या (Receipt Number) को स्वचालित रूप से जनरेट करता है।
        """
        if self.is_successful and not self.receipt_number:
            # यहां रसीद संख्या जनरेट करें (जैसे, तारीख + यूनिक आईडी)
            self.receipt_number = f"NGO-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    # चूंकि आपकी views.py में donation.receipt.receipt_number का उपयोग हो रहा था,
    # हमने इसे सीधे Donation मॉडल में जोड़ दिया है,
    # ताकि कॉम्प्लेक्स Receipt मॉडल की आवश्यकता न हो।
    @property
    def receipt(self):
        """views.py में receipt ऑब्जेक्ट की आवश्यकता को पूरा करने के लिए।"""
        return self