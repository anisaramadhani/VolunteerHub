from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from core.models import UserProfile, Organization


def login_view(request):
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username','').strip(), password=request.POST.get('password',''))
        if user:
            if hasattr(user, 'profile') and user.profile.is_banned:
                messages.error(request, 'Akun kamu telah diblokir. Hubungi admin.')
                return render(request, 'accounts/login.html')
            login(request, user)
            return redirect(request.GET.get('next','') or _redirect_url(user))
        messages.error(request, 'Username atau password salah.')
    return render(request, 'accounts/login.html')


def register_view(request):
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)
    if request.method == 'POST':
        username = request.POST.get('username','').strip()
        email = request.POST.get('email','').strip()
        password1 = request.POST.get('password1','')
        password2 = request.POST.get('password2','')
        role = request.POST.get('role','volunteer')
        first_name = request.POST.get('first_name','').strip()
        last_name = request.POST.get('last_name','').strip()

        if not all([username, email, password1]):
            messages.error(request, 'Semua field wajib diisi.')
            return render(request, 'accounts/register.html')
        if password1 != password2:
            messages.error(request, 'Password tidak cocok.')
            return render(request, 'accounts/register.html')
        if len(password1) < 8:
            messages.error(request, 'Password minimal 8 karakter.')
            return render(request, 'accounts/register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username sudah digunakan.')
            return render(request, 'accounts/register.html')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email sudah terdaftar.')
            return render(request, 'accounts/register.html')

        user = User.objects.create_user(username=username, email=email, password=password1, first_name=first_name, last_name=last_name)
        UserProfile.objects.create(user=user, role=role)

        if role == 'organizer':
            org_name = request.POST.get('org_name','').strip() or f'Organisasi {username}'
            Organization.objects.create(user=user, name=org_name, description='', email=email, is_verified=False)

        login(request, user)
        messages.success(request, f'Selamat datang, {first_name or username}! Akun berhasil dibuat.')
        return redirect(_redirect_url(user))
    return render(request, 'accounts/register.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Kamu berhasil keluar. Sampai jumpa! 👋')
    return redirect('home')


def _redirect_url(user):
    if user.is_staff: return 'admin_dashboard'
    try:
        if user.profile.role == 'organizer': return 'organizer_dashboard'
    except: pass
    return 'volunteer_dashboard'


def _redirect_by_role(user):
    return redirect(_redirect_url(user))
