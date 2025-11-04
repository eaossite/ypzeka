from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UserProfile

def index(request):
    """
    Ana sayfayı render eden view.
    """
    return render(request, 'theme/index.html')

def register(request):
    """
    Kayıt sayfasını render eden view.
    """
    return render(request, 'theme/register.html')

def login_view(request):
    """
    Giriş sayfasını render eden view.
    """
    return render(request, 'theme/login.html')

@login_required
def dashboard(request):
    """
    Kullanıcının rolüne göre ilgili kontrol panelini yönlendirir.
    """
    try:
        user_profile = request.user.profile
        if user_profile.role == 'DIETITIAN':
            return redirect('dietitian_dashboard')
        elif user_profile.role == 'CLIENT':
            return redirect('client_dashboard')
    except UserProfile.DoesNotExist:
        # Profil henüz oluşturulmamışsa veya bir hata varsa ana sayfaya yönlendir.
        return redirect('home')

@login_required
def dietitian_dashboard(request):
    """
    Diyetisyen kontrol panelini render eder.
    """
    # Rol kontrolü: Sadece diyetisyenler erişebilmeli.
    if request.user.profile.role != 'DIETITIAN':
        return redirect('home')
    return render(request, 'theme/dietitian_dashboard.html')

@login_required
def client_dashboard(request):
    """
    Danışan kontrol panelini render eder.
    """
    # Rol kontrolü: Sadece danışanlar erişebilmeli.
    if request.user.profile.role != 'CLIENT':
        return redirect('home')
    return render(request, 'theme/client_dashboard.html')
