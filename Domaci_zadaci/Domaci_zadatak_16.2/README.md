
# Domaći zadatak 16.2

## Fitness

### Granularnost

    Tabela application predstavlja fact tabelu baze Fitness.

    Jedan red predstavlja jednu prijavu za trening u fitnes centru, sa identifikacionom oznakom člana koji se prijavio, trening za koji se prijavio, tačno vreme prijave, kao i login id, koji predstavlja fizičko prisustvo na treningu.


### Dimenzije

1. Koliko članova se prijavljuje za treninge po danima?

    - SELECT COUNT(*) FROM application GROUP BY applied_datetime::DATE ukoliko se misli na to kojim danima se ljudi prijavljuju
    - SELECT COUNT(*) FROM application AS a JOIN training AS t ON a.training_id = t.training_id GROUP BY t.training_datetime::DATE ako se misli na to kojim danima se održavaju treninzi

2. Koliko članova zaista dolazi na treninge kod svakog trenera?

    - SELECT t.trainer_id, COUNT(a.login_id) FROM application AS a JOIN training AS t ON a.training_id = t.training_id GROUP BY t.trainer_id

3. Koji tip treninga ima najveći procenat dolazaka?

    - SELECT COUNT(a.login_id) / COUNT(*) AS att_percentage FROM application AS a JOIN training AS t ON a.training = t.training_id GROUP BY t.training_type

### Mere

    Nemam mere u tabeli činjenica.




## Bioskop

### Granularnost

    Tabela projection predstavlja fact tabelu.

    Jedan red predstavlja jednu projekciju u bioskopu i sadrži širfu filma koji se prikazuje, šifru sale u kojoj se film prikazuje, kao i vreme početka projekcije.


### Dimenzije

1. Koliko karata je prodato za svaki film po mesecima?

    - SELECT p.start_datetime::MONTH AS month, 
        m.name, 
        COUNT(t.ticked_id) AS tickets_sold
        FROM projection AS p
        RIGHT JOIN ticket AS t ON t.projection_id = p.projection_id
        JOIN movie AS m ON m.movie_id = p.movie_id
        GROUP BY month, m.name

2. Koliki prihod je ostvaren u svakom bioskopu?

    - SELECT th.location
        SUM(t.price) AS total_revenue
        FROM projection AS p
        JOIN theatre AS th ON th.theatre_id = p.theatre_id
        JOIN ticket AS t ON t.projection_id = p.projection_id
        GROUP BY th.location
    
3. Koji žanr filmova ostvaruje najveći prihod?

    - SELECT m.genre
        SUM(t.price) AS revenue
        FROM projection AS p
        JOIN movie AS m ON m.movie_id = p.movie_id
        JOIN ticket AS t ON t.projection_id = p.projection_id
        GROUP BY m.genre



Napomena: theatre_id predstavlja salu u kojoj se film prikazivao, dok je lokacija ime bioskopa (npr location = Cineplexx Ušće, theatre_id = 7 (sala sedam))