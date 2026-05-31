from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import Category, Organization, Event, UserProfile
import datetime


class Command(BaseCommand):
    help = 'Membuat data awal untuk VolunteerHub'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Membuat data awal...\n')

        # Admin
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@volunteerhub.id', 'admin123')
            admin.first_name = 'Super'; admin.last_name = 'Admin'; admin.save()
            self.stdout.write(self.style.SUCCESS('✅ Admin: admin / admin123'))

        # Sample volunteer
        if not User.objects.filter(username='budi').exists():
            u = User.objects.create_user('budi', 'budi@gmail.com', 'budi1234', first_name='Budi', last_name='Santoso')
            UserProfile.objects.create(user=u, role='volunteer', city='Jakarta', skills='Mengajar, Desain Grafis')
            self.stdout.write(self.style.SUCCESS('✅ Relawan: budi / budi1234'))

        # Sample organizer
        if not User.objects.filter(username='yayasan1').exists():
            u2 = User.objects.create_user('yayasan1', 'yayasan@hijau.org', 'yayasan123', first_name='Koordinator', last_name='Hijau')
            UserProfile.objects.create(user=u2, role='organizer')
            Organization.objects.create(
                user=u2, name='Yayasan Hijau Nusantara',
                description='Organisasi lingkungan yang berfokus pada penghijauan dan konservasi alam Indonesia.',
                email='yayasan@hijau.org', phone='+62811000001',
                website='https://hijaununsantara.org', is_verified=True
            )
            self.stdout.write(self.style.SUCCESS('✅ Penyelenggara: yayasan1 / yayasan123'))

        # Kategori
        cats = [
            ('🌱', 'Lingkungan', 'Kegiatan pelestarian alam dan lingkungan hidup'),
            ('📚', 'Pendidikan', 'Kegiatan mengajar dan berbagi ilmu'),
            ('🏥', 'Kesehatan', 'Kegiatan pelayanan kesehatan masyarakat'),
            ('🤝', 'Sosial', 'Kegiatan sosial dan pemberdayaan masyarakat'),
            ('💻', 'Teknologi', 'Kegiatan di bidang teknologi dan digital'),
            ('🎨', 'Seni & Budaya', 'Kegiatan pelestarian seni dan budaya'),
            ('🐾', 'Hewan', 'Kegiatan perlindungan dan perawatan hewan'),
            ('🏗️', 'Infrastruktur', 'Kegiatan pembangunan fasilitas umum'),
        ]
        for icon, name, desc in cats:
            Category.objects.get_or_create(name=name, defaults={'icon': icon, 'description': desc})
        self.stdout.write(self.style.SUCCESS(f'✅ {Category.objects.count()} kategori'))

        # Organisasi tambahan
        orgs_data = [
            ('Gerakan Literasi Indonesia', 'Gerakan nasional untuk meningkatkan minat baca dan literasi.', 'literasi@gli.or.id', True),
            ('Rumah Sehat Bersama', 'Lembaga kesehatan non-profit untuk masyarakat kurang mampu.', 'rsb@kesehatan.org', False),
            ('Tech For Good Indonesia', 'Komunitas teknologi untuk membantu masyarakat.', 'hello@techforgood.id', True),
            ('Komunitas Peduli Sesama', 'Komunitas relawan aktif membantu korban bencana.', 'peduli@kps.or.id', True),
        ]
        for name, desc, email, verified in orgs_data:
            Organization.objects.get_or_create(name=name, defaults={'description': desc, 'email': email, 'is_verified': verified})
        self.stdout.write(self.style.SUCCESS(f'✅ {Organization.objects.count()} organisasi'))

        # Events
        now = timezone.now()
        events_data = [
            ('Penanaman 1000 Mangrove di Pantai Indah', 'Yayasan Hijau Nusantara', 'Lingkungan',
             'Pantai Indah, Bekasi, Jawa Barat',
             'Bergabunglah dalam kegiatan penanaman 1000 pohon mangrove!\n\nMangrove berperan penting menjaga ekosistem pesisir dan mencegah abrasi pantai.',
             14, 6, 10, 50, 'open',
             '- Usia minimal 15 tahun\n- Kondisi fisik sehat\n- Bersedia bekerja di area pantai',
             '- Sertifikat kerelawanan\n- Makan siang\n- Kaos peserta', True),
            ('Kelas Mengajar Gratis untuk Anak Dhuafa', 'Gerakan Literasi Indonesia', 'Pendidikan',
             'Cilincing, Jakarta Utara',
             'Program mengajar gratis untuk anak-anak kurang mampu.\n\nButuh relawan guru untuk Matematika, Bahasa Indonesia, dan IPA.',
             7, 90, 5, 20, 'open',
             '- Minimal SMA/sederajat\n- Komitmen hadir 1x/minggu',
             '- Sertifikat mengajar\n- Pengalaman berharga', False),
            ('Bakti Sosial Kesehatan Gratis', 'Rumah Sehat Bersama', 'Kesehatan',
             'Desa Sukamaju, Garut, Jawa Barat',
             'Bakti sosial kesehatan gratis untuk masyarakat pelosok desa.\n\nLayanan: pemeriksaan umum, cek darah, pengobatan dasar.',
             21, 8, 14, 30, 'open',
             '- Mahasiswa/tenaga kesehatan untuk relawan medis\n- Semua kalangan untuk non-medis',
             '- Akomodasi dan konsumsi ditanggung\n- Sertifikat relawan', False),
            ('Workshop Coding untuk Pelajar SMA', 'Tech For Good Indonesia', 'Teknologi',
             'Bandung, Jawa Barat',
             'Workshop coding dan literasi digital gratis untuk pelajar SMA se-Bandung.\n\nMateri: HTML/CSS, Python, cara membuat website.',
             30, 8, 25, 15, 'open',
             '- Menguasai minimal 1 bahasa pemrograman\n- Kemampuan komunikasi baik',
             '- Sertifikat mentor\n- Networking komunitas tech', True),
            ('Pembagian Sembako Keluarga Kurang Mampu', 'Komunitas Peduli Sesama', 'Sosial',
             'Tangerang, Banten',
             'Program pembagian paket sembako untuk 500 keluarga kurang mampu di Tangerang.',
             3, 5, 1, 40, 'open',
             '- Usia 17 tahun ke atas\n- Kondisi fisik sehat',
             '- Konsumsi\n- Sertifikat kerelawanan', False),
            ('Festival Seni Budaya Nusantara', 'Komunitas Peduli Sesama', 'Seni & Budaya',
             'Yogyakarta, DIY',
             'Festival seni budaya untuk melestarikan budaya lokal.\n\nButuh relawan dokumentasi, MC, dan koordinator acara.',
             -5, -3, -10, 25, 'completed',
             '- Berminat di bidang seni budaya', '- Sertifikat\n- Akses festival gratis', False),
        ]

        for title, org_name, cat_name, loc, desc, days_start, hrs_end, days_dl, max_vol, status, req, ben, featured in events_data:
            try:
                org = Organization.objects.get(name=org_name)
                cat = Category.objects.filter(name=cat_name).first()
                Event.objects.get_or_create(title=title, defaults={
                    'organization': org, 'category': cat, 'description': desc,
                    'location': loc,
                    'start_date': now + datetime.timedelta(days=days_start),
                    'end_date': now + datetime.timedelta(days=days_start, hours=hrs_end),
                    'registration_deadline': now + datetime.timedelta(days=days_dl),
                    'max_volunteers': max_vol, 'status': status,
                    'requirements': req, 'benefits': ben,
                    'is_featured': featured, 'is_published': True,
                })
            except Exception as e:
                self.stdout.write(f'Skip event {title}: {e}')

        self.stdout.write(self.style.SUCCESS(f'✅ {Event.objects.count()} event'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Selesai! Data awal berhasil dibuat.\n'))
        self.stdout.write('📌 Admin     : admin / admin123')
        self.stdout.write('📌 Relawan   : budi / budi1234')
        self.stdout.write('📌 Org.      : yayasan1 / yayasan123')
