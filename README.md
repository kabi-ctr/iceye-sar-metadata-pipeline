# ICEYE SAR Metadata Pipeline

An automated data engineering pipeline for extracting, transforming,
storing, and analysing Synthetic Aperture Radar (SAR) scene metadata
from the ICEYE Open Data Catalog.

The project uses Python, HTTPX, DuckDB, dbt, and GitHub Actions to
demonstrate an end-to-end data engineering workflow.

## 1. Project Overview

ICEYE provides access to SAR satellite data through a public STAC
(SpatioTemporal Asset Catalog). Each STAC item contains metadata
describing a satellite observation, including its acquisition time,
satellite platform, instrument mode, geographic location, and available
data products.

This project retrieves scene metadata from the public ICEYE catalog,
stores the original JSON responses, transforms selected metadata fields,
and loads the cleaned records into DuckDB.

dbt is then used to organise the data into analytical models and perform
data quality checks. GitHub Actions automates pipeline execution.

**Main objectives:** - Retrieve SAR scene metadata from a public STAC
catalog. - Store original JSON responses for traceability. - Transform
and load structured metadata into DuckDB. - Build analytical models
using dbt. - Apply data quality tests. - Automate pipeline execution
using GitHub Actions.

## 2. Architecture

``` text
ICEYE Open Data Catalog
          |
          v
Python Extraction (HTTPX)
          |
          v
Raw JSON Storage (date-partitioned)
          |
          v
Data Transformation (Python)
          |
          v
DuckDB
          |
          v
dbt Models
   |       |       |
Staging Intermediate Mart
          |
          v
dbt Data Tests
          |
          v
GitHub Actions
```

## 3. Technologies Used

  | Technology | Purpose |
|---|---|
| Python | Data extraction and transformation |
| HTTPX | Retrieving data from the ICEYE catalog |
| JSON | Raw metadata storage |
| DuckDB | Analytical database |
| SQL | Data querying and transformation |
| dbt-duckdb | Data modelling and testing |
| Git | Version control |
| GitHub Actions | Workflow automation |

## 4. Project Structure

``` text
iceye-sar-metadata-pipeline/
├── .github/
│   └── workflows/
│       └── daily_pipeline.yml
├── data/
│   └── raw/
├── database/
│   └── iceye.db
├── iceye_dbt/
│   ├── models/
│   │   ├── staging/
│   │   ├── intermediate/
│   │   └── marts/
│   └── dbt_project.yml
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```


## 5. Pipeline Workflow

### Step 1: Data Extraction

The extraction script connects to the ICEYE public STAC collection using
HTTPX. It retrieves scene item links and downloads the corresponding
JSON metadata.

The initial implementation excludes the collection summary footprint
item and retrieves up to five scene records per execution.

### Step 2: Raw Data Storage

The original JSON responses are stored without modifying the source
data. Files are organised by ingestion date:

``` text
data/
└── raw/
    └── YYYY-MM-DD/
        ├── scene_1.json
        ├── scene_2.json
        └── scene_3.json
```

This provides a record of the source data used during processing and
allows metadata to be reprocessed later.

### Step 3: Data Transformation

Python processes the downloaded JSON files and extracts relevant
metadata fields:

-   Scene ID
-   Acquisition datetime
-   Creation datetime
-   Satellite platform
-   Constellation
-   Instrument mode
-   Frequency band
-   Available products
-   Polarization
-   Orbit state
-   Geographic latitude and longitude

The transformation process handles missing nested metadata fields and
skips records without a scene identifier.

### Step 4: Data Loading

The cleaned records are loaded into DuckDB. A primary key is defined on
the scene ID, and `INSERT OR REPLACE` is used to prevent duplicate scene
records during repeated ingestion.

### Step 5: Data Modelling with dbt

dbt organises the data into three modelling layers:

-   **Staging:** prepares source metadata and gives columns consistent
    names.
-   **Intermediate:** aggregates scene records by satellite platform.
-   **Marts:** creates a summary containing total scenes, distinct
    satellite platforms, and distinct instrument modes.

### Step 6: Data Quality Testing

dbt tests check that: - Scene IDs are not null. - Scene IDs are
unique. - Satellite platform values are not null.

### Step 7: Automation

GitHub Actions automates pipeline execution. The workflow supports: -
Manual execution through GitHub Actions. - Scheduled execution using a
daily cron schedule. - Dependency installation. - Pipeline execution. -
dbt model execution and testing. - Uploading pipeline output as a GitHub
Actions artifact.

## 6. Installation and Setup

### Prerequisites

-   Python 3.11 or later
-   Git

### Clone the repository

``` bash
git clone https://github.com/kabi-ctr/iceye-sar-metadata-pipeline.git
cd iceye-sar-metadata-pipeline
```

### Create a virtual environment

``` bash
python -m venv .venv
```

Activate it on Windows:

``` powershell
.venv\Scripts\activate
```

Or on Linux/macOS:

``` bash
source .venv/bin/activate
```

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Configure dbt

Create a dbt profile at `~/.dbt/profiles.yml`:

``` yaml
iceye_dbt:
  outputs:
    dev:
      type: duckdb
      path: "database/iceye.db"
      schema: main
      threads: 1
  target: dev
```

The profile name must match the profile configured in `dbt_project.yml`.

### Run the pipeline

From the repository root:

``` bash
python src/pipeline.py
```

The pipeline performs extraction, transformation, loading, dbt
modelling, and testing.

## 7. Example Output

The initial local test successfully processed five unique scene records.

| Metric | Result |
|---|---:|
| Total scenes | 5 |
| Distinct platforms | 4 |
| Distinct instrument modes | 1 |

The following dbt data quality tests passed:

- `unique_stg_iceye_scenes_scene_id`
- `not_null_stg_iceye_scenes_scene_id`
- `not_null_stg_iceye_scenes_platform`

## 8. Future Improvements

-   Implement incremental ingestion to avoid repeatedly downloading
    previously processed scenes.
-   Introduce persistent storage for data across GitHub Actions
    executions.
-   Expand data quality checks for missing timestamps, geographic
    coordinates, and invalid metadata.
-   Add structured logging and failure notifications.
-   Expand analytical models to support more detailed scene analysis.

## 9. Limitations

-   The current extraction implementation is limited to five scenes per
    execution.
-   The DuckDB database is generated locally or during a GitHub Actions
    run.
-   GitHub Actions artifacts are retained for a limited period and do
    not automatically provide persistent database storage between
    executions.
-   The current pipeline focuses on scene metadata rather than
    downloading SAR imagery.

## 10. Data Source

[ICEYE Open Data
Catalog](https://iceye-open-data-catalog.s3.amazonaws.com/collections/iceye-sar.json)

The project uses publicly accessible STAC metadata and does not download
the large SAR imagery files.

------------------------------------------------------------------------

**Author:** Kabir Poudel

**GitHub Repository:**
https://github.com/kabi-ctr/iceye-sar-metadata-pipeline

