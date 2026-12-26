## Odgovori na pitanja postavljena u domaćem 18.1


### Zadatak 1.3
 - Da li je test prošao ili dobio WARN?
        Kada smo podesili severity, test je prošao, ali smo dobili žuto obaveštenje ('warn')
 - Da li je dbt nastavio izvršavanje?
        Kada smo podesili severity, dbt je nastavio izvršavanje
 - Koja je razlika u ponašanju kada se ukloni severity: warn?
        Kada ne podesimo severity warn, osnovno podešavanje je error,
        odnosno izvršavanje se prekida, dok za severity warn dobijamo
        upozorenje, ali se izvršava sve do kraja

### Zadatak 2.3
 - U modelu agg_dostave_po_trajanju omogućiti da se analiziraju
   samo dostave čiji je order_value veći od vrednosti definisane
   promenljivom.

 - Zatim pokrenuti model sa drugačijom vrednošću:
   dbt run --select agg_dostave_po_trajanju --vars '{minimalna_vrednost: 1000}'

 - Objasniti da li je promena uticala na vrednost zapisanu u
   dbt_project.yml.

   Promena je uticala na to da je vrednost naše globalne promenljive
   postala 1000, umesto 500 kako je upisano u dbt_project.yml,
   odnosno vrednost koju smo dodelili u komandnoj liniji ima prioritet
   u odnosu na osnovnu vrednost zapisanu u dokumentaciji.

   Jer smo podesili promenljivu minimalna_vrednost na 1000
   iz agg_dostave_po_trajanju je 'nestalo' 316 dostava,
   odnosno one koje imaju vrednost izmešu 500 i 1000 