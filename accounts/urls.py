from django.urls import path
from django.shortcuts import redirect
from . import views  # Assuming login_view and signup_view are here

app_name = 'accounts'

urlpatterns = [

    path('', lambda request: redirect('accounts:login')),  # 👈 Default redirect

    path('', views.accounts_home, name='accounts_home'),
    # Full URL: /accounts/login/
    path('login/', views.login_view, name='login'),

    # Full URL: /accounts/signup/
    path('signup/', views.signup_view, name='signup'),

    # Add other account-related paths (e.g., logout, password reset) here
    path('profile/', views.profile_view, name='profile'),

    path('logout/', views.logout_view, name='logout'),

]