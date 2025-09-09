from pathlib import Path
import sqlite3
DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
DB_PATH = DATA_DIR / 'StocksDatabase.db'
DDL = '''
DROP TABLE IF EXISTS StocksTable;
CREATE TABLE StocksTable (
    Ticker TEXT PRIMARY KEY,
    OpenPrice REAL,
    AvgVolume INTEGER,
    PERatio REAL
);
'''
def write_sqlite(rows):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists(): DB_PATH.unlink()
    conn = sqlite3.connect(str(DB_PATH))
    try:
        cur = conn.cursor()
        for stmt in DDL.strip().split(';'):
            if stmt.strip(): cur.execute(stmt)
        conn.commit()
        cur.executemany("INSERT INTO StocksTable (Ticker, OpenPrice, AvgVolume, PERatio) VALUES (?,?,?,?)",
                        [(r['Ticker'], r.get('OpenPrice'), r.get('AvgVolume'), r.get('PERatio')) for r in rows])
        conn.commit()
    finally:
        conn.close()
    return DB_PATH
