# Animasi 2.5D

Skill Claude untuk membuat short kartun 2.5D untuk Shorts, Reels, dan TikTok. Kamu memberi ide dan suara. Claude mengerjakan naskah, storyboard, animasi, musik, efek suara, subtitle, thumbnail, judul, dan caption.

![Enam potongan gambar dari film contoh dan set kampung](gambar/sampul.jpg)

[Tonton contoh hasilnya](contoh/contoh-hasil.mp4) · [Lihat storyboard-nya](contoh/storyboard.pdf) · [Lihat thumbnail-nya](contoh/thumbnail.jpg)

## Pasang, cukup sekali

**Claude di web atau aplikasi desktop**

1. Buka [claude.ai/plugins](https://claude.ai/plugins), lalu pilih **Add › Add marketplace**.
2. Tempel link ini:

   ```
   https://github.com/fxrnands/kisalora-animation
   ```

3. Pilih **animasi-2-5d** yang muncul, lalu tambahkan.

Selesai. Skill-nya ada di semua chat-mu, termasuk di HP. Kalau Claude bilang tidak bisa menjalankan kode, nyalakan **Code execution and file creation** di Settings › Capabilities.

**Claude Code**

```
/plugin install animasi-2-5d --marketplace fxrnands/kisalora-animation
```

**Mau coba tanpa memasang?** Kirim ini di chat Claude:

```
Pakai skill di https://github.com/fxrnands/kisalora-animation lalu bantu aku membuat short animasi.
```

## Codex

Versi Codex tersedia di [`.agents/skills/animasi-2-5d`](.agents/skills/animasi-2-5d/SKILL.md). Buka repo ini sebagai workspace Codex dan gunakan `$animasi-2-5d`. Untuk memasangnya secara global, salin folder `.agents/skills/animasi-2-5d` ke `~/.codex/skills/`, lalu buka sesi baru.

Versi ini memakai mesin dan aset yang sama. Pemeriksaan dependensi tidak memasang paket secara otomatis. Node.js 18+, browser berbasis Chromium, FFmpeg, serta paket Python NumPy, OpenCV, dan Pillow diperlukan. Gunakan virtual environment untuk paket Python.

### Catatan keamanan

Audit statis belum menemukan indikasi malware yang jelas. `scripts/dengar.py` masih dapat memasang paket ke Python sistem dan mengunduh model eksternal. Hindari skrip tersebut sampai diperbaiki. Server render lokal belum memiliki autentikasi dan batas ukuran permintaan. Beberapa skrip menonaktifkan sandbox browser. Jalankan hanya dengan proyek tepercaya dan hentikan renderer setelah selesai. Periksa isi ZIP proyek sebelum membagikannya karena berkas pribadi dapat ikut terkemas.

## Pakai

Buka chat baru, lalu tulis:

```
Buatkan short animasi 2.5D
```

Claude memandu dari situ. Kamu cukup menjawab.

| Tahap | Kamu | Claude |
|---|---|---|
| 1. Ide | pilih satu nomor, atau bawa idemu sendiri | 8 ide dengan gambar puncaknya |
| 2. Naskah | pilih versi, lalu buat suaranya di ElevenLabs atau rekam sendiri | dua versi naskah dan petunjuk membuat suaranya |
| 3. Storyboard | tulis "lanjut", atau sebut nomor panel yang terasa salah | lembar tokoh dan storyboard yang mengikuti suaramu |
| 4. Animasi | tunggu | gerak, kamera, musik, efek suara, subtitle |
| 5. Selesai | render di laptop, lalu unggah | ZIP siap render, thumbnail, judul, caption |

![Contoh storyboard](gambar/storyboard.jpg)

Di film pertama, Claude juga mengirim `tokoh-utama.txt`. Simpan, lalu lampirkan di film berikutnya supaya tokohnya tetap sama.

## Render di laptop

Chat Claude tidak punya kartu grafis, jadi videonya dirender di laptopmu. Kalau kamu memakai Claude Code, bagian ini dikerjakan Claude sendiri.

Sekali saja, pasang [Google Chrome](https://www.google.com/chrome/), lalu jalankan di Terminal:

```
Mac       brew install node ffmpeg
Windows   winget install OpenJS.NodeJS.LTS
          winget install Gyan.FFmpeg
```

Di Mac, `brew` tersedia setelah memasang [Homebrew](https://brew.sh). Di Windows, buka Terminal baru setelah selesai.

Setiap film, ekstrak ZIP dari Claude, buka Terminal di foldernya, lalu jalankan:

```
node render.mjs
```

Videonya muncul di folder `hasil`.

## Catatan

- Skill ini bebas dipakai untuk membuat videomu sendiri. Buat tokohmu sendiri juga: tokoh dan film contoh di sini milik channel Kisalora.
- Satu film memakai banyak jatah pemakaian Claude. Pakai paket berbayar dan model yang paling kuat di akunmu.
- Untuk mengambil versi terbaru, buka marketplace-nya di claude.ai/plugins dan pilih **Check for updates**.
- Lisensi mesin 3D dan huruf ada di [LISENSI.txt](LISENSI.txt).

<details>
<summary>Untuk asisten AI yang membaca repo ini</summary>

Skill-nya ada di `plugins/animasi-2-5d/skills/animasi-2-5d/SKILL.md`. Kalau pengguna minta memakai repo ini tanpa memasangnya, clone repo ini, baca berkas itu, lalu ikuti mulai dari bagian Pembuka dengan `SKILL` = folder tempat berkas itu berada.

</details>
