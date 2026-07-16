def proses_pesanan(inventori, pesanan_pelanggan):
    """
    Memproses pesanan pelanggan.

    Parameter:
        inventori (dict): Kamus inventori.
        pesanan_pelanggan (list): Senarai ID buku.

    Return:
        tuple:
            jumlah_bil,
            buku_gagal_dibeli,
            inventori
    """

    jumlah_bil = 0.0
    buku_gagal_dibeli = []

# For loop & Membership Operator
    for id_buku in pesanan_pelanggan:

# If-else
        if id_buku not in inventori:
            print(f"Ralat: Buku {id_buku} tidak wujud!")
            buku_gagal_dibeli.append(id_buku)
            continue

        tajuk, harga, stok = inventori[id_buku]

# If-else & Comparison Operator
        if stok > 0:

# Arithmetic Operator
            jumlah_bil += harga

            inventori[id_buku] = (
                tajuk,
                harga,
                stok - 1
            )

        else:

            print(f"Maaf, Buku '{tajuk}' telah habis stok!")
            buku_gagal_dibeli.append(id_buku)

    return (
        jumlah_bil,
        buku_gagal_dibeli,
        inventori
    )