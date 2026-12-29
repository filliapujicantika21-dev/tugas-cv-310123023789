# UAS Computer Vision – Object Detection Menggunakan YOLO Pretrained

## Identitas
- Nama: [Nama Lengkap]
- NIM: 310123023789
- Mata Kuliah: Computer Vision
- Studi Kasus: Studi Kasus 10 – Elektronik Dapur

## Deskripsi Proyek
Proyek ini merupakan eksperimen deteksi objek menggunakan model YOLO11n pretrained. Pengujian dilakukan untuk mengetahui kemampuan model dalam mengenali peralatan elektronik dapur yang memiliki bentuk hampir mirip.

Objek yang diuji:
- Microwave
- Oven
- Refrigerator
- Sink

Pengujian menggunakan 21 foto yang dibagi menjadi tiga kondisi:
- Kondisi A: Pengambilan foto dari depan dengan pintu tertutup.
- Kondisi B: Pengambilan foto dari samping atau miring dengan pintu tertutup.
- Kondisi C: Pengambilan foto dengan pintu terbuka.

Model menggunakan bobot pretrained dan tidak dilakukan training ulang.

## Teknologi yang Digunakan
- Python
- Ultralytics YOLO11n
- Visual Studio Code

## Fitur Program
1. Menampilkan NIM dan waktu pelaksanaan program.
2. Memuat model YOLO11n pretrained.
3. Melakukan deteksi objek pada seluruh foto dalam folder `foto`.
4. Menggunakan confidence threshold sebesar 0.25.
5. Menyimpan gambar hasil deteksi secara otomatis ke folder `hasil`.

## Struktur Folder
```text
tugas-CV-310123023789/
├── deteksi.py
├── foto/
├── hasil/
├── jurnal/
│   └── jurnal-uas-computer-vision.pdf
├── README.md
├── requirements.txt
└── .gitignore
```

## Instalasi

### 1. Pastikan Python dan Git sudah terinstal.

### 2. Clone repository
```bash
git clone https://github.com/USERNAME-GITHUB/uas-computer-vision-yolo.git
```

### 3. Masuk ke folder proyek
```bash
cd uas-computer-vision-yolo
```

### 4. Buat virtual environment
```bash
python -m venv .venv
```

### 5. Aktifkan virtual environment di Windows
```powershell
.venv\Scripts\Activate.ps1
```

### 6. Instal library yang dibutuhkan
```bash
python -m pip install -r requirements.txt
```

## Cara Menjalankan Program

Pastikan foto pengujian sudah tersedia di dalam folder `foto`.

Jalankan perintah berikut melalui terminal:

```bash
python deteksi.py
```

Program akan memuat model YOLO11n pretrained, memproses foto yang tersedia di folder `foto`, kemudian menyimpan hasil deteksi ke folder `hasil`.

Pada saat pertama kali dijalankan, file model YOLO11n dapat diunduh secara otomatis.

## Dokumentasi
Scan PDF jurnal UAS tersedia di folder `jurnal`.

## Hasil Eksperimen
Hasil deteksi berupa gambar yang telah dilengkapi bounding box dan label objek. Hasil tersebut digunakan untuk menganalisis kemampuan YOLO dalam mengenali peralatan elektronik dapur berdasarkan kondisi pengambilan foto.

## Catatan
Program menggunakan model YOLO pretrained tanpa proses training ulang. Jumlah foto yang dianalisis dalam eksperimen utama adalah 21 foto.
