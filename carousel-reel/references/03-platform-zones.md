# Spesifikasi Platform & UI Safe-Zone (carousel-reel)

## 1. Matriks Dimensi Kanvas

| Platform | Rasio | Resolusi Render | Batas Slide | Catatan Format |
| :--- | :--- | :--- | :--- | :--- |
| **Instagram (Utama)** | `4:5` | `1080 x 1350` px | 2–20 slide | Standar terbaik untuk *feed* & retensi baca. |
| **Instagram (Tall Grid)** | `3:4` | `1080 x 1440` px | 2–20 slide | Mengisi penuh pratinjau grid profil terbaru. |
| **TikTok (Photo Mode / Video)** | `9:16` | `1080 x 1920` px | 4–35 slide | Wajib 4+ slide agar tidak dianggap video statis 1 frame. |
| **Facebook (Universal / Ads)** | `1:1` | `1080 x 1080` px | 2–10 slide | Paling aman untuk lintas perangkat & iklan carousel. |

## 2. Aturan Padding & UI Safe-Zone (Anti-Tertutup Tombol)
Skrip `qa_preview.py` akan menolak hasil render jika elemen teks utama masuk ke zona terlarang berikut:
- **Instagram (`1080x1350`):**
  - Margin aman minimal: Atas `90px`, Bawah `110px`, Kiri/Kanan `80px`.
  - **Jebakan Grid Profil:** Pada Slide 1 (Cover), pastikan judul utama berada di dalam area tengah `1080x1080` px (`135px` dari atas dan bawah) agar tidak terpotong saat dilihat di halaman profil.
- **TikTok (`1080x1920`):**
  - **Zona Terlarang Bawah:** Sisakan **`660px` kosong dari bawah** (area deskripsi/caption, musik, dan bilah navigasi).
  - **Zona Terlarang Kanan:** Sisakan **`120px` kosong dari kanan** (area tombol Profil, Like, Komentar, Bookmark, Share).
  - **Zona Terlarang Atas:** Sisakan **`150px` kosong dari atas** (area tab *Following / For You*).
  - Area aktif teks TikTok berada di kotak: `Top: 160px`, `Left: 70px`, `Right: 140px`, `Bottom: 680px`.
- **Facebook (`1080x1080`):**
  - Margin aman minimal: `80px` di seluruh sisi. Hindari menaruh nomor halaman terlalu mepet ke sudut kanan atas agar tidak bertabrakan dengan indikator jumlah slide bawaan aplikasi.
