import os
from pathlib import Path
# 1. अनुवाद समर्थित भाषाओं को परिभाषित करें
from django.utils.translation import gettext_lazy as _

DEBUG = True

STATIC_URL = 'static/'

ALLOWED_HOSTS = ['*']

LOGIN_REDIRECT_URL = '/profile/'

ROOT_URLCONF = 'ngo_website.urls'

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'your-secret-key'


MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

INSTALLED_APPS = [
    'django.contrib.admin', # <--- Make sure this line is here
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'home_app',
    'events',
    #'management',
    # ... your custom apps go here
    'donations',  # <--- ADD THIS LINE
    # 'donations.apps.DonationsConfig', # Use this if 'donations' doesn't work
    'contact',
    'django_extensions',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',  # Fixes E410
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Fixes E408
    'django.contrib.messages.middleware.MessageMiddleware',   # Fixes E409
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

RAZORPAY_KEY_ID = 'rzp_test_RcW3XVSlYRrtpk'# अपनी Razorpay Key ID यहां बदलें
RAZORPAY_KEY_SECRET ='Z4Yp1Gnph1v6sPNB3NDOX67V'  # अपनी Razorpay Ky Secret यहां बदलें

LANGUAGES = [
    ('en', _('English')),
    ('hi', _('Hindi')),
]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


LOCALE_PATHS = [
    os.path.join(BASE_DIR, 'locale'),
]

# 3. I18N और L10N को सक्षम करें
USE_I18N = True
USE_L10N = True

# 4. मिडिलवेयर में अनुवाद प्रोसेसर जोड़ें (Django 4.0+ के लिए आवश्यक)
MIDDLEWARE = [
    # 1. Django Security Middleware (usually first)
    'django.middleware.security.SecurityMiddleware',

    # 2. Session Middleware (E410, Admin/Auth के लिए आवश्यक)
    'django.contrib.sessions.middleware.SessionMiddleware',

    # 3. Locale Middleware (भाषा अनुवाद के लिए)
    'django.middleware.locale.LocaleMiddleware',

    # 4. Common Middleware
    'django.middleware.common.CommonMiddleware',

    # 5. CSRF Middleware
    'django.middleware.csrf.CsrfViewMiddleware',

    # 6. Authentication Middleware (E408, Admin के लिए आवश्यक)
    'django.contrib.auth.middleware.AuthenticationMiddleware',

    # 7. Messages Middleware (E409, Admin/Forms के लिए आवश्यक)
    'django.contrib.messages.middleware.MessageMiddleware',

    # 8. Clickjacking Middleware
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

### B. `ngo_website/urls.py` में बदलाव

'''URL को भाषा के आधार पर रूट करने के लिए `i18n_patterns` का उपयोग करें।


http://googleusercontent.com/immersive_entry_chip/6

अब आपका Django एप्लिकेशन `hi/donate/` और `en/donate/` जैसे URL को सपोर्ट करेगा!'''