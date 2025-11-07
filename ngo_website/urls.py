from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from home_app import views as home_views
from donations import views as donation_views

urlpatterns = [
    # ✅ Admin Panel
    path('admin/', admin.site.urls),
    path('', home_views.home_view, name='home'),  # ✅ Root URL
    path('home/', home_views.home_view, name='home_page'),
    path('donate/', include('donations.urls')),
    path('accounts/', include('accounts.urls')),
    path('contact-us/', include('contact.urls')),

    path('', home_views.home_view, name='home'),

    # ✅ Language switcher (for multi-language support)
    path('i18n/', include('django.conf.urls.i18n')),
]

# ✅ All user-facing URLs with language prefix (/en/, /hi/, etc.)
urlpatterns += i18n_patterns(
    # 🏠 Home Page
    path('', home_views.home_view, name='home'),
    path('home/', home_views.home_view, name='home_page'),

    # 💰 Donation App
    path('donate/', include('donations.urls')),

    # 📬 Contact Page
    path('contact-us/', include('contact.urls')),

    # 👤 Accounts
    path('accounts/', include('accounts.urls')),

    # 🎉 Events
    path('events/', include('events.urls')),

    # 🧰 Management Panel
    path('panel/', include('management_panel.urls')),
)