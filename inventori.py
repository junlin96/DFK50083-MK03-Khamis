def bina_inventori(senarai_data_buku):
    """
    Membina kamus inventori daripada senarai data buku.

    Parameter:
        senarai_data_buku (list): Senarai data buku.

    Return:
        dict: Kamus inventori.
    """

    inventori = {}

# For loop
    for data in senarai_data_buku:
        id_buku = data[0]
        tajuk = data[1]
        harga = data[2]
        stok = data[3]

        inventori[id_buku] = (tajuk, harga, stok)

    return inventori


def kemaskini_stok(inventori, id_buku, jumlah_tambahan):
    """
    Menambah stok buku secara dinamik.

    Parameter:
        inventori (dict): Kamus inventori.
        id_buku (str): ID buku.
        jumlah_tambahan (int): Bilangan stok yang ingin ditambah.

    Return:
        dict: Inventori yang telah dikemas kini.
    """

    id_buku = id_buku.upper()

# If-else & Membership Operator
    if id_buku in inventori:
        tajuk, harga, stok = inventori[id_buku]

# Arithmetic Operator
        stok_baru = stok + jumlah_tambahan

        inventori[id_buku] = (
            tajuk,
            harga,
            stok_baru
        )

        print(f"Stok {id_buku} berjaya dikemas kini (+{jumlah_tambahan}).")

    else:
        print(f"Ralat: ID buku {id_buku} tidak dijumpai.")

    return inventori