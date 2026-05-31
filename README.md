# 🌱 VolunteerHub
**Platform digital yang menghubungkan relawan dengan organisasi sosial di Indonesia.**

---

## 🚀 Teknologi
| Komponen | Detail |
|---|---|
| Backend | Django (Python) |
| Database | SQLite3 |
| Frontend | HTML5 + CSS3 Custom (Pastel Design) |
| Auth | Django Built-in + Role-based |

---

## 👥 Role System

| Role | Akses |
|---|---|
| **Guest** | Landing page, daftar event, detail event, daftar organisasi |
| **Relawan** | Dashboard, riwayat pendaftaran, event tersimpan, profil |
| **Penyelenggara** | Dashboard, kelola event, kelola pendaftaran, profil organisasi |
| **Admin** | Full CRUD semua data, verifikasi organisasi, kelola pengguna |

---

## 📦 Cara Instalasi

```bash
# 1. Clone atau ekstrak project
cd volunteerhub

# 2. Buat virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Migrasi database
python manage.py migrate

# 5. Jalankan server
python manage.py runserver
```

---

## 🌐 URL Penting

| Halaman | URL |
|---|---|
| 🏠 Landing Page | `/` |
| 📌 Semua Event | `/events/` |
| 🏢 Organisasi | `/organizations/` |
| 🔐 Login | `/accounts/login/` |
| 📝 Daftar Akun | `/accounts/register/` |
| 🙋 Dashboard Relawan | `/volunteer/` |
| 🏢 Dashboard Penyelenggara | `/organizer/` |
| 🔧 Admin Panel | `/admin-panel/` |
| ⚙️ Django Admin | `/django-admin/` |

---

## 🗂️ Struktur Folder

```
volunteerhub/
│
├── core/                        ← App utama
│   ├── models.py                ← Model: Category, Organization, Event, Registration, dll
│   ├── views.py                 ← Views halaman publik (landing, event, organisasi)
│   ├── volunteer_views.py       ← Views dashboard relawan
│   ├── organizer_views.py       ← Views dashboard penyelenggara
│   ├── admin_views.py           ← Views admin panel
│   ├── urls.py                  ← Semua konfigurasi URL
│   └── management/
│       └── commands/
│           └── seed_data.py     ← Command untuk membuat data awal
│
├── accounts/                    ← App autentikasi
│   ├── views.py                 ← Login, Register, Logout
│   └── urls.py
│
├── templates/
│   ├── public/                  ← Halaman publik
│   │   ├── base.html            ← Base template publik (navbar + footer)
│   │   ├── home.html            ← Landing page
│   │   ├── event_list.html      ← Daftar semua event
│   │   ├── event_detail.html    ← Detail event
│   │   ├── event_apply.html     ← Form pendaftaran relawan
│   │   └── organization_list.html
│   │
│   ├── volunteer/               ← Dashboard relawan
│   │   ├── base.html            ← Base template dengan sidebar ungu
│   │   ├── dashboard.html
│   │   ├── registrations.html
│   │   ├── saved_events.html
│   │   └── profile.html
│   │
│   ├── organizer/               ← Dashboard penyelenggara
│   │   ├── base.html            ← Base template dengan sidebar hijau
│   │   ├── dashboard.html
│   │   ├── events.html
│   │   ├── event_form.html
│   │   ├── registrations.html
│   │   └── profile.html
│   │
│   ├── admin_panel/             ← Admin panel
│   │   ├── base.html            ← Base template dengan sidebar gelap
│   │   ├── dashboard.html
│   │   ├── events.html
│   │   ├── organizations.html
│   │   ├── categories.html
│   │   ├── registrations.html
│   │   ├── volunteers.html
│   │   └── organizers.html
│   │
│   └── accounts/                ← Halaman autentikasi
│       ├── login.html
│       └── register.html
│
├── static/
│   └── css/
│       └── main.css             ← Seluruh styling
│
├── requirements.txt
├── manage.py
└── README.md
```

---

## ✨ Fitur Utama

### Halaman Publik
- Landing page dengan hero section, statistik, dan event unggulan
- Daftar semua event dengan filter kategori, status, dan pencarian
- Detail event lengkap dengan info slot, persyaratan, dan benefit
- Halaman profil semua organisasi mitra

### Dashboard Relawan
- Statistik pendaftaran (total, diterima, menunggu, ditolak)
- Riwayat semua event yang pernah didaftarkan
- Fitur simpan event favorit
- Edit profil dan keahlian

### Dashboard Penyelenggara
- Statistik event dan jumlah pendaftar
- Buat, edit, dan hapus event
- Kelola pendaftaran relawan (terima / tolak)
- Edit profil dan informasi organisasi

### Admin Panel
- Dashboard statistik platform
- CRUD penuh semua data (event, organisasi, kategori)
- Verifikasi dan blokir pengguna
- Kelola semua pendaftaran

---

*Dibuat untuk Praktikum Proyek Perangkat Lunak - VolunteerHub*
---
*Anisa Ramadhani - 2308107010008*
