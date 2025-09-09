from pathlib import Path
DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)
TXT_PATH = DATA_DIR / 'stocks.txt'
def write_stocks_txt(rows):
    with open(TXT_PATH, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(f"{r['Ticker']},{r.get('OpenPrice','')},{r.get('AvgVolume','')},{r.get('PERatio','')}\n")
    return TXT_PATH
