import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import tempfile
import pandas as pd
from src.reader import DataReader
from src.analyzer import DataAnalyzer

def test_read_normal():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write("date,plan_name,cost,click,conversion,bid\n")
        f.write("2026-12-01,test_plan,100,20,5,2.0\n")
    reader = DataReader(f.name)
    recs, df = reader.read_and_validate()
    assert len(recs) == 1
    os.unlink(f.name)

def test_missing_column():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write("date,plan_name,cost,click,bid\n")
        f.write("2026-12-01,test_plan,100,20,2.0\n")
    reader = DataReader(f.name)
    try:
        reader.read_and_validate()
        assert False
    except ValueError:
        pass
    os.unlink(f.name)

def test_cluster_flow():
    df = pd.DataFrame({
        "cost": [100, 200, 300],
        "click": [50, 40, 30],
        "conversion": [5, 4, 1],
        "bid": [1.0, 1.0, 1.5]
    })
    ana = DataAnalyzer()
    out = ana.cluster_ad(df)
    for col in ["cvr", "cpa", "cluster", "level"]:
        assert col in out.columns