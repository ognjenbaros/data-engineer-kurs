### Medallion tok za projekat BrzaKorpa

    U projektu BrzaKorpa imamo podatke vezane za dostavu paketa kurirskih službi na teritoriji Srbije. Podaci su raspoređeni u više fajlova CSV formata i jedan fajl JSON formata.

    Za obradu podataka pripremili smo tri sheme, bronzanu(raw), srebrnu(refined) i zlatnu(modeled) tako da odgovaraju svakom od tri sloja medallion toka.

## Bronze sloj

    U bronzani sloj smo učitali podatke u odgovarajuće tabele iz Volume-a sheme raw, folder raw_files. Podatke u bronzanom sloju nismo menjali, već su ostavljeni takvi kakvi su stigli u raw/Volume/raw_files. 

    Jedini dodatak podacima iz ovih fajlova je kolona 'source_file' koja opisuje iz kog fajla je podatak učitan u tabelu.


## Silver sloj

    U srebrnom sloju vršimo prečišćavanje podataka učitanih u bronzanom sloju.

    Cilj nam je da iz table 'dostave' izbacimo duplikate, redove u kojima je package_count 0 (dok zadržavamo redove gde je package_count NULL), redove u kojima delivery_fee ima negativnu vrednost, redove gde je delivery_distance 0 ili manje i veće od 100, kao i redove u kojima je vreme dostave pošiljke ranije u odnosu vreme preuzimanja pošiljke od strane kurirske službe. 

    U ovom sloju takođe dodajemo kolonu 'delivery_lenght_min' koja opisuje koliko vremena je prošlo između preuzimanja pošiljke i dostave pošiljke, izraženo u minutima.


## Gold sloj

    U zlatnom sloju izdvajamo dve tabele pogodne za analizu podataka prikupljenih za mesec februar 2024.

    Tabela 'dostave_po_danu' sadrži tri kolone, datum dostava, ukupan broj dostava obavljen na taj dan, kao i ukupnu vrednost tih dostava.
    
    -Pogodnosti prikazivanja podataka na ovaj načim mogu biti praćenje promene ukupnog broja dostava u mesecu, kao i prikazivanje koji danu su bili najbolji za biznis.

    -- Jedan red predstavlja dostave za jedan dan u celoj zemlji.



    Druga tabela u zlatnom sloju je tabela 'kasnjenja' koja sadrži kolone 'region', 'courier_name', 'total_deliveries', 'average_delivery_length_min' i 'late_delivery_percentage'. Predstavlja tabelu ukupnih dostava po regionu i službi, a uz to sadrži podatke o prosečnom trajanju dostave paketa, kao i o procentu zakasnelih dostava u odnosu na obećano vreme dostave svake od službi.

    -Pogodnosti prikazivanja podataka na ovaj način su to što se lako može videti efikasnost različitih ogranaka službi i prostor za napredak.

    -- Jedan red predstavlja dostave i procenat kašnjenja za jednu službu u jednom regionu.
