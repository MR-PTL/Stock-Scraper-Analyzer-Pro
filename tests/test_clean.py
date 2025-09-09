from src.utils.clean import to_int_or_none, to_float_or_none
assert to_int_or_none('1,234')==1234
assert to_float_or_none('1,234.5')==1234.5
