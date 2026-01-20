<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/PyQt6-6.0+-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="PyQt6"/>
  <img src="https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License"/>
</p>

<h1 align="center">🏥 Simple Health Tracker</h1>

<p align="center">
  <strong>Aplikasi Desktop Modern untuk Memantau Kesehatan Anda</strong>
</p>

<p align="center">
  <em>Dibangun dengan arsitektur MVC, menggunakan PyQt6 dan SQLite</em>
</p>

---

## 📖 Deskripsi

**Simple Health Tracker** adalah aplikasi desktop yang dirancang untuk membantu pengguna memantau dan mencatat data kesehatan mereka secara efisien. Aplikasi ini dilengkapi dengan fitur perhitungan BMI (Body Mass Index) dan analisis tekanan darah yang komprehensif, memberikan insight kesehatan yang berguna bagi pengguna.

Aplikasi ini dikembangkan sebagai proyek mata kuliah **Pemrograman Visual** dengan menerapkan pola arsitektur **Model-View-Controller (MVC)** untuk memastikan kode yang terstruktur, maintainable, dan scalable.

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|-------|-----------|
| 📊 **Perhitungan BMI** | Kalkulasi Body Mass Index dengan rumus lengkap dan kategori kesehatan |
| ⚖️ **Berat Ideal** | Menampilkan rentang berat badan ideal berdasarkan tinggi badan |
| ❤️ **Analisis Tekanan Darah** | Analisis lengkap tekanan darah dengan klasifikasi dan saran kesehatan |
| 💾 **Penyimpanan Data** | Database SQLite untuk menyimpan riwayat kesehatan |
| 🗑️ **Manajemen Data** | Hapus data yang tidak diperlukan dengan konfirmasi |
| 🎨 **Dark Theme Modern** | Tema Catppuccin yang elegan dan nyaman di mata |
| 📅 **Input Tanggal** | Widget kalender untuk pencatatan tanggal yang mudah |
| 👤 **Profil Pengguna** | Input jenis kelamin dan usia untuk analisis yang lebih personal |

---

## 🏗️ Arsitektur Aplikasi

Aplikasi ini menggunakan pola arsitektur **MVC (Model-View-Controller)** untuk memisahkan logika bisnis, tampilan, dan kontrol:

```mermaid
graph TB
    subgraph View["🖼️ VIEW"]
        MW[MainWindow]
        RD[ResultDialog]
        ST[Styles]
    end
    
    subgraph Controller["🎮 CONTROLLER"]
        MC[MainController]
    end
    
    subgraph Model["📦 MODEL"]
        HM[HealthModel]
        DB[(Database SQLite)]
    end
    
    MW <-->|signals/slots| MC
    MC <-->|CRUD operations| HM
    HM <-->|SQL queries| DB
    ST -.->|styling| MW
    RD -.->|dialog| MW
```

---

## 📁 Struktur Proyek

```
projek/
├── 📄 main.py                    # Entry point aplikasi
├── 📦 models/
│   ├── __init__.py
│   ├── database.py               # Koneksi & inisialisasi database
│   └── health_model.py           # Model data kesehatan (CRUD)
├── 🖼️ views/
│   ├── __init__.py
│   ├── main_window.py            # UI utama & dialog
│   └── styles.py                 # Tema Catppuccin dark
├── 🎮 controllers/
│   ├── __init__.py
│   └── main_controller.py        # Logika bisnis & event handling
├── 🗃️ health.db                  # Database SQLite
└── 📚 README.md                  # Dokumentasi ini
```

---

## 🔧 Komponen Detail

### 📦 Model Layer

#### `database.py`
Modul untuk mengelola koneksi database SQLite:

```python
# Fungsi utama
init_db(db_name)      # Inisialisasi database & membuat tabel
get_connection()      # Mendapatkan koneksi database
```

**Struktur Tabel `health`:**
| Kolom | Tipe Data | Deskripsi |
|-------|-----------|-----------|
| `id` | INTEGER | Primary Key (Auto Increment) |
| `berat` | REAL | Berat badan dalam kg |
| `tinggi` | REAL | Tinggi badan dalam cm |
| `tekanan` | TEXT | Tekanan darah (format: 120/80) |
| `catatan` | TEXT | Catatan tambahan |

#### `health_model.py`
Kelas untuk operasi CRUD data kesehatan:

```python
class HealthModel:
    add_record(berat, tinggi, tekanan, catatan)  # Menambah record baru
    get_all_records()                             # Mengambil semua data
    delete_record(record_id)                      # Menghapus record
```

---

### 🖼️ View Layer

