from django.urls import path
from . import views

urlpatterns = [
    # This empty path corresponds to the base URL (e.g., /en/ or /hi/)
    path('', views.home_view, name='home'),
]