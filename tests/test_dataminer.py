import pytest
from dataminer.core import DataMinerEngine
import os

def test_dataminer_engine():
    db_test = "test_miner.db"
    if os.path.exists(db_test):
        os.remove(db_test)
    
    engine = DataMinerEngine(db_path=db_test)
    res = engine.fetch_page_text("http://invalid.url.test.local")
    assert "success" in res
    assert res["success"] is False

    if os.path.exists(db_test):
        os.remove(db_test)
