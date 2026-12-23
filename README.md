# Anukan

Ada video bagus? Anukan aja! Aplikasi web lokal untuk mengunduh video dan musik dari YouTube dan TikTok, bergaya neo-brutalism.

## Fitur
- Tempel link, video atau thumbnail langsung tampil
- Pilihan resolusi beserta perkiraan ukuran (MB), atau MP3
- Riwayat 5 unduhan terakhir
- Bot Telegram (opsional)

## Kebutuhan
- Python 3.10+
- FFmpeg dan Deno

Di Windows:

    winget install -e --id Gyan.FFmpeg
    winget install -e --id DenoLand.Deno
    python -m pip install -r requirements.txt

## Menjalankan
Klik dua kali `Anukan.bat` (Windows), atau:

    python app.py

Lalu buka http://127.0.0.1:5000

## Bot Telegram (opsional)
1. Buat bot lewat @BotFather dan salin tokennya.
2. Isi `TOKEN` di `bot.py`.
3. Jalankan `python -m pip install python-telegram-bot`, lalu `python bot.py`.

Batas kirim file bot standar adalah 50 MB. Jangan pernah mengunggah token ke GitHub.

## Kalau gagal mengunduh
Perbarui yt-dlp:

    python -m pip install -U "yt-dlp[default,curl-cffi]"

## Catatan
Untuk penggunaan pribadi. Unduh hanya konten milikmu atau yang diizinkan pemiliknya, dan patuhi ketentuan YouTube serta TikTok.
