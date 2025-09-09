# Real-Time Stock Scraper & Analyzer

![status](https://img.shields.io/badge/status-active-success)
![license](https://img.shields.io/badge/license-MIT-informational)
![last-update](https://img.shields.io/badge/updated-2025-blue)

Python project that scrapes **Most Active** tickers from CNN Markets and collects **Open**, **Avg. Volume**, and **PE Ratio (TTM)** from Yahoo Finance. Results are exported to **stocks.txt** and an **SQLite database** (`StocksDatabase.db` → `StocksTable`).

## Features
- Parse most-active tickers from CNN Markets
- Scrape Open / Avg. Volume (INTEGER, commas removed) / PE Ratio
- Save to `data/stocks.txt` and `data/StocksDatabase.db`
- Modular source, simple CLI runner, notebook included

## Schema (SQLite)
- Ticker TEXT
- OpenPrice REAL
- AvgVolume INTEGER
- PERatio REAL

## Run
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

## Layout
See in-tree folders; outputs appear in `data/`.
