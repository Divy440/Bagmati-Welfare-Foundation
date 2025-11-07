from django.shortcuts import get_object_or_404
import hmac
import hashlib
import razorpay
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Donation
import json


def home_view(request):
    return render(request, "home.html")


# Razorpay क्लाइंट को इनिशियलाइज़ करें
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def receipt_view(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    return render(request, 'donations/receipt.html', {'donation': donation})

def donation_form_view(request):
    """डोनेशन फॉर्म पेज को रेंडर करता है"""
    context = {
        'RAZORPAY_KEY_ID': settings.RAZORPAY_KEY_ID,
        'NGO_NAME': 'आपकी संस्था का नाम',  # यहां अपनी संस्था का नाम बदलें
        'NGO_LOGO_URL': 'https://placehold.co/100x100/1E3A8A/FFFFFF?text=NGO'  # यहां अपनी लोगो URL बदलें
    }
    return render(request, 'donations/donation_form.html', context)


@csrf_exempt
def create_razorpay_order(request):
    """
    फ्रंटएंड से डेटा प्राप्त करता है और Razorpay में एक नया ऑर्डर बनाता है।
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            amount = int(float(data.get('amount')) * 100)  # Razorpay पैसे (paisa) में राशि लेता है

            # 🟢 अस्थायी Donation रिकॉर्ड बनाएं (unique order_id के साथ)
            temp_donation = Donation.objects.create(
                donor_name=data.get('donor_name', 'Anonymous'),
                donor_email=data.get('donor_email', 'no-reply@ngo.org'),
                donor_phone=data.get('donor_phone'),
                amount=amount / 100,
                donation_type=data.get('donation_type', 'General'),
                payment_id='TEMP_PAYMENT_ID',
                order_id=f"TEMP_{Donation.objects.count()+1}",  # 🔥 यूनिक अस्थायी ID
                is_successful=False,
            )

            # 🟢 Razorpay ऑर्डर बनाएं
            order_data = {
                "amount": amount,
                "currency": "INR",
                "receipt": f"Receipt_{temp_donation.pk}",
                "payment_capture": "1"
            }

            razorpay_order = client.order.create(data=order_data)

            # 🟢 Razorpay Order ID को Django DB में अपडेट करें
            temp_donation.order_id = razorpay_order['id']
            temp_donation.save()

            return JsonResponse({
                'order_id': razorpay_order['id'],
                'amount': amount,
                'key_id': settings.RAZORPAY_KEY_ID,
                'donation_pk': temp_donation.pk
            })

        except Exception as e:
            print(f"Error creating Razorpay order: {e}")
            return JsonResponse({'error': str(e)}, status=400)

    return HttpResponseBadRequest("Invalid request method.")

@csrf_exempt
def handle_razorpay_callback(request):
    """
    Razorpay से भुगतान प्रतिक्रिया (response) को हैंडल करता है और रसीद जारी करता है।
    """
    if request.method == 'POST':
        try:
            response = request.POST
            razorpay_payment_id = response.get('razorpay_payment_id')
            razorpay_order_id = response.get('razorpay_order_id')
            razorpay_signature = response.get('razorpay_signature')
            donation_pk = response.get('donation_pk')

            # 1. Razorpay Signature Verification
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            }

            # Razorpay की उपयोगिता का उपयोग करके सिग्नेचर सत्यापित करें
            client.utility.verify_payment_signature(params_dict)

            # 2. Update the Donation Record and Issue Receipt
            donation = Donation.objects.get(pk=donation_pk, order_id=razorpay_order_id)
            donation.payment_id = razorpay_payment_id
            donation.is_successful = True
            donation.save()

            # Note: Receipt is automatically generated via the save method of Donation model.

            # 3. Redirect to a Success Page
            # रसीद संख्या प्राप्त करें (जो save() method में जनरेट हुई थी)
            receipt_number = donation.receipt.receipt_number

            # सफलता पेज पर रसीद संख्या के साथ रीडायरेक्ट करें
            return redirect('donation_success', receipt_id=receipt_number)

        except Donation.DoesNotExist:
            return HttpResponseBadRequest("Donation Record Not Found.")
        except Exception as e:
            # यदि सिग्नेचर सत्यापित नहीं होता है या कोई अन्य त्रुटि होती है
            print(f"Razorpay Verification Failed: {e}")
            return redirect('donation_failure')

    return HttpResponseBadRequest("Invalid request method.")


def donation_success(request, receipt_id):
    """सफल दान के बाद रसीद दिखाएं"""
    try:
        receipt = Donation.objects.get(receipt__receipt_number=receipt_id).receipt
        context = {
            'receipt': receipt,
        }
        return render(request, 'donations/donation_receipt.html', context)
    except Donation.DoesNotExist:
        return redirect('donation_form')


def donation_failure(request):
    """भुगतान विफल होने पर पेज"""
    return render(request, 'donations/donation_failure.html')



@csrf_exempt
def verify_payment(request):
    """
    Razorpay से payment success के बाद signature verify करता है।
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            razorpay_order_id = data.get('razorpay_order_id')
            razorpay_payment_id = data.get('razorpay_payment_id')
            razorpay_signature = data.get('razorpay_signature')
            donation_pk = data.get('donation_pk')

            # Signature Generate करें
            generated_signature = hmac.new(
                bytes(settings.RAZORPAY_KEY_SECRET, 'utf-8'),
                bytes(razorpay_order_id + "|" + razorpay_payment_id, 'utf-8'),
                hashlib.sha256
            ).hexdigest()

            if generated_signature == razorpay_signature:
                # Payment Verified ✅
                donation = Donation.objects.get(pk=donation_pk)
                donation.payment_id = razorpay_payment_id
                donation.is_successful = True
                donation.save()

                return JsonResponse({'status': 'Payment Verified Successfully'})
            else:
                # Signature mismatch ❌
                return JsonResponse({'error': 'Invalid Signature'}, status=400)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return HttpResponseBadRequest("Invalid Request Method")

