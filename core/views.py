from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from .models import Event, Category, Organization, Registration, UserProfile, SavedEvent


# ── PUBLIC VIEWS ─────────────────────────────────────────

def home(request):
    featured = Event.objects.filter(status='open', is_published=True).select_related('organization','category').order_by('-is_featured', '-created_at')[:6]
    categories = Category.objects.filter(is_active=True)
    stats = {
        'total_events': Event.objects.filter(is_published=True).count(),
        'total_volunteers': UserProfile.objects.filter(role='volunteer').count(),
        'total_orgs': Organization.objects.filter(is_verified=True).count(),
    }
    return render(request, 'public/home.html', {'featured_events': featured, 'categories': categories, **stats})


def event_list(request):
    events = Event.objects.filter(is_published=True).select_related('organization','category').order_by('-created_at')
    categories = Category.objects.filter(is_active=True)
    q = request.GET.get('q','')
    cat = request.GET.get('category','')
    status = request.GET.get('status','')
    loc = request.GET.get('location','')
    if q:
        events = events.filter(Q(title__icontains=q)|Q(description__icontains=q)|Q(location__icontains=q)|Q(organization__name__icontains=q))
    if cat:
        events = events.filter(category_id=cat)
    if status:
        events = events.filter(status=status)
    if loc:
        events = events.filter(location__icontains=loc)
    return render(request, 'public/event_list.html', {'events': events, 'categories': categories})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk, is_published=True)
    user_reg = None
    is_saved = False
    if request.user.is_authenticated:
        user_reg = Registration.objects.filter(user=request.user, event=event).first()
        is_saved = SavedEvent.objects.filter(user=request.user, event=event).exists()
    return render(request, 'public/event_detail.html', {'event': event, 'user_reg': user_reg, 'is_saved': is_saved})


@login_required
def event_apply(request, pk):
    event = get_object_or_404(Event, pk=pk, is_published=True)
    if not event.is_registration_open:
        messages.error(request, 'Pendaftaran untuk event ini sudah ditutup.')
        return redirect('event_detail', pk=pk)
    if Registration.objects.filter(user=request.user, event=event).exists():
        messages.warning(request, 'Kamu sudah mendaftar event ini.')
        return redirect('event_detail', pk=pk)
    if request.method == 'POST':
        phone = request.POST.get('phone','').strip()
        motivation = request.POST.get('motivation','').strip()
        skills = request.POST.get('skills','').strip()
        if not phone or not motivation:
            messages.error(request, 'Nomor HP dan motivasi wajib diisi.')
            return render(request, 'public/event_apply.html', {'event': event})
        Registration.objects.create(user=request.user, event=event, phone=phone, motivation=motivation, skills=skills)
        messages.success(request, '✅ Pendaftaran berhasil! Tunggu konfirmasi dari penyelenggara.')
        return redirect('event_detail', pk=pk)
    return render(request, 'public/event_apply.html', {'event': event})


@login_required
def toggle_save_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    obj, created = SavedEvent.objects.get_or_create(user=request.user, event=event)
    if not created:
        obj.delete()
        messages.info(request, 'Event dihapus dari daftar tersimpan.')
    else:
        messages.success(request, '❤️ Event disimpan!')
    return redirect(request.META.get('HTTP_REFERER', 'event_detail'))


def organization_list(request):
    orgs = Organization.objects.filter(is_verified=True, is_active=True).order_by('name')
    return render(request, 'public/organization_list.html', {'organizations': orgs})
