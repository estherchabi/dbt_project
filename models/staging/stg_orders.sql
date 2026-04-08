-- Modèle de staging des commandes
-- TODO : ce modèle est incomplet, plusieurs colonnes nécessitent un traitement

with source as (

    select * from {{ source('raw', 'orders') }}

),

renamed as (

    select
        -- identifiants
        id            as order_id,
        customer_id,

        -- statut (non nettoyé intentionnellement)
        status,

        -- montant (non casté intentionnellement)
        amount,

        -- date (non convertie intentionnellement)
        created_at    as ordered_at

        -- TODO : ajouter updated_at
        -- TODO : caster amount en DECIMAL(10,2)
        -- TODO : lower(trim(status)) pour normaliser le statut
        -- TODO : cast(created_at as timestamp) pour ordered_at

    from source

)

select * from renamed
