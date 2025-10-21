# ETL Pipeline (Django + Prefect) — Batch Data Pipeline Demo

Lightweight Django project demonstrating a batch ETL pipeline using Prefect.
The project includes:
- a Prefect flow (`pipeline/flows.py`) that loads metadata CSV, normalizes columns, 
  writes a Parquet file and copies/resizes image files to an output folder.
- a Django management command `run_pipeline` to execute the flow.
- a simple web endpoint to show pipeline status (mocked).
- requirements, Dockerfile and tests.

## Quickstart (local)
1. python -m venv .venv
2. source .venv/bin/activate
3. pip install -r requirements.txt
4. python manage.py migrate
5. Place input files under `data/input/`:
   - `metadata.csv` (columns: file_name, patient_id, study_date)
   - images referenced by `file_name` in `data/input/images/`
6. Run pipeline:
   - `python manage.py run_pipeline`
   or
   - `python -m pipeline.flows` (runs flow directly)
7. Outputs will be in `data/output/` (metadata.parquet and images/)

## Notes
- This is a demo skeleton. For production: use Prefect server/Cloud for orchestration,
  use S3/GCS for storage, and add retry policies, monitoring, and secrets management.