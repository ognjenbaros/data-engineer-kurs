
{%- macro kategorija_trajanja(trajanje_min) -%}

CASE WHEN {{trajanje_min}} > 60 THEN 'Duga'
     WHEN {{trajanje_min}} > 30 THEN 'Srednja'
     ELSE 'Kratka' END

{%- endmacro -%}