#### `main_window.py`
Komponen UI utama aplikasi:

| Komponen | Tipe Widget | Fungsi |
|----------|-------------|--------|
| `tanggal_input` | QDateEdit | Input tanggal dengan kalender |
| `gender_input` | QComboBox | Pilihan jenis kelamin |
| `usia_input` | QSpinBox | Input usia (1-120 tahun) |
| `berat_input` | QLineEdit | Input berat badan |
| `tinggi_input` | QLineEdit | Input tinggi badan |
| `tekanan_input` | QLineEdit | Input tekanan darah |
| `catatan_input` | QLineEdit | Input catatan |
| `table` | QTableWidget | Menampilkan riwayat data |

#### `ResultDialog`
Dialog khusus untuk menampilkan hasil analisis dengan fitur:
- ✅ Scrollable text area
- ✅ Styled dengan Catppuccin theme
- ✅ Font monospace untuk tampilan rapi

#### `styles.py`
Tema **Catppuccin Mocha** dengan warna-warna:

| Elemen | Warna | Hex Code |
|--------|-------|----------|
| Background | Dark Purple | `#1e1e2e` |
| Surface | Dark Gray | `#313244` |
| Text | Light Blue | `#cdd6f4` |
| Primary | Blue | `#89b4fa` |
| Success | Green | `#a6e3a1` |
| Danger | Red | `#f38ba8` |

---

### 🎮 Controller Layer

#### `main_controller.py`
Menghubungkan Model dan View, menangani:

| Metode | Fungsi |
|--------|--------|
| `load_data()` | Memuat data dari database ke tabel |
| `save_data()` | Menyimpan data baru ke database |
| `delete_data()` | Menghapus data terpilih |
| `calculate_bmi()` | Menghitung BMI dan analisis kesehatan |

**Fitur Perhitungan BMI:**
```
BMI = Berat (kg) ÷ Tinggi² (m²)

Kategori:
• < 18.5     → Kurus (Underweight)
• 18.5 - 24.9 → Normal
• 25 - 29.9   → Gemuk (Overweight)
• ≥ 30        → Obesitas
```

**Fitur Analisis Tekanan Darah:**
```
Klasifikasi berdasarkan AHA (American Heart Association):
• < 120/80    → ✅ Normal
• 120-129/<80 → ⚠️ Elevated
• 130-139/80-89 → 🟠 Hipertensi Tahap 1
• ≥ 140/90    → 🔴 Hipertensi Tahap 2
• > 180/120   → 🚨 Krisis Hipertensi
```

---

## 🚀 Instalasi & Menjalankan

### Prasyarat
- Python 3.10 atau lebih baru
- pip (Python package manager)

### Langkah Instalasi

1. **Clone atau download proyek ini**
   ```bash
   git clone <repository-url>
   cd projek
   ```

2. **Install dependencies**
   ```bash
   pip install PyQt6
   ```

3. **Jalankan aplikasi**
   ```bash
   python main.py
   ```

---

## 📸 Screenshot

### Tampilan Utama
Aplikasi menampilkan form input di bagian atas dan tabel riwayat data di bagian bawah dengan tema dark yang modern.

### Hasil Analisis Kesehatan
Dialog hasil menampilkan:
- 📊 Data pribadi lengkap
- 📐 Perhitungan BMI dengan rumus
- ⚖️ Rentang berat badan ideal
- ❤️ Analisis tekanan darah (jika diisi)

---

## 🧪 Cara Penggunaan

1. **Isi Data Pribadi**
   - Pilih tanggal pencatatan
   - Pilih jenis kelamin
   - Masukkan usia

2. **Isi Data Kesehatan**
   - Masukkan berat badan (kg)
   - Masukkan tinggi badan (cm)
   - Masukkan tekanan darah (format: 120/80)
   - Tambahkan catatan jika perlu

3. **Analisis atau Simpan**
   - Klik **💾 Simpan Data** untuk menyimpan ke database
   - Klik **📊 Hitung BMI** untuk melihat analisis lengkap
   - Klik **🗑️ Hapus Data** untuk menghapus data terpilih

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Fungsi |
|-----------|--------|
| **Python 3.10+** | Bahasa pemrograman utama |
| **PyQt6** | Framework GUI desktop |
| **SQLite** | Database ringan untuk penyimpanan |
| **MVC Pattern** | Arsitektur aplikasi |

---

## 👨‍💻 Pengembang

**Proyek Pemrograman Visual 3A - Semester 3**

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE)

---

<p align="center">
  <strong>Made with ❤️ using Python & PyQt6</strong>
</p>
