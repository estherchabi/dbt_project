-- Agrégation journalière des commandes
-- Dépend du modèle staging stg_orders

with orders as (

    select * from {{ ref('stg_orders') }}

),

daily as (

    select
        cast(ordered_at as date)  as order_date,
        status,
        count(*)                  as order_count,
        sum(amount)               as total_amount,
        avg(amount)               as avg_amount

    from orders

    -- TODO : filtrer les statuts invalides
    -- TODO : exclure les commandes avec amount NULL ou négatif

    group by 1, 2

)

select * from daily
