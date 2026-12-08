
## Zavisnosti

    S obzirom na to da:
    - statistika zavisi od dostave,
    - izveštaj zavisi od dostave i kurira,
    - provera zavisi od izveštaja i statistike


    Pretpostavljam da bi bilo suvišno uspostaviti zavisnost između provere i (dostave i kurira), jer svakako ako se ne izvrši npr. dostava, neće se izvršiti ni statistika,
    a samim tim ni provera.