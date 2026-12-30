# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_paths_ts_JsMainPath_772ffcc551(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f70617468735f7473_s4a734d61696e50617468735f363332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_URL_e7a241deba(self):
        return self._cell(0)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(1)

    @property
    def _slot_extname_2427603ace(self):
        return self._cell(2)

    @property
    def _slot_sep_c19588ee9c(self):
        return self._cell(3)

    @property
    def _slot_fileURLToPath_4e38778ed4(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8 = False
def fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8"
    global _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8, unit_51fda80c043a, unit_7826a0d3be84, unit_ac73ed8aef22, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1_135d58562b_1 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2_2f5406a576_2 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l0_f2d30b3280_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_6 = len(value_5.cells)
                    value_7 = int(value_6) & ((1 << 64) - 1)
                    value_8 = float(value_7)
                    value_9 = value_8 - 1.0
                    local_t2p_l3_4724bf89c3_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l3_4724bf89c3_9
                            value_12 = value_11 >= 0.0
                            value_13 = value_12
                            if value_12:
                                value_14 = local_t2p_l2_2f5406a576_2
                                value_15 = not (value_14)
                                value_13 = value_15
                            value_16 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l0_f2d30b3280_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l3_4724bf89c3_9
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l4_683efe3e44_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l4_683efe3e44_22.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = value_24.tag
                                    value_26 = value_25 != 4
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_9
                                            with _roots.heap.statement_context:
                                                value_28 = _Cell("t2p: path.resolve needs its non-string argument diagnostic")
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_28)
                                                _stmt_stack[-1].append(value_29)
                                                _roots.operands[0].append(value_29)
                                                return (value_29,)
                                        _forwarded = value_27()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                            value_30 = local_t2p_l4_683efe3e44_22.get()
                                            if value_30.tag != 4:
                                                raise PortableFault(1, None)
                                            value_31 = value_30._read(0)
                                            value_32 = value_31.encode('utf-16-le')
                                            def value_33(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_34 = value_33(value_32)
                                            local_t2p_l5_b0cb50bf84_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l5_b0cb50bf84_34)
                                        value_37 = value_36
                                    local_t2p_l6_67104717c4_37 = _roots.bind(_Cell(value_37))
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
                                    value_39 = local_t2p_l6_67104717c4_37.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = len(value_40.cells)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    value_43 = float(value_42)
                                    value_44 = value_43 > 0.0
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_9
                                            try:
                                                value_46 = local_t2p_l4_683efe3e44_22.get()
                                                if value_46.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46._read(0)
                                                value_48 = value_47 + "/"
                                                value_49 = local_t2p_l1_135d58562b_1
                                                value_50 = value_48 + value_49
                                                local_t2p_l1_135d58562b_1 = value_50
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_51 = local_t2p_l6_67104717c4_37.get()
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                value_53 = 0.0
                                                if math.isnan(value_53):
                                                    value_53 = 0
                                                elif math.isinf(value_53):
                                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                else:
                                                    value_53 = int(value_53)
                                                value_54 = int(value_53) & ((1 << 64) - 1)
                                                if value_54 < 0 or value_54 >= len(value_52.cells):
                                                    raise PortableFault(1, None)
                                                value_55 = value_52.cells[value_54].get()
                                                value_56 = value_55 == 47.0
                                                local_t2p_l2_2f5406a576_2 = value_56
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_45()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_57 = local_t2p_l3_4724bf89c3_9
                                value_58 = value_57 - 1.0
                                local_t2p_l3_4724bf89c3_9 = value_58
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_59 = local_t2p_l2_2f5406a576_2
                value_60 = not (value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311(state)
                        value_62 = value_61 + "/"
                        value_63 = local_t2p_l1_135d58562b_1
                        value_64 = value_62 + value_63
                        local_t2p_l1_135d58562b_1 = value_64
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
                value_65 = local_t2p_l1_135d58562b_1
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, value_66)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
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

_linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36 = False
def fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36(state, local_t2p_l7_cf2c831fd4_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36"
    global _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36, unit_51fda80c043a, unit_7826a0d3be84, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l7_cf2c831fd4_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = 0.0
                    if math.isnan(value_11):
                        value_11 = 0
                    elif math.isinf(value_11):
                        value_11 = ((1 << 64) - 1) if value_11 > 0 else 0
                    else:
                        value_11 = int(value_11)
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    if value_12 < 0 or value_12 >= len(value_10.cells):
                        raise PortableFault(1, None)
                    value_13 = value_10.cells[value_12].get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13.tag
                    value_15 = value_14 != 4
                    value_8 = value_15
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: path.extname needs its non-string argument diagnostic")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_16)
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
                value_18 = local_t2p_l7_cf2c831fd4_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = 0.0
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_22 = value_19.cells[value_21].get()
                local_t2p_l8_73d7c64049_22 = value_22
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l8_73d7c64049_22
                value_25 = value_24.tag
                value_26 = value_25 != 4
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("t2p: path.extname requires string input")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l8_73d7c64049_22
                if value_29.tag != 4:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a = False
def fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a(state):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a"
    global _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a, unit_14928ca5c28c, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f352d4d30781, unit_fbb541fdc8bd
    if not _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        from pcc_node_runtime.runtime.units.runtime_source import node_file_url_f0a24508f8 as unit_fbb541fdc8bd
        _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_fbb541fdc8bd.fn_t2p_rt_node_file_url_ts_jsNodeURLCreate__680f00d624(state)
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("/")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("fileURLToPath")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_fbb541fdc8bd.fn_t2p_rt_node_file_url_ts_jsNodeFileURLToP_af35b94628(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(Type_t2p_rt_electron_main_paths_ts_JsMainPath_772ffcc551(value_1, value_2, value_3, value_5, value_11))
                        local_t2p_l9_48b1474cb7_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l9_48b1474cb7_12)
                    value_15 = value_14
                local_t2p_l10_bfb1783f2d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_15)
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
                value_17 = None
                try:
                    value_19 = local_t2p_l10_bfb1783f2d_15
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = _Cell("Path.posix.resolve")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                if value_17 is not None:
                    raise value_17
                value_18._cell(1).value = value_26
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
                value_27 = None
                try:
                    value_29 = local_t2p_l10_bfb1783f2d_15
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = _Cell("Path.posix.extname")
                _stmt_stack[-1].append(value_32)
                def value_33():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_33()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421), (state, ))
                value_34 = _roots.keep(value_33())
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                if value_27 is not None:
                    raise value_27
                value_28._cell(2).value = value_36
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
                value_37 = local_t2p_l10_bfb1783f2d_15
                _roots.operands[0].append(value_37)
                return value_37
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

def fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e"
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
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

def fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421"
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l18_8601e4b9fd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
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
