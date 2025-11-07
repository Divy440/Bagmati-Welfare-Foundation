from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    received_at = models.DateTimeField(auto_now_add=True)
    was_responded = models.BooleanField(default=False, verbose_name="प्रतिक्रिया दी गई?")

    def __str__(self):
        return f"Message from {self.name} on {self.received_at.strftime('%Y-%m-%d')}"