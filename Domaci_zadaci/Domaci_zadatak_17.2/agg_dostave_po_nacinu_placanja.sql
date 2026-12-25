{{config(materialized = 'view')}}
{%set decimala = 2%}


SELECT  payment_type,
        COUNT(*) AS broj_dostava,
        ROUND(SUM(order_value), {{decimala}}) AS ukupna_vrednost,
        ROUND(AVG(order_value), {{decimala}}) AS prosecna_vrednost_dostave,
        ROUND( 100 * broj_dostava / (SELECT COUNT(*) FROM {{ref('fact_dostave')}}), {{decimala}}) AS procenat_u_ukupnom_broju
FROM {{ref('fact_dostave')}}
GROUP BY payment_type;