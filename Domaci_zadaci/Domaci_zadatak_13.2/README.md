
## Struktura

Prema medallion strukturi, imamo tri sloja, bronze, silver i gold.
Svaka od tri sheme odgovara jednom sloju.


# raw (bronze layer)

    U raw shemi imamo tabele učitane iz Volume-a te sheme.
    Cilj nam je da te podatke ne menjamo.


# refined (silver layer)

    U silver shemi imamo tabele dostave, kurirske_sluzbe i zone_dostave,
    prečišćene i objedinjene.

    Cilj nam je da sačuvamo ove podatke jer ćemo njih koristiti za stvaranje tabela u sledećem sloju.

# modeled (gold layer)

    U gold shemi smo napravili tabele dostave_po_danu i kasnjenja.

    Cilj nam je da ove podatake koriste analitičari ili AI agenti.
