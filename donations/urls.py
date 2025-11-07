from django.urls import path
from . import views

urlpatterns = [
    # डोनेशन फॉर्म दिखाने के लिए URL
    path('', views.donation_form_view, name='donation_form'),

    # Razorpay ऑर्डर बनाने के लिए AJAX endpoint
    path('donate/create_order/', views.create_razorpay_order, name='create_razorpay_order'),

    # Razorpay भुगतान प्रतिक्रिया को हैंडल करने के लिए URL
    path('donate/callback/', views.handle_razorpay_callback, name='razorpay_callback'),

    #पेमेंट वेरिफिकेशन के लिए(AJAX POST)
    path('donate/verify_payment/', views.verify_payment, name='verify_payment'),

    # भुगतान की सफलता और रसीद दिखाने के लिए URL
    path('donate/success/<str:receipt_id>/', views.donation_success, name='donation_success'),

    # भुगतान विफल होने पर URL
    path('donate/failure/', views.donation_failure, name='donation_failure'),

    # 4. सफलता/रसीद पेज (आपको यह व्यू बनाना होगा)
    path('donate/receipt/<int:donation_id>/', views.receipt_view, name='receipt'),
]