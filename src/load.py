import duckdb
from pathlib import Path
from transform import get_cleaned_data

Path('database').mkdir(parents=True, exist_ok=True)

conn = duckdb.connect('database/iceye.db')

conn.execute('''
CREATE TABLE IF NOT EXISTS scenes (
    id TEXT PRIMARY KEY,
    acquisition_datetime TIMESTAMP,
    created_datetime TIMESTAMP,
    platform TEXT,
    constellation TEXT,
    instrument_mode TEXT,
    frequency_band TEXT,
    available_products TEXT[],
    polarization TEXT[],
    orbit_state TEXT,
    latitude DOUBLE,
    longitude DOUBLE
)
''')

# print(conn.execute("DESCRIBE scenes").fetchdf())

cleaned_data = get_cleaned_data()
for record in cleaned_data:
    conn.execute('''
    INSERT OR REPLACE INTO scenes (
        id, acquisition_datetime, created_datetime, platform, constellation,
        instrument_mode, frequency_band, available_products, polarization,
        orbit_state, latitude, longitude
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        record['id'],
        record['acquisition_datetime'],
        record['created_datetime'],
        record['platform'],
        record['constellation'],
        record['instrument_mode'],
        record['frequency_band'],
        record['available_products'],
        record['polarization'],
        record['orbit_state'],
        record['latitude'],
        record['longitude']
    ))
conn.commit()

result = conn.execute("""
    SELECT id, platform, acquisition_datetime
    FROM scenes
    ORDER BY acquisition_datetime
""").fetchdf()

print(result)
print("Total scenes in database:", 
      conn.execute("SELECT COUNT(*) FROM scenes").fetchone()[0])

conn.execute("SELECT COUNT(*) FROM scenes")
result = conn.fetchall()
print(result)

conn.close()