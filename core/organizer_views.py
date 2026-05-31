from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, Registration, Organization, Category, UserProfile


def organizer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        try:
            if request.user.profile.role != 'organizer':
                messages.error(request, 'Akses hanya untuk penyelenggara.')
                return redirect('home')
            _ = request.user.organization
        except:
            messages.error(request, 'Data organisasi tidak ditemukan.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


@organizer_required
def dashboard(request):
    org = request.user.organization
    events = org.events.all().order_by('-created_at')
    recent_regs = Registration.objects.filter(event__organization=org).select_related('user','event').order_by('-registered_at')[:8]
    return render(request, 'organizer/dashboard.html', {
        'org': org,
        'events': events,
        'total_events': events.count(),
        'total_regs': Registration.objects.filter(event__organization=org).count(),
        'pending_regs': Registration.objects.filter(event__organization=org, status='pending').count(),
        'approved_regs': Registration.objects.filter(event__organization=org, status='approved').count(),
        'recent_regs': recent_regs,
    })


@organizer_required
def events(request):
    org = request.user.organization
    events = org.events.all().select_related('category').order_by('-created_at')
    return render(request, 'organizer/events.html', {'org': org, 'events': events})


@organizer_required
def event_create(request):
    org = request.user.organization
    categories = Category.objects.filter(is_active=True)
    if not org.is_verified:
        messages.warning(request, '⚠️ Organisasi kamu belum terverifikasi. Event tidak akan tampil di publik sampai admin memverifikasi.')
    if request.method == 'POST':
        try:
            ev = Event(
                title=request.POST['title'], description=request.POST['description'],
                organization=org, location=request.POST['location'],
                start_date=request.POST['start_date'], end_date=request.POST['end_date'],
                registration_deadline=request.POST['registration_deadline'],
                max_volunteers=request.POST['max_volunteers'],
                requirements=request.POST.get('requirements',''), benefits=request.POST.get('benefits',''),
                status='open', is_published=True,
            )
            cat = request.POST.get('category')
            if cat: ev.category_id = cat
            if 'image' in request.FILES: ev.image = request.FILES['image']
            ev.save()
            messages.success(request, f'✅ Event "{ev.title}" berhasil dibuat!')
            return redirect('organizer_events')
        except Exception as e:
            messages.error(request, f'Gagal membuat event: {e}')
    return render(request, 'organizer/event_form.html', {'org': org, 'categories': categories})


@organizer_required
def event_edit(request, pk):
    org = request.user.organization
    ev = get_object_or_404(Event, pk=pk, organization=org)
    categories = Category.objects.filter(is_active=True)
    if request.method == 'POST':
        try:
            ev.title = request.POST['title']
            ev.description = request.POST['description']
            ev.location = request.POST['location']
            ev.start_date = request.POST['start_date']
            ev.end_date = request.POST['end_date']
            ev.registration_deadline = request.POST['registration_deadline']
            ev.max_volunteers = request.POST['max_volunteers']
            ev.status = request.POST.get('status', ev.status)
            ev.requirements = request.POST.get('requirements','')
            ev.benefits = request.POST.get('benefits','')
            cat = request.POST.get('category')
            ev.category_id = cat if cat else None
            if 'image' in request.FILES: ev.image = request.FILES['image']
            ev.save()
            messages.success(request, '✅ Event berhasil diperbarui!')
            return redirect('organizer_events')
        except Exception as e:
            messages.error(request, f'Gagal memperbarui event: {e}')
    return render(request, 'organizer/event_form.html', {'org': org, 'event': ev, 'categories': categories})


@organizer_required
def event_delete(request, pk):
    org = request.user.organization
    ev = get_object_or_404(Event, pk=pk, organization=org)
    if request.method == 'POST':
        title = ev.title
        ev.delete()
        messages.success(request, f'🗑️ Event "{title}" berhasil dihapus.')
        return redirect('organizer_events')
    return render(request, 'organizer/confirm_delete.html', {'object_name': 'Event', 'object_title': ev.title})


@organizer_required
def registrations(request):
    org = request.user.organization
    regs = Registration.objects.filter(event__organization=org).select_related('user','event').order_by('-registered_at')
    event_filter = request.GET.get('event','')
    status_filter = request.GET.get('status','')
    if event_filter: regs = regs.filter(event_id=event_filter)
    if status_filter: regs = regs.filter(status=status_filter)
    return render(request, 'organizer/registrations.html', {
        'org': org, 'registrations': regs,
        'events': org.events.all(),
    })


@organizer_required
def registration_update(request, pk, action):
    org = request.user.organization
    reg = get_object_or_404(Registration, pk=pk, event__organization=org)
    if action in ['approved','rejected','pending']:
        reg.status = action
        reg.save()
        label = {'approved':'diterima ✅','rejected':'ditolak ❌','pending':'dikembalikan ke menunggu'}.get(action,action)
        messages.success(request, f'Pendaftaran {reg.user.get_full_name() or reg.user.username} berhasil {label}.')
    return redirect(request.META.get('HTTP_REFERER','organizer_registrations'))


@organizer_required
def profile(request):
    org = request.user.organization
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        org.name = request.POST.get('name', org.name)
        org.description = request.POST.get('description','')
        org.email = request.POST.get('email', org.email)
        org.phone = request.POST.get('phone','')
        org.website = request.POST.get('website','')
        org.address = request.POST.get('address','')
        if 'logo' in request.FILES: org.logo = request.FILES['logo']
        if 'avatar' in request.FILES:
            profile.avatar = request.FILES['avatar']
            profile.save()
        org.save()
        messages.success(request, '✅ Profil organisasi berhasil diperbarui!')
        return redirect('organizer_profile')
    return render(request, 'organizer/profile.html', {'org': org, 'profile': profile})
