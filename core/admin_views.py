from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Count
from .models import Event, Category, Organization, Registration, UserProfile


@staff_member_required
def dashboard(request):
    return render(request, 'admin_panel/dashboard.html', {
        'total_events': Event.objects.count(),
        'total_open': Event.objects.filter(status='open').count(),
        'total_regs': Registration.objects.count(),
        'total_volunteers': UserProfile.objects.filter(role='volunteer').count(),
        'total_organizers': UserProfile.objects.filter(role='organizer').count(),
        'total_orgs': Organization.objects.count(),
        'pending_orgs': Organization.objects.filter(is_verified=False).count(),
        'recent_events': Event.objects.select_related('organization').order_by('-created_at')[:6],
        'recent_regs': Registration.objects.select_related('user','event').order_by('-registered_at')[:8],
    })


# ── EVENTS ──────────────────────────────────────────────
@staff_member_required
def events(request):
    evs = Event.objects.select_related('organization','category').order_by('-created_at')
    q = request.GET.get('q','')
    status = request.GET.get('status','')
    if q: evs = evs.filter(title__icontains=q)
    if status: evs = evs.filter(status=status)
    return render(request, 'admin_panel/events.html', {'events': evs})


@staff_member_required
def event_create(request):
    # Batasi admin (staff) tidak bisa membuat event
    if request.user.is_staff:
        messages.error(request, "Admin tidak diperbolehkan membuat event. Silakan login sebagai organisasi/yayasan.")
        return redirect('admin_events')
    orgs = Organization.objects.filter(is_active=True)
    cats = Category.objects.filter(is_active=True)
    if request.method == 'POST':
        try:
            ev = Event(
                title=request.POST['title'], description=request.POST['description'],
                organization_id=request.POST['organization'], location=request.POST['location'],
                start_date=request.POST['start_date'], end_date=request.POST['end_date'],
                registration_deadline=request.POST['registration_deadline'],
                max_volunteers=request.POST['max_volunteers'],
                status=request.POST.get('status','open'),
                requirements=request.POST.get('requirements',''), benefits=request.POST.get('benefits',''),
                is_featured='is_featured' in request.POST,
                is_published='is_published' in request.POST,
            )
            cat = request.POST.get('category')
            if cat: ev.category_id = cat
            if 'image' in request.FILES: ev.image = request.FILES['image']
            ev.save()
            messages.success(request, f'✅ Event "{ev.title}" berhasil dibuat!')
            return redirect('admin_events')
        except Exception as e:
            messages.error(request, f'Gagal: {e}')
    return render(request, 'admin_panel/event_form.html', {'organizations': orgs, 'categories': cats})


@staff_member_required
def event_edit(request, pk):
    ev = get_object_or_404(Event, pk=pk)
    orgs = Organization.objects.filter(is_active=True)
    cats = Category.objects.filter(is_active=True)
    if request.method == 'POST':
        try:
            ev.title = request.POST['title']
            ev.description = request.POST['description']
            ev.organization_id = request.POST['organization']
            ev.location = request.POST['location']
            ev.start_date = request.POST['start_date']
            ev.end_date = request.POST['end_date']
            ev.registration_deadline = request.POST['registration_deadline']
            ev.max_volunteers = request.POST['max_volunteers']
            ev.status = request.POST.get('status', ev.status)
            ev.requirements = request.POST.get('requirements','')
            ev.benefits = request.POST.get('benefits','')
            ev.is_featured = 'is_featured' in request.POST
            ev.is_published = 'is_published' in request.POST
            cat = request.POST.get('category')
            ev.category_id = cat if cat else None
            if 'image' in request.FILES: ev.image = request.FILES['image']
            ev.save()
            messages.success(request, '✅ Event berhasil diperbarui!')
            return redirect('admin_events')
        except Exception as e:
            messages.error(request, f'Gagal: {e}')
    return render(request, 'admin_panel/event_form.html', {'event': ev, 'organizations': orgs, 'categories': cats})


@staff_member_required
def event_delete(request, pk):
    ev = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        title = ev.title
        ev.delete()
        messages.success(request, f'🗑️ Event "{title}" dihapus.')
        return redirect('admin_events')
    return render(request, 'admin_panel/confirm_delete.html', {'object_name': 'Event', 'object_title': ev.title, 'cancel_url': '/admin/events/'})


# ── ORGANIZATIONS ────────────────────────────────────────
@staff_member_required
def organizations(request):
    orgs = Organization.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/organizations.html', {'organizations': orgs})


