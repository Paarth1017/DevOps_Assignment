from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from .models import CustomUser
from django.views.decorators.http import require_http_methods
import logging

logger = logging.getLogger(__name__)

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            messages.error(request, 'Username and password required.')
            return render(request, 'login/login.html')

        try:
            user = CustomUser.objects.get(username=username)
            if check_password(password, user.password):
                request.session['username'] = username
                return redirect('home')
            else:
                messages.error(request, 'Invalid credentials.')
        except CustomUser.DoesNotExist:
            messages.error(request, 'User does not exist.')
        except Exception as e:
            logger.error(f"Login error: {str(e)}")
            messages.error(request, 'Login error occurred.')

    return render(request, 'login/login.html')

@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        if not all([username, password, confirm_password]):
            messages.error(request, 'All fields required.')
            return render(request, 'login/register.html')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'login/register.html')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'login/register.html')

        try:
            hashed_password = make_password(password)
            CustomUser.objects.create(username=username, password=hashed_password)
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        except Exception as e:
            logger.error(f"Registration error: {str(e)}")
            messages.error(request, 'Registration error.')

    return render(request, 'login/register.html')

def home_view(request):
    if 'username' not in request.session:
        return redirect('login')
    username = request.session['username']
    return render(request, 'login/home.html', {'username': username})

def logout_view(request):
    request.session.flush()
    return redirect('login')
