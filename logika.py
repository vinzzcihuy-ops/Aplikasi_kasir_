BATAS_DISKON = 100000
PERSEN_DISKON = 10
KODE_PROMO = "UNDAR1965"
PERSEN_PROMO = 5


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def hitung(daftar, kode_promo=""):
    """daftar = list of (nama, harga, jumlah). Mengembalikan dict hasil hitung."""
    total = sum(h * j for _, h, j in daftar)
    diskon = total * PERSEN_DISKON // 100 if total >= BATAS_DISKON else 0
    promo_ok = kode_promo.strip().upper() == KODE_PROMO
    diskon_promo = total * PERSEN_PROMO // 100 if promo_ok else 0
    return {
        "total": total,
        "diskon": diskon,
        "diskon_promo": diskon_promo,
        "promo_ok": promo_ok,
        "total_bayar": total - diskon - diskon_promo,
    }
