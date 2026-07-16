from pembersihan import bersihkan_data
from inventori import bina_inventori, kemaskini_stok
from cadangan import analisis_genre
from pesanan import proses_pesanan


# ==========================
# DATA MENTAH (KUMPULAN G)
# ==========================

# String
data_mentah = " b019:aLgOrItMa pEmUlA:40.00:15 , b020:sAiNs kOgNiTif:66.90:4 , b021:vIrTuAl rEaLiTy:70.00:0 "


# ==========================
# PEMBERSIHAN DATA
# ==========================

senarai_data_buku = bersihkan_data(data_mentah)


# ==========================
# BINA INVENTORI
# ==========================

inventori = bina_inventori(senarai_data_buku)


# ==========================
# KEMAS KINI STOK
# ==========================

kemaskini_stok(inventori, "B020", 10)


# ==========================
# ANALISIS GENRE
# ==========================

genre_haziq = {
    "Teknologi",
    "Sains",
    "Biografi",
    "Fiksyen"
}

genre_siti = {
    "Masakan",
    "Sains",
    "Novel",
    "Teknologi",
    "Kesihatan"
}

genre_bersama, genre_haziq_sahaja, semua_genre = analisis_genre(
    genre_haziq,
    genre_siti
)


# ==========================
# PESANAN PELANGGAN
# ==========================

pesanan_pelanggan = [
    "B019",
    "B021",
    "B019",
    "B999"
]

jumlah_bil, buku_gagal_dibeli, inventori = proses_pesanan(
    inventori,
    pesanan_pelanggan
)


# ==========================
# PAPARAN AKHIR
# ==========================

print("\n==============================")
print("   KEADAAN AKHIR INVENTORI")
print("==============================")

# For loop
for id_buku, data in inventori.items():
    tajuk, harga, stok = data

    print(
        f"{id_buku:<5} | "
        f"{tajuk:<25} | "
        f"RM {harga:>6.2f} | "
        f"Stok: {stok}"
    )


print("\n==============================")
print("     ANALISIS SET GENRE")
print("==============================")

print("Genre Bersama       :", genre_bersama)
print("Genre Haziq Sahaja  :", genre_haziq_sahaja)
print("Semua Genre         :", semua_genre)


print("\n==============================")
print("       JUMLAH BIL")
print("==============================")

print(f"RM {jumlah_bil:.2f}")


print("\n==============================")
print("   BUKU GAGAL DIBELI")
print("==============================")

print(buku_gagal_dibeli)