from typing import Optional
def to_int_or_none(s: str) -> Optional[int]:
    if s is None: return None
    s = str(s).strip().replace(',', '')
    if s == '' or s.lower() == 'n/a': return None
    try: return int(float(s))
    except ValueError: return None
def to_float_or_none(s: str) -> Optional[float]:
    if s is None: return None
    s = str(s).strip().replace(',', '')
    if s == '' or s.lower() == 'n/a': return None
    try: return float(s)
    except ValueError: return None