@staff_member_required
def organization_create(request):
    if request.method == 'POST':
        try:
            org = Organization(
                name=request.POST['name'], description=request.POST['description'],
                email=request.POST['email'], phone=request.POST.get('phone',''),
                website=request.POST.get('website',''), address=request.POST.get('address',''),
                is_verified='is_verified' in request.POST,
            )
            if 'logo' in request.FILES: org.logo = request.FILES['logo']
            org.save()
            messages.success(request, f'✅ Organisasi "{org.name}" berhasil ditambahkan!')
            return redirect('admin_organizations')
        except Exception as e:
            messages.error(request, f'Gagal: {e}')
    return render(request, 'admin_panel/organization_form.html')


@staff_member_required
def organization_edit(request, pk):
    org = get_object_or_404(Organization, pk=pk)
    if request.method == 'POST':
        try:
            org.name = request.POST['name']
            org.description = request.POST['description']
            org.email = request.POST['email']
            org.phone = request.POST.get('phone','')
            org.website = request.POST.get('website','')
            org.address = request.POST.get('address','')
            org.is_verified = 'is_verified' in request.POST
            org.is_active = 'is_active' in request.POST
            if 'logo' in request.FILES: org.logo = request.FILES['logo']
            org.save()
            messages.success(request, '✅ Organisasi berhasil diperbarui!')
            return redirect('admin_organizations')
        except Exception as e:
            messages.error(request, f'Gagal: {e}')
    return render(request, 'admin_panel/organization_form.html', {'org': org})


@staff_member_required
def organization_delete(request, pk):
    org = get_object_or_404(Organization, pk=pk)
    if request.method == 'POST':
        name = org.name
        org.delete()
        messages.success(request, f'🗑️ Organisasi "{name}" dihapus.')
        return redirect('admin_organizations')
    return render(request, 'admin_panel/confirm_delete.html', {'object_name': 'Organisasi', 'object_title': org.name, 'cancel_url': '/admin/organizations/'})


@staff_member_required
def organization_verify(request, pk):
    org = get_object_or_404(Organization, pk=pk)
    org.is_verified = not org.is_verified
    org.save()
    status = 'diverifikasi ✅' if org.is_verified else 'batal diverifikasi'
    messages.success(request, f'Organisasi "{org.name}" berhasil {status}.')
    return redirect(request.META.get('HTTP_REFERER', 'admin_organizations'))


# ── CATEGORIES ───────────────────────────────────────────
@staff_member_required
def categories(request):
    cats = Category.objects.all().order_by('name')
    if request.method == 'POST':
        if request.POST.get('action') == 'create':
            try:
                Category.objects.create(
                    name=request.POST['name'], icon=request.POST.get('icon','🌱'),
                    description=request.POST.get('description',''),
                )
                messages.success(request, '✅ Kategori berhasil ditambahkan!')
            except Exception as e:
                messages.error(request, f'Gagal: {e}')
        return redirect('admin_categories')
    return render(request, 'admin_panel/categories.html', {'categories': cats})


@staff_member_required
def category_delete(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        name = cat.name
        cat.delete()
        messages.success(request, f'🗑️ Kategori "{name}" dihapus.')
        return redirect('admin_categories')
    return render(request, 'admin_panel/confirm_delete.html', {'object_name': 'Kategori', 'object_title': cat.name, 'cancel_url': '/admin/categories/'})


# ── REGISTRATIONS ────────────────────────────────────────
@staff_member_required
def registrations(request):
    regs = Registration.objects.select_related('user','event','event__organization').order_by('-registered_at')
    status = request.GET.get('status','')
    event_id = request.GET.get('event','')
    if status: regs = regs.filter(status=status)
    if event_id: regs = regs.filter(event_id=event_id)
    return render(request, 'admin_panel/registrations.html', {
        'registrations': regs, 'events': Event.objects.all().order_by('title'),
    })


@staff_member_required
def registration_update(request, pk, action):
    reg = get_object_or_404(Registration, pk=pk)
    if action in ['approved','rejected','pending','cancelled']:
        reg.status = action
        reg.save()
        messages.success(request, f'Status pendaftaran diperbarui.')
    return redirect(request.META.get('HTTP_REFERER', 'admin_registrations'))


# ── USERS ────────────────────────────────────────────────
@staff_member_required
def volunteers(request):
    profiles = UserProfile.objects.filter(role='volunteer').select_related('user').order_by('-user__date_joined')
    return render(request, 'admin_panel/volunteers.html', {'profiles': profiles})


@staff_member_required
def organizers(request):
    profiles = UserProfile.objects.filter(role='organizer').select_related('user').order_by('-user__date_joined')
    return render(request, 'admin_panel/organizers.html', {'profiles': profiles})


@staff_member_required
def user_toggle_ban(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    profile.is_banned = not profile.is_banned
    profile.save()
    profile.user.is_active = not profile.is_banned
    profile.user.save()
    status = 'diblokir' if profile.is_banned else 'diaktifkan kembali'
    messages.success(request, f'Pengguna {profile.user.username} berhasil {status}.')
    return redirect(request.META.get('HTTP_REFERER', 'admin_volunteers'))
