# Praktik Flask REST API: Sensor Suhu

Contoh sederhana API Flask untuk menerima pembacaan suhu, menyimpannya di SQLite, dan menampilkan data terbaru melalui dashboard.

## Menjalankan aplikasi

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Buka http://127.0.0.1:5000. Database `sensor.db` dibuat otomatis saat aplikasi dijalankan. Dashboard meminta data terbaru setiap 3 detik.

## Endpoint

- `POST /api/sensors/temperature` menerima JSON seperti `{"temperature": 28.5}` dan menyimpan waktu penerimaan dalam UTC. Berhasil akan membalas status `201`.
- `GET /api/sensors/temperature?limit=10` mengembalikan data terbaru (maksimal 100 baris).

Contoh kirim data:

```bash
curl -X POST http://127.0.0.1:5000/api/sensors/temperature \
  -H 'Content-Type: application/json' \
  -d '{"temperature": 28.5}'
```

## Pengirim data dummy

Jalankan aplikasi di satu terminal, lalu di terminal lain jalankan:

```bash
python send_dummy.py
```

Script tersebut mengirim suhu acak setiap 5 detik. Tekan `Ctrl+C` untuk menghentikannya. Untuk Raspberry Pi, ganti nilai acak di `send_dummy.py` dengan pembacaan sensor lalu kirim JSON ke endpoint yang sama.
