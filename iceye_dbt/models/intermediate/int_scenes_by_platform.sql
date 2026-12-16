SELECT platform, COUNT(*) AS total_scenes
FROM {{ ref('stg_iceye_scenes')}}
GROUP BY platform