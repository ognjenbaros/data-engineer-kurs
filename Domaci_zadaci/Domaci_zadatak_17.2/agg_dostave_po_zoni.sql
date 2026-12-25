{%set samo_skupi_paketi = true%}
{%set decimala = 2%}


SELECT  pickup_zona_key AS zona_key,
        COUNT(*) AS broj_dostava,
        ROUND(AVG(order_value), {{decimala}}) AS prosecna_vrednost_dostave,
        ROUND(AVG(trajanje_min), {{decimala}}) AS prosecno_trajanje_min

FROM {{ref('fact_dostave')}}
{%- if samo_skupi_paketi %}
WHERE order_value > 1000
{% endif -%}
GROUP BY zona_key
ORDER BY zona_key;