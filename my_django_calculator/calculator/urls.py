# calculator/urls.py

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.welcome_page, name='home'),                    # Welcome page for unauthenticated users
    path('calculator/', views.calculator_page, name='calculator'), # Calculator page (requires auth)
    path('calc', views.calc_api, name='calc'),                   # API endpoint
    path('login/', auth_views.LoginView.as_view(template_name='calculator/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),
]
