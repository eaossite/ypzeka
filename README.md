# Diyetisyen Yönetim Platformu

Bu proje, diyetisyenler ve danışanları arasındaki etkileşimi kolaylaştırmak, diyet planlarını yönetmek ve danışan ilerlemesini takip etmek için geliştirilmiş bir web platformudur.

## Kullanılan Teknolojiler

- **Backend:** Django
- **Frontend:** Django Templates & Tailwind CSS
- **Veritabanı:** SQLite (Geliştirme için)

---

## Quick Start (Hızlı Başlangıç)

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### 1. Projeyi Klonlayın

```bash
git clone <proje_git_adresi>
cd <proje_dizini>
```

### 2. Sanal Ortam Oluşturun ve Aktif Edin (Önerilir)

```bash
# Linux / macOS
python3 -m venv ven
source venv/bin/activate

# Windows
python -m venv venv
.\\venv\\Scripts\\activate
```

### 3. Ortam Değişkenleri Dosyasını Oluşturun

Proje, hassas bilgileri (`SECRET_KEY` gibi) yönetmek için bir `.env` dosyası kullanır. Projenin ana dizininde `.env` adında bir dosya oluşturun ve içine aşağıdaki içeriği ekleyin:

```env
SECRET_KEY=buraya_kendi_guvenli_anahtarinizi_yazin
DEBUG=True
```
> **Not:** `SECRET_KEY` için `django-insecure-vts%qq2t+&7h_o88wla-a$vos02n_h*5_27f2&vhk(r4g*6iyj` gibi rastgele bir anahtar kullanabilirsiniz. Üretim ortamında bu anahtarın gizli tutulması kritik öneme sahiptir.

### 4. Python Bağımlılıklarını Yükleyin

Proje için gerekli olan Python paketlerini `requirements.txt` dosyasını kullanarak yükleyin.

```bash
pip install -r requirements.txt
```

### 5. Tailwind CSS Bağımlılıklarını Yükleyin

Projenin frontend kısmı için gerekli olan Node.js bağımlılıklarını kurun ve Tailwind CSS'i derleyin.

```bash
python manage.py tailwind install
```

### 6. Veritabanını Oluşturun

Django migration'larını çalıştırarak SQLite veritabanını ve proje tablolarını oluşturun.

```bash
python manage.py migrate
```

### 7. Admin (Süper Kullanıcı) Oluşturun

Django admin paneline erişmek için bir süper kullanıcı oluşturun. Komutu çalıştırdıktan sonra sizden istenen bilgileri (kullanıcı adı, e-posta, şifre) girin.

```bash
python manage.py createsuperuser
```

### 8. Geliştirme Sunucusunu Başlatın

Her şey hazır! Aşağıdaki komut ile geliştirme sunucusunu başlatabilirsiniz.

```bash
python manage.py runserver
```

Sunucu varsayılan olarak `http://127.0.0.1:8000/` adresinde çalışacaktır. Admin paneline erişmek için `http://127.0.0.1:8000/admin/` adresini ziyaret edebilirsiniz.

---

## Proje Yapısı

- **`diyet_projesi/`**: Projenin ana yapılandırma dosyalarını (`settings.py`, `urls.py`) içerir.
- **`core/`**: Projenin ana iş mantığını, veritabanı modellerini (`models.py`), view'larını ve admin yapılandırmasını barındıran Django uygulamasıdır.
- **`theme/`**: Tailwind CSS entegrasyonu için oluşturulmuş Django uygulamasıdır. Statik dosyalar (CSS, JS) ve temel HTML şablonları burada yer alır.
- **`manage.py`**: Django yönetim komutlarını çalıştırmak için kullanılan script'tir.
- **`requirements.txt`**: Projenin Python bağımlılıklarını listeler.
- **`.env`**: Hassas yapılandırma bilgilerini (SECRET_KEY vb.) tutar.
- **`db.sqlite3`**: Geliştirme ortamı için kullanılan SQLite veritabanı dosyasıdır.
