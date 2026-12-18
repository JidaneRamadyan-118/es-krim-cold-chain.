"""Es Krim Cold Chain - Game Simulasi Lini Produksi Es Krim.

Jalankan:
    python main.py          -> mode game interaktif
    python main.py --demo   -> demo otomatis (sebelum vs sesudah upgrade Freezing)
"""
import sys

import analisis
import simulasi

MODAL_AWAL = 2_000_000
HARGA_JUAL_PER_LITER = 15_000
BIAYA_BAHAN_PER_LITER = 6_000
INPUT_AWAL = 80
DURASI_JAM = 8


def rupiah(angka):
    """Format angka menjadi 'Rp 1.234.567'."""
    return "Rp " + f"{int(round(angka)):,}".replace(",", ".")


def baca_angka(pesan, minimum, maksimum):
    """Meminta input bilangan bulat valid di antara minimum dan maksimum."""
    while True:
        teks = input(pesan).strip()
        if teks.lstrip("-").isdigit():
            nilai = int(teks)
            if minimum <= nilai <= maksimum:
                return nilai
        print(f"  Masukkan angka antara {minimum} dan {maksimum}.")


def hitung_laba(hasil):
    """Laba = penjualan - biaya bahan masuk."""
    pendapatan = hasil["produk_jadi"] * HARGA_JUAL_PER_LITER
    biaya = hasil["bahan_masuk"] * BIAYA_BAHAN_PER_LITER
    return pendapatan - biaya


def tampilkan_pabrik(pabrik, input_per_jam, modal):
    print("\n--- KONDISI PABRIK ---")
    print("Alur: " + " -> ".join(st["nama"] for st in pabrik))
    for st in pabrik:
        print(f"  {st['nama']:<14}: {st['kapasitas']} L/jam "
              f"(upgrade {rupiah(simulasi.BIAYA_UPGRADE[st['nama']])})")
    print(f"Input bahan : {input_per_jam} L/jam")
    print(f"Modal       : {rupiah(modal)}")


def tampilkan_hasil(hasil):
    print("\n--- HASIL PRODUKSI ---")
    print(f"Bahan masuk       : {hasil['bahan_masuk']:.1f} L")
    print(f"Es krim jadi      : {hasil['produk_jadi']:.1f} L")
    print(f"Rusak (cold chain): {hasil['rusak']:.1f} L")
    print(f"Masih dalam proses: {hasil['sisa_wip']:.1f} L")
    print(f"Laba shift ini    : {rupiah(hitung_laba(hasil))}")


def menu_upgrade(pabrik, modal):
    """Menampilkan pilihan upgrade; mengembalikan modal terbaru."""
    print("\n--- UPGRADE STASIUN ---")
    for i, st in enumerate(pabrik, start=1):
        print(f"{i}. {st['nama']:<14} +{simulasi.TAMBAHAN_PER_UPGRADE} L/jam "
              f"({rupiah(simulasi.BIAYA_UPGRADE[st['nama']])})")
    print("0. Batal")
    pilihan = baca_angka("Pilih stasiun: ", 0, len(pabrik))
    if pilihan == 0:
        return modal
    nama = pabrik[pilihan - 1]["nama"]
    biaya = simulasi.BIAYA_UPGRADE[nama]
    if modal < biaya:
        print("Modal tidak cukup!")
        return modal
    simulasi.upgrade_stasiun(pabrik, nama)
    print(f"{nama} di-upgrade. Biaya {rupiah(biaya)}.")
    return modal - biaya


def mode_game():
    pabrik = simulasi.buat_pabrik()
    modal = MODAL_AWAL
    input_per_jam = INPUT_AWAL
    hari = 1
    hasil_terakhir = None

    print("=" * 50)
    print("  ES KRIM COLD CHAIN - Simulasi Lini Produksi")
    print("=" * 50)
    print("Tugas Anda: temukan bottleneck dan maksimalkan laba!")

    while True:
        print(f"\n===== HARI {hari} | Modal {rupiah(modal)} =====")
        print("1. Lihat kondisi pabrik")
        print("2. Atur input bahan per jam")
        print("3. Jalankan shift produksi (8 jam)")
        print("4. Upgrade stasiun")
        print("5. Lihat analisis bottleneck terakhir")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_pabrik(pabrik, input_per_jam, modal)
        elif pilihan == "2":
            input_per_jam = baca_angka("Input bahan (L/jam, 10-200): ", 10, 200)
        elif pilihan == "3":
            hasil_terakhir = simulasi.jalankan_simulasi(pabrik, input_per_jam, DURASI_JAM)
            tampilkan_hasil(hasil_terakhir)
            modal += hitung_laba(hasil_terakhir)
            analisis.cetak_analisis(pabrik, hasil_terakhir)
            hari += 1
            if modal < 0:
                print("\nModal habis. GAME OVER!")
                break
        elif pilihan == "4":
            modal = menu_upgrade(pabrik, modal)
        elif pilihan == "5":
            if hasil_terakhir is None:
                print("Belum ada simulasi. Jalankan shift dulu (menu 3).")
            else:
                analisis.cetak_analisis(pabrik, hasil_terakhir)
        elif pilihan == "0":
            print(f"\nTerima kasih sudah bermain! Modal akhir: {rupiah(modal)}")
            break
        else:
            print("Menu tidak valid.")


def mode_demo():
    """Demo otomatis: bandingkan sebelum dan sesudah upgrade Freezing."""
    pabrik = simulasi.buat_pabrik()

    print("### SEBELUM UPGRADE ###")
    hasil1 = simulasi.jalankan_simulasi(pabrik, INPUT_AWAL, DURASI_JAM, seed=42)
    tampilkan_hasil(hasil1)
    analisis.cetak_analisis(pabrik, hasil1)
    laba1 = hitung_laba(hasil1)

    for _ in range(2):
        simulasi.upgrade_stasiun(pabrik, "Freezing")

    print("\n\n### SESUDAH 2x UPGRADE FREEZING ###")
    hasil2 = simulasi.jalankan_simulasi(pabrik, INPUT_AWAL, DURASI_JAM, seed=42)
    tampilkan_hasil(hasil2)
    analisis.cetak_analisis(pabrik, hasil2)
    laba2 = hitung_laba(hasil2)

    print(f"\nPeningkatan laba per shift: {rupiah(laba2 - laba1)}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        mode_demo()
    else:
        mode_game()
