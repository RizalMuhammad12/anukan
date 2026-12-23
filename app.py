import tempfile
from html import escape
from io import BytesIO
from pathlib import Path
from urllib.parse import urlparse

from flask import Flask, request, send_file
import yt_dlp

app = Flask(__name__)

# GANTI dengan nama dan username GitHub kamu
NAMA = "rizalrikudo"
GITHUB = "rizalmuhammad12"
ALLOWED = ("youtube.com", "youtu.be", "tiktok.com")

PAGE = """<!doctype html>
<html lang="id"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anukan</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
body{font-family:'Space Grotesk',system-ui,sans-serif;font-weight:500;background:#b8c7ff;color:#000;max-width:64rem;margin:0 auto;padding:2rem 1rem}
h1{display:inline-block;font-size:3rem;margin:0;padding:.1rem 1rem;background:#ffde3d;border:4px solid #000;box-shadow:8px 8px 0 #000;transform:rotate(-2deg)}
input,button,#pemutar,#panel,#s:not(:empty){border:3px solid #000;box-shadow:6px 6px 0 #000}
input,button{font:inherit;font-weight:700;padding:.9rem 1rem;color:#000;background:#fff}
#f{display:flex;flex-wrap:wrap;gap:1rem}
#u{flex:1;min-width:15rem}
button{background:#ff7ab6;cursor:pointer}
button:hover:enabled{transform:translate(2px,2px);box-shadow:4px 4px 0 #000}
button:active:enabled{transform:translate(6px,6px);box-shadow:none}
button:disabled{opacity:.5}
:focus-visible{outline:4px solid #000;outline-offset:4px}
#s:not(:empty){background:#fff;padding:.8rem 1rem}
#hasil{display:grid;grid-template-columns:3fr 2fr;gap:2rem;align-items:start;margin-top:1.5rem}
#hasil[hidden]{display:none}
#pemutar{background:#000;line-height:0}
.video{width:100%;aspect-ratio:16/9;border:0}
.video.tegak{aspect-ratio:9/16;max-height:70vh}
#panel{background:#fff;padding:1.2rem}
#hasil h2{margin:.8rem 0 0;font-size:1.1rem}
#pilihan button{display:flex;justify-content:space-between;width:100%;margin-bottom:.9rem;background:#7cf5a5}
#pilihan button:last-child{background:#ffde3d;margin:0}
@media(max-width:700px){#hasil{grid-template-columns:1fr}}
[hidden]{display:none!important}
#s.muat:not(:empty){padding-bottom:2.2rem;background:repeating-linear-gradient(45deg,#000 0 12px,#ffde3d 12px 24px) bottom/34px 18px repeat-x #fff;animation:jalan .6s linear infinite}
@keyframes jalan{from{background-position:0 100%}to{background-position:34px 100%}}
@media(prefers-reduced-motion:reduce){#s.muat{animation:none}}
#langkah{display:grid;grid-template-columns:repeat(auto-fit,minmax(12rem,1fr));gap:1.5rem;margin-top:1.5rem}
#langkah div,footer{border:3px solid #000;box-shadow:6px 6px 0 #000;background:#fff;padding:1rem}
#langkah b{display:block;font-size:1.5rem}
#riwayat button{display:flex;gap:1rem;align-items:center;width:100%;text-align:left;margin-bottom:1rem;background:#fff}
#riwayat img{width:64px;height:48px;object-fit:cover;border:2px solid #000}
footer{margin-top:3rem;text-align:center}
footer a{color:#000;font-weight:700}
img.video{object-fit:contain}
#langkah{display:flex;flex-wrap:wrap;gap:.8rem}
#langkah div{padding:.4rem .8rem;font-size:.9rem;box-shadow:3px 3px 0 #000;background:#ffde3d;transform:rotate(-1.5deg)}
#langkah div:nth-child(2){background:#7cf5a5;transform:rotate(1.5deg)}
#langkah div:nth-child(3){background:#ff7ab6}
#langkah b{display:inline;font-size:inherit;margin-right:.3rem}
footer{margin-top:2.5rem;padding:0;border:0;box-shadow:none;background:none;font-size:.8rem}
footer a{display:inline-flex;gap:.35rem;align-items:center;text-decoration:none}
body{text-align:center}
#f,#langkah{justify-content:center}
#u{flex-basis:100%;text-align:center}
#cari{background:#4ade80}
#tempel{background:#ffde3d}
#hapus{background:#ff5c5c}
</style>
<h1>Anukan</h1>
<p>Ada video bagus? di iniin aja apa namanya, itu linknya ditempel dibawah</p>
<form id="f">
<input id="u" type="url" required placeholder="Tempel link di sini" aria-label="Link video">
<button id="cari">Tampilkan video</button>
<button id="tempel" type="button">Tempel</button>
<button id="hapus" type="button">Hapus</button>
</form>
<p id="s" role="status"></p>
<section id="langkah">
<div><b>1. Tempel</b>link video</div>
<div><b>2. Pilih</b>resolusi</div>
<div><b>3. Unduh</b>selesai!</div>
</section>
<section id="hasil" hidden>
<div>
<div id="pemutar"></div>
<h2 id="judul"></h2>
<p id="info"></p>
</div>
<div id="panel">
<div id="pilihan"></div>
</div>
</section>
<section id="riwayat" hidden><h2>Riwayat unduhan</h2><div id="daftar"></div></section>
<footer><a href="https://github.com/%GITHUB%" target="_blank" rel="noopener"><img src="https://cdn.jsdelivr.net/npm/simple-icons@13.0.0/icons/github.svg" width="16" height="16" alt="GitHub">%NAMA%</a></footer>
<iframe id="penampung" hidden></iframe>
<script>
let link = "", timer, video;

tempel.onclick = async () => {
  try {
    u.value = await navigator.clipboard.readText();
    f.requestSubmit();
  } catch {
    s.textContent = "Browser tidak mengizinkan. Tekan Ctrl+V di kotak link.";
    u.focus();
  }
};

hapus.onclick = () => {
  u.value = s.textContent = "";
  hasil.hidden = true;
  langkah.hidden = false;
  pemutar.replaceChildren();
  u.focus();
};

function bacaRiwayat() {
  try { return JSON.parse(localStorage.getItem("riwayat")) || []; } catch { return []; }
}

function tampilRiwayat() {
  const isi = bacaRiwayat();
  riwayat.hidden = !isi.length;
  daftar.replaceChildren(...isi.map(x => {
    const b = document.createElement("button"), g = new Image(), t = document.createElement("span");
    g.referrerPolicy = "no-referrer";
    g.src = x.gambar;
    g.alt = "";
    t.textContent = x.judul;
    b.append(g, t);
    b.onclick = () => { u.value = x.link; f.requestSubmit(); scrollTo(0, 0); };
    return b;
  }));
}
tampilRiwayat();
u.onpaste = () => setTimeout(() => f.requestSubmit());

f.onsubmit = async e => {
  e.preventDefault();
  link = u.value.trim();
  cari.disabled = true;
  hasil.hidden = true;
  pemutar.replaceChildren();
  s.textContent = "Mencari video...";
  s.className = "muat";
  try {
    const r = await fetch("/info?" + new URLSearchParams({url: link}));
    if (!r.ok) throw new Error(await r.text());
    const d = await r.json();
    const v = document.createElement(d.embed ? "iframe" : "img");
    v.referrerPolicy = d.embed ? "strict-origin-when-cross-origin" : "no-referrer";
    v.src = d.embed || d.thumbnail;
    v.className = "video" + (d.vertical ? " tegak" : "");
    v.allowFullscreen = true;
    pemutar.append(v);
    judul.textContent = d.title;
    const detik = Math.round(d.duration);
    info.textContent = d.uploader + (detik ? ", durasi " + Math.floor(detik / 60) + ":" + String(detik % 60).padStart(2, "0") : "");
    video = {link, judul: d.title, gambar: d.thumbnail};
    langkah.hidden = true;
    pilihan.replaceChildren();
    d.options.forEach(o => tombol(o.label, o.mb, o.res));
    hasil.hidden = false;
    s.textContent = "";
  } catch (err) {
    s.textContent = err.message;
  }
  s.className = "";
  cari.disabled = false;
};

function tombol(label, mb, res) {
  const b = document.createElement("button");
  const nama = document.createElement("span"), ukuran = document.createElement("span");
  nama.textContent = label + (res >= 720 ? " (HD)" : res <= 360 ? " (hemat kuota)" : "");
  ukuran.textContent = mb ? "± " + mb + " MB" : "ukuran ?";
  b.append(nama, ukuran);
  b.onclick = () => mulai(res);
  pilihan.append(b);
}

function kunci(ya) {
  pilihan.querySelectorAll("button").forEach(b => b.disabled = ya);
}

function mulai(res) {
  const token = "t" + Date.now();
  kunci(true);
  s.textContent = "Menyiapkan file, unduhan akan muncul otomatis di browser...";
  s.className = "muat";
  penampung.src = "/unduh?" + new URLSearchParams({url: link, res, token});
  clearInterval(timer);
  timer = setInterval(() => {
    if (!document.cookie.includes(token)) return;
    selesai("Unduhan dimulai. Cek daftar unduhan browser.");
    try {
      const lain = bacaRiwayat().filter(x => x.link !== video.link);
      localStorage.setItem("riwayat", JSON.stringify([video, ...lain].slice(0, 5)));
      tampilRiwayat();
    } catch {}
  }, 500);
}

function selesai(pesan) {
  clearInterval(timer);
  s.className = "";
  kunci(false);
  s.textContent = pesan;
}

// iframe hanya menampilkan isi kalau server mengirim pesan error
penampung.onload = () => {
  const pesan = penampung.contentDocument.body.textContent;
  if (pesan) selesai(pesan);
};
</script>
</html>"""


