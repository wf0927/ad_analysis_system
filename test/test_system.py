import os
import tempfile
import pandas as pd
from src.reader import DataReader
from src.analyzer import DataAnalyzer

def test_read_normal():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write("date,plan_name,cost,click,conversion,bid\n2026-12-01,test,100,20,5,2.0")
    reader = DataReader(f.name)
    recs, df = reader.read_and_validate()
    assert len(recs) == 1
    os.unlink(f.name)

def test_missing_column():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write("date,plan_name,cost,click,bid\n2026-12-01,test,100,20,2.0")
    reader = DataReader(f.name)
    try:
        reader.read_and_validate()
        assert False
    except ValueError:
        pass
    os.unlink(f.name)

def test_cluster():
    df = pd.DataFrame({
        "cost": [100,200,300],
        "click": [10,20,30],
        "conversion": [2,5,8],
        "bid": [1.2,1.5,2.0]
    })
    ana = DataAnalyzer()
    out = ana.cluster_ad(df)
    assert "level" in out.columns