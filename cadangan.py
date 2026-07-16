def analisis_genre(genre_haziq, genre_siti):
    """
    Menganalisis genre menggunakan operasi set.

    Parameter:
        genre_haziq (set): Set genre Haziq.
        genre_siti (set): Set genre Siti.

    Return:
        tuple:
            genre_bersama,
            genre_haziq_sahaja,
            semua_genre
    """

    genre_bersama = genre_haziq.intersection(genre_siti)

    genre_haziq_sahaja = genre_haziq.difference(genre_siti)

    semua_genre = genre_haziq.union(genre_siti)

    return (
        genre_bersama,
        genre_haziq_sahaja,
        semua_genre
    )