### Medallion tok za projekat BrzaKorpa

    U projektu BrzaKorpa imamo podatke vezane za dostavu paketa kurirskih službi na teritoriji Srbije. Podaci su raspoređeni u više fajlova CSV formata i jedan fajl JSON formata.

    Za obradu podataka pripremili smo tri sheme, bronzanu, srebrnu i zlatnu tako da odgovaraju svakom od tri sloja medallion toka.

## Bronze sloj

    U bronzani sloj smo učitali podatke u odgovarajuće tabele iz Volume-a ranije poznate sheme source (folder sirovi_fajlovi). Podatke u bronzanom sloju nismo menjali, već su ostavljeni takvi kakvi su stigli u source/Volume/sirovi_fajlovi. 

    Jedini dodatak podacima iz ovih fajlova su kolone 'izvorni_fajl' i 'ucitano_ts' koje opisuju iz kog fajla je podatak učitan u tabelu i vreme i datum učitavanja.


## Silver sloj

    U srebrnom sloju vršimo prečišćavanje podataka učitanih u bronzanom sloju.

    Cilj nam je da iz table 'dostave' izbacimo duplikate, redove u kojima ocena kupaca ima negativnu vrednost,
    kao i redove u kojima je vreme dostave pošiljke ranije u odnosu vreme preuzimanja pošiljke od strane kurirske službe. 

    U ovom sloju takođe dodajemo kolonu 'trajanje_min' koja opisuje koliko vremena je prošlo između preuzimanja pošiljke i dostave pošiljke, izraženo u minutima.


## Gold sloj

    U zlatnom sloju izdvajamo dve tabele pogodne za analizu podataka prikupljenih za mesec januar 2024.

    Tabela 'dostave_po_danu' sadrži tri kolone, datum dostava, ukupan broj dostava obavljen na taj dan, kao i ukupnu vrednost tih dostava.
    
    -Pogodnosti prikazivanja podataka na ovaj načim mogu biti praćenje promene ukupnog broja dostava u mesecu, kao i prikazivanje koji danu su bili najbolji za biznis.

    -- Jedan red predstavlja dostave za jedan dan u celoj zemlji.



    Druga tabela u zlatnom sloju je tabela 'dostave_po_regionu_i_sluzbi' koja sadrži kolone 'region', 'kurirska služba', 'broj dostava', 'prosečno trajanje min' i 'procenat kasnih'. Predstavlja tabelu ukupnih dostava po regionu i službi, a uz to sadrži podatak o procentu zakasnelih dostava u odnosu na obećano vreme dostave svake od službi.

    -Pogodnosti prikazivanja podataka na ovaj način su to što se lako može videti efikasnost različitih ogranaka službi i prostor za napredak.

    -- Jedan red predstavlja dostave i procenat kašnjenja za jednu službu u jednom regionu.
