from __future__ import annotations
from typing import Dict, Optional
import os, re, requests
from bs4 import BeautifulSoup
from ..utils.clean import to_int_or_none, to_float_or_none
YAHOO_BASE = os.getenv('YAHOO_BASE', 'https://finance.yahoo.com/quote')
def fetch_quote(ticker: str) -> Dict[str, Optional[float]]:
    url = f"{YAHOO_BASE}/{ticker}"
    resp = requests.get(url, timeout=15, headers={'User-Agent': 'Mozilla/5.0'})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'lxml')
    def find_value(pattern):
        label = soup.find(text=re.compile(pattern, re.I))
        if not label: return None
        parent = label.parent
        # Look ahead for a sibling cell value
        for _ in range(3):
            if parent and parent.find_next('td'):
                return parent.find_next('td').get_text(strip=True)
            parent = parent.parent
        return None
    open_price = find_value(r'^Open$')
    avg_volume = find_value(r'Avg\. Volume')
    pe_ratio   = find_value(r'PE Ratio')
    return {
        'OpenPrice': to_float_or_none(open_price),
        'AvgVolume': to_int_or_none(avg_volume),
        'PERatio': to_float_or_none(pe_ratio),
    }
