{%set zone = ['10', '15', '17', '22', '30', '34', '41', '49']%}
{%set decimala = 2%}

SELECT  ks.naziv,
        COUNT(*) AS ukupan_broj_dostava,
        ROUND(SUM(order_value), {{decimala}}) AS ukupan_iznos_naplacen_za_dostave
        {%- for zona in zone -%}
        ,SUM(CASE WHEN d.pickup_zona_key = '{{zona}}' THEN 1 ELSE 0 END) AS zona_{{zona}}
        {% endfor -%}


FROM {{ref('fact_dostave')}} AS d
JOIN {{ref('dim_kurirska_sluzba')}} AS ks ON d.sluzba_key = ks.sluzba_key
GROUP BY ks.naziv