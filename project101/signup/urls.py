# signup/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.user_signup, name='user_signup'),
    path('success/', views.success_page, name='success_page'),
]