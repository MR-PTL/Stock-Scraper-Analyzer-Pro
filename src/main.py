from __future__ import annotations
from typing import List, Dict
from .utils.log import get_logger
from .scraper.cnn import fetch_most_actives
from .scraper.yahoo import fetch_quote
from .io.files import write_stocks_txt
from .io.sqldb import write_sqlite
logger = get_logger("runner")
def run_pipeline(tickers: List[str] | None = None) -> Dict[str, str]:
    if not tickers:
        logger.info("Fetching most active tickers from CNN...")
        tickers = fetch_most_actives()
        logger.info(f"Found {len(tickers)} potential tickers")
    rows = []
    for t in tickers:
        try:
            q = fetch_quote(t)
            rows.append({'Ticker': t, **q})
            logger.info(f"{t} -> {q}")
        except Exception as e:
            logger.warning(f"Failed {t}: {e}")
    txt_path = write_stocks_txt(rows)
    db_path  = write_sqlite(rows)
    logger.info(f"Wrote text file: {txt_path}")
    logger.info(f"Wrote SQLite DB: {db_path}")
    return {'txt': str(txt_path), 'db': str(db_path)}
if __name__ == '__main__':
    run_pipeline()
