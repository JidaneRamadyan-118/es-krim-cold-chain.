# 🍦 Es Krim Cold Chain

Game simulasi lini produksi es krim berbasis teks (Python) dengan **analisis bottleneck** pada stasiun pembekuan.
Proyek tugas akhir mata kuliah **Logika Pemrograman**.

## Alur Produksi

```
Mixing → Pasteurisasi → Aging → Freezing → Filling
```

| Stasiun      | Kapasitas awal (L/jam) | Keterangan                         |
|--------------|-----------------------:|------------------------------------|
| Mixing       | 120                    | Pencampuran bahan                  |
| Pasteurisasi | 100                    | Pemanasan untuk membunuh bakteri   |
| Aging        | 110                    | Pendiaman adonan pada suhu dingin  |
| **Freezing** | **60**                 | **Bottleneck** (kapasitas terkecil)|
| Filling      | 90                     | Pengisian ke kemasan               |

## Konsep Game

- Atur **input bahan per jam**, lalu jalankan shift 8 jam.
- Program menghitung **utilisasi** tiap stasiun dan panjang antrian, lalu menentukan **bottleneck**.
- **Aturan cold chain:** adonan yang menumpuk di depan Freezing melebihi 150 L akan rusak 5% per jam.
- **Gangguan acak:** 15% peluang per jam kompresor Freezing turun ke 50% kapasitas.
- Gunakan laba untuk **upgrade stasiun** yang tepat. Upgrade stasiun non-bottleneck tidak menambah output!

## Cara Menjalankan

Butuh Python 3.8+ (tanpa library tambahan).

```bash
python main.py          # mode game interaktif
python main.py --demo   # demo otomatis sebelum vs sesudah upgrade
python test_simulasi.py # menjalankan tes
```

## Struktur Proyek

```
es-krim-cold-chain/
├── main.py            # menu game dan alur permainan
├── simulasi.py        # mesin simulasi lini produksi
├── analisis.py        # utilisasi, deteksi bottleneck, rekomendasi
├── test_simulasi.py   # tes sederhana
├── README.md
└── .gitignore
```

## Konsep Logika Pemrograman yang Dipakai

- **Percabangan** (`if/elif/else`): menu, status stasiun, validasi modal
- **Perulangan** (`for`, `while`): simulasi per jam, loop menu game
- **Fungsi**: pemisahan logika simulasi, analisis, dan tampilan
- **Struktur data**: list dan dictionary untuk data stasiun
- **Validasi input**: `baca_angka()`

## Rumus Utama

```
Utilisasi = total diproses / total kapasitas tersedia × 100%
Bottleneck = stasiun dengan utilisasi tertinggi (seri → antrian terpanjang)
```

## Penulis

1. Muh Jidane Ramadyan H (2610312118)
2. Clara Lafly Andika (2610312124)
3. Aura Cahaya Khamilah (2610312126)
4. Clara Lafly Andika (2610312124)
