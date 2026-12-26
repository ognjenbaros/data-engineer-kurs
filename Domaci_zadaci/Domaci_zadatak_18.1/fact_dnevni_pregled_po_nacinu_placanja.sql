{{config(materialized = 'incremental', unique_key = ['datum_key', 'payment_type'], incremental_strategy = 'merge')}}

SELECT  datum_key,
        payment_type,
        COUNT(*) AS broj_dostava,
        SUM(order_value) AS ukupna_vrednost,
        AVG(order_value) AS prosecna_vrednost
FROM {{ref('fact_dostave')}}
{%- if is_incremental() %}
WHERE datum_key >= (SELECT MAX(datum_key) - INTERVAL 2 DAYS FROM {{this}})
{% endif -%}
GROUP BY datum_key, payment_type
ORDER BY datum_key;