# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_electron import _values as _storage
from pcc_electron.units import electron_clipboard_metadata as unit_f230281fe5e4
def fn_pcc_electron_semantics_clipboard_metadat_5759db68c0(state) -> float:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_5759db68c0"
    value_1 = unit_f230281fe5e4.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
    if value_1 is None:
        raise PortableFault(1, None)
    value_2 = value_1.get()
    value_3 = len(value_2.cells)
    value_4 = int(value_3) & ((1 << 64) - 1)
    value_5 = float(value_4)
    return value_5
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7"
    value_2 = unit_f230281fe5e4.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2.get()
    value_4 = local_t2p_l0_f2d30b3280_0.get()
    value_5 = value_4
    if math.isnan(value_5):
        value_5 = 0
    elif math.isinf(value_5):
        value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
    else:
        value_5 = int(value_5)
    value_6 = int(value_5) & ((1 << 64) - 1)
    if value_6 < 0 or value_6 >= len(value_3.cells):
        raise PortableFault(1, None)
    value_7 = value_3.cells[value_6].get()
    if value_7 is None:
        raise PortableFault(1, None)
    value_8 = value_7.get()
    value_9 = value_8._slot_name_82a3537ff0.get()
    return value_9
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83"
    value_2 = unit_f230281fe5e4.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2.get()
    value_4 = local_t2p_l1_135d58562b_0.get()
    value_5 = value_4
    if math.isnan(value_5):
        value_5 = 0
    elif math.isinf(value_5):
        value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
    else:
        value_5 = int(value_5)
    value_6 = int(value_5) & ((1 << 64) - 1)
    if value_6 < 0 or value_6 >= len(value_3.cells):
        raise PortableFault(1, None)
    value_7 = value_3.cells[value_6].get()
    if value_7 is None:
        raise PortableFault(1, None)
    value_8 = value_7.get()
    value_9 = value_8._slot_length_0f82aca66a.get()
    return value_9
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a(state, local_t2p_l2_2f5406a576_0) -> bool:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a"
    value_2 = unit_f230281fe5e4.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2.get()
    value_4 = local_t2p_l2_2f5406a576_0.get()
    value_5 = value_4
    if math.isnan(value_5):
        value_5 = 0
    elif math.isinf(value_5):
        value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
    else:
        value_5 = int(value_5)
    value_6 = int(value_5) & ((1 << 64) - 1)
    if value_6 < 0 or value_6 >= len(value_3.cells):
        raise PortableFault(1, None)
    value_7 = value_3.cells[value_6].get()
    if value_7 is None:
        raise PortableFault(1, None)
    value_8 = value_7.get()
    value_9 = value_8._slot_async_2d4a6334d2.get()
    return value_9
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4(state, local_t2p_l3_4724bf89c3_0) -> str:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4"
    value_2 = unit_f230281fe5e4.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2.get()
    value_4 = local_t2p_l3_4724bf89c3_0.get()
    value_5 = value_4
    if math.isnan(value_5):
        value_5 = 0
    elif math.isinf(value_5):
        value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
    else:
        value_5 = int(value_5)
    value_6 = int(value_5) & ((1 << 64) - 1)
    if value_6 < 0 or value_6 >= len(value_3.cells):
        raise PortableFault(1, None)
    value_7 = value_3.cells[value_6].get()
    if value_7 is None:
        raise PortableFault(1, None)
    value_8 = value_7.get()
    value_9 = value_8._slot_text_982d9e3eb9.get()
    return value_9
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None
