def bersihkan_data(data_mentah):
    """
    Membersihkan data mentah dan menukarkannya kepada
    senarai data buku.

    Parameter:
        data_mentah (str): String data mentah.

    Return:
        list: Senarai data buku.
    """

    data_bersih = data_mentah.strip()
    senarai_buku = data_bersih.split(",")

    senarai_data_buku = []

# For loop
    for item in senarai_buku:
        item = item.strip()

        bahagian = item.split(":")

# Comparison Operator
        if len(bahagian) != 4:
            print(f"Ralat format data: {item}")
            continue

        id_buku = bahagian[0].upper()

        tajuk = bahagian[1]
        tajuk = tajuk.replace("\n", " ")
        tajuk = tajuk.title()

        try:
            harga = float(bahagian[2].replace(" ", ""))
        except ValueError:
            print(f"Ralat harga bagi {id_buku}")
            continue

        try:
            stok = int(bahagian[3])
        except ValueError:
            print(f"Ralat stok bagi {id_buku}")
            continue

        senarai_data_buku.append([
            id_buku,
            tajuk,
            harga,
            stok
        ])

    return senarai_data_buku