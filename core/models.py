from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nama Kategori")
    icon = models.CharField(max_length=10, default='🌱', verbose_name="Ikon")
    description = models.TextField(blank=True, verbose_name="Deskripsi")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategori"
        ordering = ['name']

    def __str__(self):
        return f"{self.icon} {self.name}"

    @property
    def event_count(self):
        return self.events.filter(status__in=['open', 'ongoing']).count()


class Organization(models.Model):
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='organization')
    name = models.CharField(max_length=200, verbose_name="Nama Organisasi")
    description = models.TextField(verbose_name="Deskripsi")
    logo = models.ImageField(upload_to='organizations/', blank=True, null=True, verbose_name="Logo")
    website = models.URLField(blank=True, verbose_name="Website")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telepon")
    address = models.TextField(blank=True, verbose_name="Alamat")
    is_verified = models.BooleanField(default=False, verbose_name="Terverifikasi")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Organisasi"
        verbose_name_plural = "Organisasi"
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def total_events(self):
        return self.events.count()

    @property
    def active_events(self):
        return self.events.filter(status='open').count()

    @property
    def total_volunteers(self):
        return Registration.objects.filter(event__organization=self, status='approved').count()


class Event(models.Model):
    STATUS_CHOICES = [
        ('open', 'Pendaftaran Dibuka'),
        ('closed', 'Pendaftaran Ditutup'),
        ('ongoing', 'Sedang Berlangsung'),
        ('completed', 'Selesai'),
        ('cancelled', 'Dibatalkan'),
    ]

    title = models.CharField(max_length=200, verbose_name="Judul Event")
    slug = models.SlugField(max_length=200, blank=True)
    description = models.TextField(verbose_name="Deskripsi")
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='events', verbose_name="Organisasi")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='events', verbose_name="Kategori")
    image = models.ImageField(upload_to='events/', blank=True, null=True, verbose_name="Gambar")
    location = models.CharField(max_length=200, verbose_name="Lokasi")
    start_date = models.DateTimeField(verbose_name="Tanggal Mulai")
    end_date = models.DateTimeField(verbose_name="Tanggal Selesai")
    registration_deadline = models.DateTimeField(verbose_name="Batas Pendaftaran")
    max_volunteers = models.PositiveIntegerField(default=10, verbose_name="Maks. Relawan")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open', verbose_name="Status")
    requirements = models.TextField(blank=True, verbose_name="Persyaratan")
    benefits = models.TextField(blank=True, verbose_name="Keuntungan")
    is_featured = models.BooleanField(default=False, verbose_name="Unggulan")
    is_published = models.BooleanField(default=True, verbose_name="Dipublikasikan")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Event"
        verbose_name_plural = "Event"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def registered_count(self):
        return self.registrations.filter(status__in=['pending', 'approved']).count()

    @property
    def approved_count(self):
        return self.registrations.filter(status='approved').count()

    @property
    def pending_count(self):
        return self.registrations.filter(status='pending').count()

    @property
    def slots_left(self):
        return max(0, self.max_volunteers - self.registered_count)

    @property
    def is_full(self):
        return self.slots_left == 0

    @property
    def is_registration_open(self):
        return self.status == 'open' and not self.is_full and timezone.now() <= self.registration_deadline


class Registration(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Menunggu'),
        ('approved', 'Diterima'),
        ('rejected', 'Ditolak'),
        ('cancelled', 'Dibatalkan'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='registrations')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    motivation = models.TextField(verbose_name="Motivasi")
    skills = models.TextField(blank=True, verbose_name="Keahlian")
    phone = models.CharField(max_length=20, verbose_name="No. HP")
    admin_notes = models.TextField(blank=True, verbose_name="Catatan Admin")
    registered_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Pendaftaran"
        verbose_name_plural = "Pendaftaran"
        unique_together = ['user', 'event']
        ordering = ['-registered_at']

    def __str__(self):
        return f"{self.user.username} → {self.event.title}"


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('volunteer', 'Relawan'),
        ('organizer', 'Penyelenggara'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='volunteer')
    bio = models.TextField(blank=True, verbose_name="Bio")
    phone = models.CharField(max_length=20, blank=True, verbose_name="No. HP")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Foto Profil")
    skills = models.TextField(blank=True, verbose_name="Keahlian")
    city = models.CharField(max_length=100, blank=True, verbose_name="Kota")
    is_banned = models.BooleanField(default=False, verbose_name="Diblokir")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Profil Pengguna"
        verbose_name_plural = "Profil Pengguna"

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"

    @property
    def is_organizer(self):
        return self.role == 'organizer'

    @property
    def is_volunteer(self):
        return self.role == 'volunteer'

    @property
    def total_events_joined(self):
        return self.user.registrations.filter(status='approved').count()


class SavedEvent(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_events')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='saved_by')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'event']
        verbose_name = "Event Tersimpan"

    def __str__(self):
        return f"{self.user.username} → {self.event.title}"
