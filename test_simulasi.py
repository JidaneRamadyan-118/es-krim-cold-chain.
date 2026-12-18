"""Tes sederhana. Jalankan: python test_simulasi.py"""
import analisis
import simulasi


def test_freezing_adalah_bottleneck():
    pabrik = simulasi.buat_pabrik()
    simulasi.jalankan_simulasi(pabrik, 80, 8, seed=1)
    assert analisis.cari_bottleneck(pabrik)["nama"] == "Freezing"


def test_upgrade_menambah_kapasitas():
    pabrik = simulasi.buat_pabrik()
    awal = pabrik[3]["kapasitas"]
    simulasi.upgrade_stasiun(pabrik, "Freezing")
    assert pabrik[3]["kapasitas"] == awal + simulasi.TAMBAHAN_PER_UPGRADE


def test_massa_terjaga():
    pabrik = simulasi.buat_pabrik()
    h = simulasi.jalankan_simulasi(pabrik, 80, 8, seed=3)
    total = h["produk_jadi"] + h["rusak"] + h["sisa_wip"]
    assert abs(total - h["bahan_masuk"]) < 0.001


if __name__ == "__main__":
    test_freezing_adalah_bottleneck()
    test_upgrade_menambah_kapasitas()
    test_massa_terjaga()
    print("Semua tes lulus.")
