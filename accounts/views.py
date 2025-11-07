from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


def accounts_home(request):
    def account_home(request):
        return render(request, 'accounts/account_home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}! 🎉")
            return redirect('accounts:profile')  # 👈 Redirect to profile page
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid username or password!'})
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully!")
    return redirect('accounts:login')

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if not username or not email or not password1 or not password2:
            messages.error(request, "सभी फ़ील्ड आवश्यक हैं!")
            return redirect('accounts:signup')  # <--- POST-Redirect-GET

        if password1 != password2:
            messages.error(request, "पासवर्ड मेल नहीं खाते हैं!")
            return redirect('accounts:signup')  # <--- POST-Redirect-GET

        if User.objects.filter(username=username).exists():
            messages.error(request, "यूजरनेम पहले से मौजूद है!")
            return redirect('accounts:signup')  # <--- POST-Redirect-GET

        if User.objects.filter(email=email).exists():
            messages.error(request, "ईमेल पहले से पंजीकृत है!")
            return redirect('accounts:signup')  # <--- POST-Redirect-GET

        # --- क्रिएशन लॉजिक ---
        user = User.objects.create_user(username=username, email=email, password=password1)
        # user.save() को create_user में निहित (implicit) रूप से कॉल किया जाता है, इसलिए इसकी आवश्यकता नहीं है।

        messages.success(request, "अकाउंट सफलतापूर्वक बनाया गया! कृपया लॉग इन करें।")
        return redirect('accounts:login')  # 'login' आपके login URL का नाम है

    return render(request, 'accounts/signup.html')


@login_required
def profile_view(request):
    user = request.user
    context = {
        'username': user.username,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'date_joined': user.date_joined,
    }
    return render(request, 'accounts/profile.html', context)