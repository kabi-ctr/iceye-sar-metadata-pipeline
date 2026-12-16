SELECT 
COUNT(DISTINCT platform) AS distinct_platforms, 
COUNT(DISTINCT instrument_mode) AS distinct_mode,COUNT(*) AS total_scenes
FROM {{ ref('stg_iceye_scenes')}}