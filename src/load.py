import duckdb
from pathlib import Path


def load_to_database(cleaned_data):
    Path("database").mkdir(parents=True, exist_ok=True)

    conn = duckdb.connect("database/iceye.db")

    try:
        conn.execute("""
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
        """)

        for record in cleaned_data:
            conn.execute("""
            INSERT OR REPLACE INTO scenes (
                id, acquisition_datetime, created_datetime,
                platform, constellation, instrument_mode,
                frequency_band, available_products, polarization,
                orbit_state, latitude, longitude
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                record["id"],
                record["acquisition_datetime"],
                record["created_datetime"],
                record["platform"],
                record["constellation"],
                record["instrument_mode"],
                record["frequency_band"],
                record["available_products"],
                record["polarization"],
                record["orbit_state"],
                record["latitude"],
                record["longitude"]
            ))

        conn.commit()

        total = conn.execute(
            "SELECT COUNT(*) FROM scenes"
        ).fetchone()[0]

        print(f"Total scenes in database: {total}")

    finally:
        conn.close()


if __name__ == "__main__":
    from transform import get_cleaned_data

    cleaned_data = get_cleaned_data()
    load_to_database(cleaned_data)
