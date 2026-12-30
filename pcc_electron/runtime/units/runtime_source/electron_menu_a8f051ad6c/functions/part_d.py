# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, local_t2p_l24065_02f7baff89_0) -> str:
    "Generated function: fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975"
    with state._heap.frame(state, (local_t2p_l24065_02f7baff89_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24065_02f7baff89_0.get()
                value_3 = value_2 == "about"
                if value_3:
                    try:
                        return "get label(){return i?\"About\":`About ${o.app.name}`}"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_4 = local_t2p_l24065_02f7baff89_0.get()
                value_5 = value_4 == "hide"
                if value_5:
                    try:
                        return "get label(){return`Hide ${o.app.name}`}"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_6 = local_t2p_l24065_02f7baff89_0.get()
                value_7 = value_6 == "quit"
                if value_7:
                    try:
                        return "get label(){switch(process.platform){case\"darwin\":return`Quit ${o.app.name}`;case\"win32\":return\"Exit\";default:return\"Quit\"}}"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
            try:
                return "get label(){return o.app.name}"
            finally:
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

_linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = False
def fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, local_t2p_l24188_1dd8aca7e2_0, local_t2p_l24189_9e2ee49270_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a"
    global _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = True
    with state._heap.frame(state, (local_t2p_l24188_1dd8aca7e2_0, local_t2p_l24189_9e2ee49270_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24188_1dd8aca7e2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: menu metadata owner is not an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
                        _stmt_stack[-1].append(value_7)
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
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l24190_31fdc0211d_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l24190_31fdc0211d_8)
                    value_11 = value_10
                local_t2p_l24191_f47300832d_11 = _roots.bind(_Cell(value_11))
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l24192_910bbba26a_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l24192_910bbba26a_12
                            value_15 = local_t2p_l24189_9e2ee49270_1.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l24193_aa93180f87_21 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l24193_aa93180f87_21
                                            value_24 = local_t2p_l24188_1dd8aca7e2_0.get()
                                            if value_24.tag != 7:
                                                raise PortableFault(1, None)
                                            value_25 = value_24._read(0)
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            value_29 = len(value_28.cells)
                                            value_30 = int(value_29) & ((1 << 64) - 1)
                                            value_31 = float(value_30)
                                            value_32 = value_23 < value_31
                                            value_33 = value_32
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_33:
                                            break
                                        try:
                                            def value_34():
                                                nonlocal local_t2p_l24192_910bbba26a_12, local_t2p_l24193_aa93180f87_21
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_35 = local_t2p_l24188_1dd8aca7e2_0.get()
                                                        if value_35.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35._read(0)
                                                        if value_36 is None:
                                                            raise PortableFault(1, None)
                                                        value_37 = value_36.get()
                                                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.get()
                                                        value_40 = local_t2p_l24193_aa93180f87_21
                                                        value_41 = value_40
                                                        if math.isnan(value_41):
                                                            value_41 = 0
                                                        elif math.isinf(value_41):
                                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                                        else:
                                                            value_41 = int(value_41)
                                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                                        if value_42 < 0 or value_42 >= len(value_39.cells):
                                                            raise PortableFault(1, None)
                                                        value_43 = value_39.cells[value_42].get()
                                                        local_t2p_l24194_c0a1fa8cf7_43 = value_43
                                                        _roots.scopes[-1].append(local_t2p_l24194_c0a1fa8cf7_43)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_45 = local_t2p_l24194_c0a1fa8cf7_43
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                                                        value_49 = value_48 == 4
                                                        value_50 = value_49
                                                        if value_49:
                                                            value_51 = local_t2p_l24194_c0a1fa8cf7_43
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                                            _stmt_stack[-1].append(value_53)
                                                            if value_53.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53._read(0)
                                                            value_55 = local_t2p_l24189_9e2ee49270_1.get()
                                                            _stmt_stack[-1].append(value_55)
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = local_t2p_l24192_910bbba26a_12
                                                            value_58 = value_57
                                                            if math.isnan(value_58):
                                                                value_58 = 0
                                                            elif math.isinf(value_58):
                                                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                                            else:
                                                                value_58 = int(value_58)
                                                            value_59 = int(value_58) & ((1 << 64) - 1)
                                                            if value_59 < 0 or value_59 >= len(value_56.cells):
                                                                raise PortableFault(1, None)
                                                            value_60 = value_56.cells[value_59].get()
                                                            value_61 = value_54 == value_60
                                                            value_50 = value_61
                                                        if value_50:
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l24191_f47300832d_11.get()
                                                                _stmt_stack[-1].append(value_62)
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = local_t2p_l24194_c0a1fa8cf7_43
                                                                value_65 = value_63.capacity
                                                                try:
                                                                    value_63.cells.append(_Cell(value_64))
                                                                    value_66 = len(value_63.cells)
                                                                    value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                                                    if value_63.capacity != value_65:
                                                                        value_63.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                            value_34()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l24192_910bbba26a_12, local_t2p_l24193_aa93180f87_21
                                                try:
                                                    value_68 = local_t2p_l24193_aa93180f87_21
                                                    value_69 = value_68 + 1.0
                                                    local_t2p_l24193_aa93180f87_21 = value_69
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_67()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_70 = local_t2p_l24192_910bbba26a_12
                                value_71 = value_70 + 1.0
                                local_t2p_l24192_910bbba26a_12 = value_71
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l24191_f47300832d_11.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = local_t2p_l24188_1dd8aca7e2_0.get()
                _stmt_stack[-1].append(value_77)
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = value_77._read(0)
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = len(value_81.cells)
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_76 != value_84
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_86 = _Cell("t2p: menu metadata inventory differs")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_86)
                        _stmt_stack[-1].append(value_87)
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
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_88 = local_t2p_l24188_1dd8aca7e2_0.get()
                _stmt_stack[-1].append(value_88)
                if value_88.tag != 7:
                    raise PortableFault(1, None)
                value_89 = value_88._read(0)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l24191_f47300832d_11.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_90, value_92)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, local_t2p_l24221_e9115dd1b2_0, local_t2p_l24222_03cec1c9a2_1, local_t2p_l24223_581885cf68_2, local_t2p_l24224_f6c110889c_3, local_t2p_l24225_86e63bc659_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504"
    with state._heap.frame(state, (local_t2p_l24221_e9115dd1b2_0, local_t2p_l24222_03cec1c9a2_1, local_t2p_l24223_581885cf68_2, local_t2p_l24224_f6c110889c_3, local_t2p_l24225_86e63bc659_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24221_e9115dd1b2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24224_f6c110889c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24225_86e63bc659_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, local_t2p_l24278_2346e44e77_0, local_t2p_l24279_7899abb354_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = True
    with state._heap.frame(state, (local_t2p_l24278_2346e44e77_0, local_t2p_l24279_7899abb354_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("registerAccelerator")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24278_2346e44e77_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24279_7899abb354_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("role")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, value_7, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_5, value_15], 2))
                        local_t2p_l24280_ad0ca7f38a_16 = _roots.bind(_Cell(value_16))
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
                    value_18 = _roots.keep(local_t2p_l24280_ad0ca7f38a_16)
                    value_19 = value_18
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, local_t2p_l24368_86a78a4b39_0, local_t2p_l24369_e1681cb502_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = True
    with state._heap.frame(state, (local_t2p_l24368_86a78a4b39_0, local_t2p_l24369_e1681cb502_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24368_86a78a4b39_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24369_e1681cb502_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("type")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l24370_0c2aa749aa_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l24370_0c2aa749aa_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, local_t2p_l24371_ce64eec275_0, local_t2p_l24372_c120561a59_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = True
    with state._heap.frame(state, (local_t2p_l24371_ce64eec275_0, local_t2p_l24372_c120561a59_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24371_ce64eec275_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24372_c120561a59_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("badge")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l24373_e827118409_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l24373_e827118409_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, local_t2p_l24434_7c2318a8f3_0, local_t2p_l24435_4c9a51ef9c_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, unit_51fda80c043a, unit_628c875e6a60, unit_63d147cc25ef
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = True
    with state._heap.frame(state, (local_t2p_l24434_7c2318a8f3_0, local_t2p_l24435_4c9a51ef9c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24434_7c2318a8f3_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("getItemCount")
                        _stmt_stack[-1].append(value_6)
                        def value_7():
                            def invoke():
                                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state)
                            def clone():
                                return value_7()
                            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l24435_4c9a51ef9c_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_11, value_16], 2))
                        local_t2p_l24436_ca1cb4d299_17 = _roots.bind(_Cell(value_17))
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
                    value_19 = _roots.keep(local_t2p_l24436_ca1cb4d299_17)
                    value_20 = value_19
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95(state, local_t2p_l24442_2f6616e60e_0, local_t2p_l24443_89a5ae7a5f_1, local_t2p_l24444_aea0c7a0b0_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = True
    with state._heap.frame(state, (local_t2p_l24442_2f6616e60e_0, local_t2p_l24443_89a5ae7a5f_1, local_t2p_l24444_aea0c7a0b0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24444_aea0c7a0b0_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("id")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24442_2f6616e60e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24473_ed683df78e_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24473_ed683df78e_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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
