"""Modul analisis bottleneck untuk lini produksi es krim."""


def hitung_utilisasi(stasiun):
    """Utilisasi (%) = total diproses / total kapasitas tersedia."""
    if stasiun["total_kapasitas"] == 0:
        return 0.0
    return stasiun["total_proses"] / stasiun["total_kapasitas"] * 100


def rata_rata_antrian(stasiun):
    """Rata-rata panjang antrian (liter) selama simulasi."""
    riwayat = stasiun["riwayat_antrian"]
    if len(riwayat) == 0:
        return 0.0
    return sum(riwayat) / len(riwayat)


def cari_bottleneck(pabrik):
    """Bottleneck = stasiun dengan utilisasi tertinggi;
    jika seri, pilih yang antriannya paling panjang."""
    terpilih = pabrik[0]
    for st in pabrik[1:]:
        u_st = round(hitung_utilisasi(st))
        u_terpilih = round(hitung_utilisasi(terpilih))
        if u_st > u_terpilih:
            terpilih = st
        elif u_st == u_terpilih and rata_rata_antrian(st) > rata_rata_antrian(terpilih):
            terpilih = st
    return terpilih


def status_stasiun(utilisasi):
    """Mengelompokkan stasiun berdasarkan tingkat utilisasi."""
    if utilisasi >= 95:
        return "KRITIS"
    elif utilisasi >= 80:
        return "SIBUK"
    elif utilisasi >= 50:
        return "NORMAL"
    return "LONGGAR"


def bar(persen, lebar=20):
    """Bar teks sederhana, misal [##########----------]."""
    isi = int(round(persen / 100 * lebar))
    isi = max(0, min(lebar, isi))
    return "[" + "#" * isi + "-" * (lebar - isi) + "]"


def cetak_analisis(pabrik, hasil):
    """Mencetak tabel utilisasi, bottleneck, dan rekomendasi."""
    print("\n" + "=" * 66)
    print(" LAPORAN ANALISIS BOTTLENECK")
    print("=" * 66)
    print(f"{'Stasiun':<14}{'Kap(L/j)':>9}{'Utilisasi':>11}  {'Grafik':<22}{'Antrian':>8}  Status")
    print("-" * 66)
    for st in pabrik:
        u = hitung_utilisasi(st)
        print(f"{st['nama']:<14}{st['kapasitas']:>9}{u:>10.1f}%  {bar(u):<22}"
              f"{rata_rata_antrian(st):>8.1f}  {status_stasiun(u)}")
    print("-" * 66)

    bn = cari_bottleneck(pabrik)
    print(f"Bottleneck : {bn['nama']} (utilisasi {hitung_utilisasi(bn):.1f}%, "
          f"antrian rata-rata {rata_rata_antrian(bn):.1f} L)")
    print(f"Gangguan   : {hasil['jumlah_gangguan']}x pada Freezing selama {hasil['durasi_jam']} jam")

    print("\nREKOMENDASI:")
    if hitung_utilisasi(bn) >= 95:
        print(f"- Upgrade stasiun {bn['nama']} karena membatasi output seluruh lini.")
        if bn["nama"] == "Freezing":
            print("- Adonan menumpuk menunggu pembekuan sehingga rentan rusak (cold chain).")
            print("  Naikkan kapasitas Freezing atau kurangi input per jam.")
    else:
        print("- Tidak ada bottleneck parah. Anda bisa menaikkan input per jam.")
    longgar = [st["nama"] for st in pabrik if hitung_utilisasi(st) < 50]
    if len(longgar) > 0:
        print("- Kapasitas belum terpakai optimal di: " + ", ".join(longgar))
