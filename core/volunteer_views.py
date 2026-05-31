from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, Registration, UserProfile, SavedEvent


def volunteer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        try:
            if request.user.profile.role != 'volunteer':
                messages.error(request, 'Akses hanya untuk relawan.')
                return redirect('home')
        except:
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


@volunteer_required
def dashboard(request):
    regs = Registration.objects.filter(user=request.user).select_related('event','event__organization').order_by('-registered_at')
    open_events = Event.objects.filter(status='open', is_published=True).order_by('-created_at')[:4]
    return render(request, 'volunteer/dashboard.html', {
        'registrations': regs,
        'open_events': open_events,
        'total': regs.count(),
        'approved': regs.filter(status='approved').count(),
        'pending': regs.filter(status='pending').count(),
        'rejected': regs.filter(status='rejected').count(),
    })


@volunteer_required
def registrations(request):
    regs = Registration.objects.filter(user=request.user).select_related('event','event__organization').order_by('-registered_at')
    status_filter = request.GET.get('status','')
    if status_filter:
        regs = regs.filter(status=status_filter)
    return render(request, 'volunteer/registrations.html', {'registrations': regs})


@volunteer_required
def cancel_registration(request, pk):
    reg = get_object_or_404(Registration, pk=pk, user=request.user)
    if reg.status == 'pending':
        reg.status = 'cancelled'
        reg.save()
        messages.success(request, 'Pendaftaran berhasil dibatalkan.')
    else:
        messages.error(request, 'Pendaftaran tidak dapat dibatalkan.')
    return redirect('volunteer_registrations')


@volunteer_required
def saved_events(request):
    saved = SavedEvent.objects.filter(user=request.user).select_related('event','event__organization','event__category').order_by('-saved_at')
    return render(request, 'volunteer/saved_events.html', {'saved_events': saved})


@volunteer_required
def profile(request):
    prof, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name','')
        request.user.last_name = request.POST.get('last_name','')
        request.user.email = request.POST.get('email','')
        request.user.save()
        prof.bio = request.POST.get('bio','')
        prof.phone = request.POST.get('phone','')
        prof.skills = request.POST.get('skills','')
        prof.city = request.POST.get('city','')
        if 'avatar' in request.FILES:
            prof.avatar = request.FILES['avatar']
        prof.save()
        messages.success(request, '✅ Profil berhasil diperbarui!')
        return redirect('volunteer_profile')
    return render(request, 'volunteer/profile.html', {'profile': prof})
