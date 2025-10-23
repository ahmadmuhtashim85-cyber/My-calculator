from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth import get_user_model
from django.views.decorators.http import require_http_methods
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .forms import CustomUserCreationForm

User = get_user_model()


@require_http_methods(["GET", "POST"])
def logout_view(request):
    """Custom logout view with proper redirect"""
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f'Goodbye, {username}! You have been logged out successfully.')
    return redirect('home')


def welcome_page(request):
    """Welcome page for unauthenticated users"""
    if request.user.is_authenticated:
        return redirect('calculator')
    return render(request, 'calculator/welcome.html')

@login_required
def calculator_page(request):
    """Render the calculator page - requires authentication"""
    return render(request, 'calculator/Index.html')


def signup_view(request):
    """Handle user registration"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('calculator')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'calculator/signup.html', {'form': form})


@api_view(["POST"])
@permission_classes([IsAuthenticated])  # user must be logged in with Token
def calc_api(request):
    try:
        a = float(request.data.get("a"))
        b = float(request.data.get("b"))
        op = request.data.get("op")

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                return Response({"error": "Division by zero not allowed"},
                                status=status.HTTP_400_BAD_REQUEST)
            result = a / b
        else:
            return Response({"error": "Unknown operation"},
                            status=status.HTTP_400_BAD_REQUEST)

        return Response({"result": result}, status=status.HTTP_200_OK)

    except (ValueError, KeyError, TypeError):
        return Response({"error": "Invalid input"},
                        status=status.HTTP_400_BAD_REQUEST)
