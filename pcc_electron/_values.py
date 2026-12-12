from pcc_electron._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_electron.units import electron_clipboard_metadata as unit_f230281fe5e4

def _zero_25eaeffadb79e2():
    return False

def _copy_25eaeffadb79e2(value, deep=False):
    return value

def _store_25eaeffadb79e2(previous, value):
    return value

def _equal_25eaeffadb79e2(left, right):
    return left == right

def _zero_4c8a208324b4df():
    return _UNINITIALIZED

def _copy_4c8a208324b4df(value, deep=False):
    return value

def _store_4c8a208324b4df(previous, value):
    return value

def _equal_4c8a208324b4df(left, right):
    return left == right

def _zero_c4c6dfa582008f():
    return ''

def _copy_c4c6dfa582008f(value, deep=False):
    return value

def _store_c4c6dfa582008f(previous, value):
    return value

def _equal_c4c6dfa582008f(left, right):
    return left == right

def _zero_062cc0f1afef0c():
    return None

def _copy_062cc0f1afef0c(value, deep=False):
    return value

def _store_062cc0f1afef0c(previous, value):
    return value

def _equal_062cc0f1afef0c(left, right):
    return left == right

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

def _zero_926c9ff0021f80():
    return unit_f230281fe5e4.Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_926c9ff0021f80(value, deep=False):
    return unit_f230281fe5e4.Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(_copy_c4c6dfa582008f(value._slot_name_82a3537ff0.get(), deep), _copy_cf47aa713f0633(value._slot_length_0f82aca66a.get(), deep), _copy_c4c6dfa582008f(value._slot_text_982d9e3eb9.get(), deep), _copy_25eaeffadb79e2(value._slot_async_2d4a6334d2.get(), deep))

def _store_926c9ff0021f80(previous, value):
    if not isinstance(previous, unit_f230281fe5e4.Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b):
        return value
    field0 = value._slot_name_82a3537ff0.get()
    field1 = value._slot_length_0f82aca66a.get()
    field2 = value._slot_text_982d9e3eb9.get()
    field3 = value._slot_async_2d4a6334d2.get()
    previous._slot_name_82a3537ff0.value = _store_c4c6dfa582008f(previous._slot_name_82a3537ff0.value, field0)
    previous._slot_length_0f82aca66a.value = _store_cf47aa713f0633(previous._slot_length_0f82aca66a.value, field1)
    previous._slot_text_982d9e3eb9.value = _store_c4c6dfa582008f(previous._slot_text_982d9e3eb9.value, field2)
    previous._slot_async_2d4a6334d2.value = _store_25eaeffadb79e2(previous._slot_async_2d4a6334d2.value, field3)
    return previous

def _equal_926c9ff0021f80(left, right):
    return _equal_c4c6dfa582008f(left._slot_name_82a3537ff0.get(), right._slot_name_82a3537ff0.get()) and _equal_cf47aa713f0633(left._slot_length_0f82aca66a.get(), right._slot_length_0f82aca66a.get()) and _equal_c4c6dfa582008f(left._slot_text_982d9e3eb9.get(), right._slot_text_982d9e3eb9.get()) and _equal_25eaeffadb79e2(left._slot_async_2d4a6334d2.get(), right._slot_async_2d4a6334d2.get())

def _zero_a36ca49f10d7cf():
    return None

def _copy_a36ca49f10d7cf(value, deep=False):
    return value

def _store_a36ca49f10d7cf(previous, value):
    return value

def _equal_a36ca49f10d7cf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9e5b249a9a187f():
    return None

def _copy_9e5b249a9a187f(value, deep=False):
    return value

def _store_9e5b249a9a187f(previous, value):
    return value

def _equal_9e5b249a9a187f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_37c56967233290():
    return _Vector([], 0)

def _copy_37c56967233290(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a36ca49f10d7cf(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_37c56967233290(previous, value):
    return value

def _equal_37c56967233290(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a36ca49f10d7cf(a.get(), b.get()) for a, b in zip(left.cells, right.cells))
