from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .forms import CustomUserCreationForm
from django.utils import timezone
import json

@method_decorator(csrf_exempt, name='dispatch')

class SignUpView(View):
    def post(self, request):
        data = json.loads(request.body)
        form = CustomUserCreationForm(data)
        if form.is_valid():
            form.save()

            request.session['remember_me'] = data.get('remember_me', False)
            return JsonResponse({'redirect_url': '/login/'})
        
        return JsonResponse({'errors': form.errors}, status=400)

class LoginView(View):
    def post(self, request):
        data = json.loads(request.body)
        form = AuthenticationForm(request, data)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            request.session['login_time'] = timezone.now().isoformat()

            # Get Remember Me from login data instead of signup session
            remember = data.get('remember_me', False)
            expiry_seconds = 86400 if remember else 900
            request.session.set_expiry(expiry_seconds)
            request.session['expiry_seconds'] = expiry_seconds

            return JsonResponse({'redirect_url': '/welcome/'})
        return JsonResponse({'errors': form.errors}, status=400)

def welcome_page(request):
    expiry_seconds = request.session.get('expiry_seconds', 0)

    if expiry_seconds:
        if expiry_seconds == 86400:
            message = "Your session will expire after 24 hours."
        elif expiry_seconds == 900:
            message = "Your session will expire after 15 minutes."
        else:
            message = "Your session expiry time is unknown."
    else:
        message = "Welcome! But your session is expired."

    return render(request, 'welcome.html', {
        'message': message,
        'expiry_seconds': expiry_seconds
    })


def login_page(request):
    return render(request, 'login.html')

def signup_page(request):
    return render(request, 'signup.html')


