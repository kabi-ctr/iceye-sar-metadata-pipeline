{{ config(materialized = 'view')}}

SELECT
    id AS scene_id,
    platform,
    acquisition_datetime,
    created_datetime,
    instrument_mode,
    available_products,
    polarization,
    orbit_state,
    latitude,
    longitude
FROM {{ source('iceye', 'scenes') }}