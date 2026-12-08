"""เทสต์ส่วนที่ไม่ต้องต่อ BigQuery ของ run_query.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from run_query import SQL_DIR, to_markdown  # noqa: E402


def test_to_markdown_table():
    rows = [{"n": 20, "scam": 20}, {"n": 100, "scam": 100}]
    assert to_markdown(rows) == "| n | scam |\n|---|---|\n| 20 | 20 |\n| 100 | 100 |"


def test_to_markdown_empty():
    assert to_markdown([]) == "(no rows)"


def test_five_query_files_exist():
    assert len(sorted(SQL_DIR.glob("q*.sql"))) == 5