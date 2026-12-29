from datetime import datetime
from ultralytics import YOLO

# Identitas mahasiswa
print("NIM  :", "310123023789")
print("Waktu:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

# Memuat model YOLO pretrained
model = YOLO("yolo11n.pt")

# Melakukan deteksi pada seluruh foto dalam folder foto
hasil = model(
    "foto",
    conf=0.25,
    save=True,
    project=".",
    name="hasil"
)

print("SELESAI! Semua foto berhasil diproses.")