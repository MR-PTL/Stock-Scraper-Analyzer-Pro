from __future__ import annotations
from typing import List
import os, requests
from bs4 import BeautifulSoup
CNN_URL = os.getenv('CNN_MARKETS', 'https://www.cnn.com/markets')
def fetch_most_actives() -> List[str]:
    """Return a list of ticker symbols from CNN Markets 'Most Active' section."""
    resp = requests.get(CNN_URL, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'lxml')
    tickers = set()
    for a in soup.find_all('a'):
        text = (a.get_text() or '').strip()
        if text.isupper() and 1 <= len(text) <= 5 and text.isalpha():
            tickers.add(text)
    return list(sorted(tickers))[:30]
