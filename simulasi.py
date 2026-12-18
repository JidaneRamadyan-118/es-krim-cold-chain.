"""Modul inti simulasi lini produksi Es Krim Cold Chain.

Alur stasiun: Mixing -> Pasteurisasi -> Aging -> Freezing -> Filling
Satuan: liter adonan per jam.
"""
import random

URUTAN_STASIUN = ["Mixing", "Pasteurisasi", "Aging", "Freezing", "Filling"]

# Kapasitas awal (liter/jam). Freezing sengaja paling kecil -> bottleneck.
KAPASITAS_AWAL = {
    "Mixing": 120,
    "Pasteurisasi": 100,
    "Aging": 110,
    "Freezing": 60,
    "Filling": 90,
}

# Biaya sekali upgrade (rupiah) dan tambahan kapasitasnya (liter/jam)
BIAYA_UPGRADE = {
    "Mixing": 300_000,
    "Pasteurisasi": 350_000,
    "Aging": 400_000,
    "Freezing": 900_000,
    "Filling": 300_000,
}
TAMBAHAN_PER_UPGRADE = 15

# Aturan cold chain: adonan yang menunggu terlalu banyak di depan Freezing
# tidak terjaga suhunya, sehingga sebagian rusak setiap jam.
BATAS_ANTRIAN_FREEZING = 150   # liter
PERSEN_RUSAK = 0.05            # 5% dari kelebihan antrian per jam

# Gangguan acak: pemadaman listrik/kompresor turun -> kapasitas Freezing separuh
PELUANG_GANGGUAN = 0.15
FAKTOR_GANGGUAN = 0.5


def buat_pabrik():
    """Membuat daftar stasiun (list of dict) dengan kapasitas awal."""
    pabrik = []
    for nama in URUTAN_STASIUN:
        pabrik.append({
            "nama": nama,
            "kapasitas": KAPASITAS_AWAL[nama],
            "antrian": 0.0,
            "total_proses": 0.0,
            "total_kapasitas": 0.0,
            "riwayat_antrian": [],
        })
    return pabrik


def reset_statistik(pabrik):
    """Mengosongkan antrian dan statistik sebelum simulasi baru."""
    for st in pabrik:
        st["antrian"] = 0.0
        st["total_proses"] = 0.0
        st["total_kapasitas"] = 0.0
        st["riwayat_antrian"] = []


def upgrade_stasiun(pabrik, nama):
    """Menambah kapasitas stasiun. Mengembalikan biaya, atau 0 jika nama salah."""
    for st in pabrik:
        if st["nama"] == nama:
            st["kapasitas"] += TAMBAHAN_PER_UPGRADE
            return BIAYA_UPGRADE[nama]
    return 0


def jalankan_simulasi(pabrik, input_per_jam, durasi_jam=8, seed=None):
    """Menjalankan simulasi per jam dan mengembalikan ringkasan hasil (dict)."""
    if seed is not None:
        random.seed(seed)
    reset_statistik(pabrik)

    produk_jadi = 0.0
    bahan_masuk = 0.0
    rusak = 0.0
    jumlah_gangguan = 0
    idx_freezing = URUTAN_STASIUN.index("Freezing")

    for _ in range(durasi_jam):
        # 1. bahan baku masuk ke stasiun pertama
        pabrik[0]["antrian"] += input_per_jam
        bahan_masuk += input_per_jam

        # 2. cek gangguan acak pada Freezing
        gangguan = random.random() < PELUANG_GANGGUAN
        if gangguan:
            jumlah_gangguan += 1

        # 3. proses dari stasiun pertama ke terakhir (aliran kontinu:
        #    adonan yang selesai langsung diteruskan ke stasiun berikutnya)
        for i in range(len(pabrik)):
            st = pabrik[i]
            kapasitas_efektif = st["kapasitas"]
            if i == idx_freezing and gangguan:
                kapasitas_efektif = st["kapasitas"] * FAKTOR_GANGGUAN

            diproses = min(st["antrian"], kapasitas_efektif)
            st["antrian"] -= diproses
            st["total_proses"] += diproses
            st["total_kapasitas"] += kapasitas_efektif

            if i == len(pabrik) - 1:
                produk_jadi += diproses
            else:
                pabrik[i + 1]["antrian"] += diproses

        # 4. cold chain: adonan menumpuk di depan Freezing -> sebagian rusak
        antrian_freezing = pabrik[idx_freezing]["antrian"]
        if antrian_freezing > BATAS_ANTRIAN_FREEZING:
            kerusakan = (antrian_freezing - BATAS_ANTRIAN_FREEZING) * PERSEN_RUSAK
            pabrik[idx_freezing]["antrian"] -= kerusakan
            rusak += kerusakan

        # 5. catat panjang antrian tiap stasiun
        for st in pabrik:
            st["riwayat_antrian"].append(st["antrian"])

    sisa_wip = sum(st["antrian"] for st in pabrik)
    return {
        "bahan_masuk": bahan_masuk,
        "produk_jadi": produk_jadi,
        "rusak": rusak,
        "sisa_wip": sisa_wip,
        "jumlah_gangguan": jumlah_gangguan,
        "durasi_jam": durasi_jam,
    }
