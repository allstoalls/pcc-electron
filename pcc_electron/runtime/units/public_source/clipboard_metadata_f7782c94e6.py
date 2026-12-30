# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_pcc_electron_semantics_clipboard_metadat_5759db68c0 = False
def fn_pcc_electron_semantics_clipboard_metadat_5759db68c0(state) -> float:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_5759db68c0"
    global _linked_fn_pcc_electron_semantics_clipboard_metadat_5759db68c0, unit_99df9cb2670c
    if not _linked_fn_pcc_electron_semantics_clipboard_metadat_5759db68c0:
        from pcc_electron.runtime.units.public_source import electron_clipboard_metadata_7562117e4b as unit_99df9cb2670c
        _linked_fn_pcc_electron_semantics_clipboard_metadat_5759db68c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_99df9cb2670c.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
                _stmt_stack[-1].append(value_1)
                if value_1 is None:
                    raise PortableFault(1, None)
                value_2 = value_1.get()
                _stmt_stack[-1].append(value_2)
                value_3 = len(value_2.cells)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7 = False
def fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7"
    global _linked_fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7, unit_99df9cb2670c
    if not _linked_fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7:
        from pcc_electron.runtime.units.public_source import electron_clipboard_metadata_7562117e4b as unit_99df9cb2670c
        _linked_fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_99df9cb2670c.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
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
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83 = False
def fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83"
    global _linked_fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83, unit_99df9cb2670c
    if not _linked_fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83:
        from pcc_electron.runtime.units.public_source import electron_clipboard_metadata_7562117e4b as unit_99df9cb2670c
        _linked_fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_99df9cb2670c.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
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
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a = False
def fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a(state, local_t2p_l2_2f5406a576_0) -> bool:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a"
    global _linked_fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a, unit_99df9cb2670c
    if not _linked_fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a:
        from pcc_electron.runtime.units.public_source import electron_clipboard_metadata_7562117e4b as unit_99df9cb2670c
        _linked_fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_99df9cb2670c.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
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
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4 = False
def fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4(state, local_t2p_l3_4724bf89c3_0) -> str:
    "Generated function: fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4"
    global _linked_fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4, unit_99df9cb2670c
    if not _linked_fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4:
        from pcc_electron.runtime.units.public_source import electron_clipboard_metadata_7562117e4b as unit_99df9cb2670c
        _linked_fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_99df9cb2670c.fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state)
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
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
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
