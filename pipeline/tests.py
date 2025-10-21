import os
import pandas as pd
import pytest
from pathlib import Path
from pipeline.flows import load_metadata, clean_metadata, write_metadata_parquet

def make_test_csv(tmp_path):
    inp = tmp_path / 'input'
    inp.mkdir()
    df = pd.DataFrame({
        'file_name': ['a.jpg', 'b.jpg'],
        'patient_id': ['p1','p2'],
        'study_date': ['2025-01-01', '2025-02-02']
    })
    csv = inp / 'metadata.csv'
    df.to_csv(csv, index=False)
    return inp

def test_load_and_clean(tmp_path):
    inp = make_test_csv(tmp_path)
    df = load_metadata(inp).result()
    assert 'file_name' in df.columns
    df2 = clean_metadata(df).result()
    assert 'study_date' in df2.columns
    assert df2['study_date'].dtype.name.startswith('datetime')

def test_write_parquet(tmp_path):
    inp = make_test_csv(tmp_path)
    df = load_metadata(inp).result()
    out = tmp_path / 'out'
    path = write_metadata_parquet(df, out).result()
    assert Path(path).exists()
