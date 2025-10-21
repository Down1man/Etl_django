"""Prefect flow for a simple ETL:
- load CSV metadata from data/input/metadata.csv
- clean/normalize fields
- write metadata.parquet to data/output/
- copy/resize images referenced by file_name from data/input/images -> data/output/images
"""
from pathlib import Path
import pandas as pd
from prefect import flow, task
from PIL import Image
import shutil

BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / 'data' / 'input'
OUTPUT = BASE / 'data' / 'output'

@task
def load_metadata(path: Path):
    csv = path / 'metadata.csv'
    if not csv.exists():
        raise FileNotFoundError(f"Missing metadata file: {csv}")
    df = pd.read_csv(csv)
    return df

@task
def clean_metadata(df: pd.DataFrame):
    df = df.rename(columns=lambda c: c.strip().lower())
    if 'study_date' in df.columns:
        df['study_date'] = pd.to_datetime(df['study_date'], errors='coerce')
    return df

@task
def write_metadata_parquet(df: pd.DataFrame, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    path = out / 'metadata.parquet'
    df.to_parquet(path, index=False)
    return path

@task
def process_images(df: pd.DataFrame, in_images: Path, out_images: Path, size=(512,512)):
    out_images.mkdir(parents=True, exist_ok=True)
    copied = 0
    for fn in df.get('file_name', []):
        src = in_images / fn
        dst = out_images / fn
        if not src.exists():
            continue
        try:
            with Image.open(src) as im:
                im = im.convert('RGB')
                im.thumbnail(size)
                dst.parent.mkdir(parents=True, exist_ok=True)
                im.save(dst, format='JPEG', quality=85)
                copied += 1
        except Exception:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied += 1
    return copied

@flow
def etl_flow():
    input_dir = INPUT
    output_dir = OUTPUT
    df = load_metadata(input_dir).result()
    df = clean_metadata(df).result()
    parquet = write_metadata_parquet(df, output_dir).result()
    images_copied = process_images(df, input_dir / 'images', output_dir / 'images').result()
    return {'parquet': str(parquet), 'images_copied': images_copied}

def run_etl_flow():
    return etl_flow()