def link_valid(url):
    host = urlparse(url).hostname or ""
    return any(host == d or host.endswith("." + d) for d in ALLOWED)


@app.get("/")
def index():
    return PAGE.replace("%NAMA%", escape(NAMA)).replace("%GITHUB%", escape(GITHUB))


@app.get("/info")
def info():
    url = request.args.get("url", "").strip()
    if not link_valid(url):
        return "Hanya link YouTube atau TikTok.", 400
    try:
        with yt_dlp.YoutubeDL({"noplaylist": True}) as ydl:
            data = ydl.extract_info(url, download=False)
    except Exception as e:
        print(e)
        return "Video tidak ditemukan. Cek linknya.", 500

    durasi = data.get("duration") or 0

    def ukuran(x):
        return x.get("filesize") or x.get("filesize_approx") or (x.get("tbr") or 0) * 125 * durasi

    def mb(byte):
        return round(byte / 1048576, 1) if byte else None

    formats = data.get("formats", [])
    audio = [x for x in formats if x.get("vcodec") == "none" and x.get("acodec") not in (None, "none")]
    m4a = [x for x in audio if x.get("ext") == "m4a"] or audio
    suara = ukuran(max(m4a, key=lambda x: x.get("abr") or x.get("tbr") or 0)) if m4a else 0

    groups = {}
    for x in formats:
        if x.get("vcodec") != "none" and x.get("height") and x.get("width"):
            groups.setdefault(min(x["width"], x["height"]), []).append(x)

    options = []
    for n in sorted((n for n in groups if n >= 144), reverse=True):
        # perkiraan: utamakan H.264 seperti saat mengunduh
        best = max(groups[n], key=lambda x: (str(x.get("vcodec")).startswith(("avc", "h264")), x.get("tbr") or 0))
        total = ukuran(best)
        if total and best.get("acodec") == "none":
            total += suara
        options.append({"label": f"{n}p MP4", "res": n, "mb": mb(total)})
    options.append({"label": "Musik MP3", "res": "mp3", "mb": mb(192 * 125 * durasi)})
    tiktok = "tiktok" in data.get("extractor", "").lower()
    base = "https://www.youtube.com/embed/"
    return {
        "title": data.get("title", "Video"),
        "thumbnail": data.get("thumbnail"),
        "embed": None if tiktok else base + data["id"],
        "uploader": data.get("uploader") or "",
        "duration": data.get("duration") or 0,
        "vertical": (data.get("height") or 0) > (data.get("width") or 0),
        "options": options,
    }


@app.get("/unduh")
def unduh():
    url = request.args.get("url", "").strip()
    res = request.args.get("res", "")
    if not link_valid(url) or not (res == "mp3" or res.isdigit()):
        return "Permintaan tidak valid.", 400

    with tempfile.TemporaryDirectory() as folder:
        opts = {
            "outtmpl": f"{folder}/%(title).80s.%(ext)s",
            "noplaylist": True,
            "windowsfilenames": True,
        }
        if res == "mp3":
            opts["format"] = "bestaudio/best"
            opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}]
        else:
            opts["format_sort"] = [f"res:{res}", "vcodec:h264", "acodec:aac"]
            opts["merge_output_format"] = "mp4"
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([url])
            file = next(Path(folder).iterdir())
        except Exception as e:
            print(e)
            return "Gagal mengunduh. Lihat detailnya di terminal.", 500
        content = BytesIO(file.read_bytes())
        name = file.name

    response = send_file(content, as_attachment=True, download_name=name)
    response.set_cookie(request.args.get("token", "t"), "1", max_age=60)
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
