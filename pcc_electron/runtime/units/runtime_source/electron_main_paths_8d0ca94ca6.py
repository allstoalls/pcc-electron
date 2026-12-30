# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_paths_ts_JsMainPath_772ffcc551(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373036313734363837333566373437335f73346137333464363136393665353036313734363837333566333633333332"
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
def fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8(state, local_t2p_l22296_e0cbfa13f7_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8"
    global _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8, unit_7826a0d3be84, unit_978244ecfe9e, unit_afafec92a2a5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8 = True
    with state._heap.frame(state, (local_t2p_l22296_e0cbfa13f7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l22297_578ea05d52_1 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l22298_b72b199565_2 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l22296_e0cbfa13f7_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_6 = len(value_5.cells)
                    value_7 = int(value_6) & ((1 << 64) - 1)
                    value_8 = float(value_7)
                    value_9 = value_8 - 1.0
                    local_t2p_l22299_f8101a8f97_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l22299_f8101a8f97_9
                            value_12 = value_11 >= 0.0
                            value_13 = value_12
                            if value_12:
                                value_14 = local_t2p_l22298_b72b199565_2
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
                                    value_17 = local_t2p_l22296_e0cbfa13f7_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l22299_f8101a8f97_9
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
                                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                                    local_t2p_l22300_826981ca8b_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l22300_826981ca8b_23.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                                    value_27 = value_26 != 4
                                    if value_27:
                                        def value_28():
                                            nonlocal local_t2p_l22297_578ea05d52_1, local_t2p_l22298_b72b199565_2, local_t2p_l22299_f8101a8f97_9
                                            with _roots.heap.statement_context:
                                                value_29 = _Cell("t2p: path.resolve needs its non-string argument diagnostic")
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                                                _stmt_stack[-1].append(value_30)
                                                _roots.operands[0].append(value_30)
                                                return (value_30,)
                                        _forwarded = value_28()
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
                                            value_31 = local_t2p_l22300_826981ca8b_23.get()
                                            if value_31.tag != 4:
                                                raise PortableFault(1, None)
                                            value_32 = value_31._read(0)
                                            value_33 = value_32.encode('utf-16-le')
                                            def value_34(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_35 = value_34(value_33)
                                            local_t2p_l22301_f22e430325_35 = _roots.bind(_Cell(value_35))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_37 = _roots.keep(local_t2p_l22301_f22e430325_35)
                                        value_38 = value_37
                                    local_t2p_l22302_1cd4063db3_38 = _roots.bind(_Cell(value_38))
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
                                    value_40 = local_t2p_l22302_1cd4063db3_38.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = len(value_41.cells)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    value_44 = float(value_43)
                                    value_45 = value_44 > 0.0
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l22297_578ea05d52_1, local_t2p_l22298_b72b199565_2, local_t2p_l22299_f8101a8f97_9
                                            try:
                                                value_47 = local_t2p_l22300_826981ca8b_23.get()
                                                if value_47.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47._read(0)
                                                value_49 = value_48 + "/"
                                                value_50 = local_t2p_l22297_578ea05d52_1
                                                value_51 = value_49 + value_50
                                                local_t2p_l22297_578ea05d52_1 = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_52 = local_t2p_l22302_1cd4063db3_38.get()
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                value_54 = 0.0
                                                if math.isnan(value_54):
                                                    value_54 = 0
                                                elif math.isinf(value_54):
                                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                else:
                                                    value_54 = int(value_54)
                                                value_55 = int(value_54) & ((1 << 64) - 1)
                                                if value_55 < 0 or value_55 >= len(value_53.cells):
                                                    raise PortableFault(1, None)
                                                value_56 = value_53.cells[value_55].get()
                                                value_57 = value_56 == 47.0
                                                local_t2p_l22298_b72b199565_2 = value_57
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_46()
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
                                value_58 = local_t2p_l22299_f8101a8f97_9
                                value_59 = value_58 - 1.0
                                local_t2p_l22299_f8101a8f97_9 = value_59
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
                value_60 = local_t2p_l22298_b72b199565_2
                value_61 = not (value_60)
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311(state)
                        value_63 = value_62 + "/"
                        value_64 = local_t2p_l22297_578ea05d52_1
                        value_65 = value_63 + value_64
                        local_t2p_l22297_578ea05d52_1 = value_65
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
                value_66 = local_t2p_l22297_578ea05d52_1
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, value_67)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_69)
                _stmt_stack[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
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
def fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36(state, local_t2p_l22303_895b890707_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36"
    global _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36, unit_7826a0d3be84, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36 = True
    with state._heap.frame(state, (local_t2p_l22303_895b890707_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22303_895b890707_0.get()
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
                    value_9 = local_t2p_l22303_895b890707_0.get()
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
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 != 4
                    value_8 = value_15
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: path.extname needs its non-string argument diagnostic")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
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
                value_18 = local_t2p_l22303_895b890707_0.get()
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
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                local_t2p_l22304_d2c77f4113_23 = value_23
                _roots.scopes[-1].append(local_t2p_l22304_d2c77f4113_23)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l22304_d2c77f4113_23
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 != 4
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("t2p: path.extname requires string input")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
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
                value_30 = local_t2p_l22304_d2c77f4113_23
                if value_30.tag != 4:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, value_32)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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
    global _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a, unit_14928ca5c28c, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f352d4d30781, unit_fbb541fdc8bd
    if not _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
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
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_4)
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
                        local_t2p_l22305_36f730bb00_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l22305_36f730bb00_12)
                    value_15 = value_14
                local_t2p_l22306_2fc69e1808_15 = value_15
                _roots.scopes[-1].append(local_t2p_l22306_2fc69e1808_15)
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
                    value_19 = local_t2p_l22306_2fc69e1808_15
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
                value_18._cell(1).value = _storage._store_722c8d56560652(value_18._cell(1).value, value_26)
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
                    value_29 = local_t2p_l22306_2fc69e1808_15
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
                value_28._cell(2).value = _storage._store_722c8d56560652(value_28._cell(2).value, value_36)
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
                value_37 = local_t2p_l22306_2fc69e1808_15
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

def fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e(state, local_t2p_l22307_06afb30a29_0, local_t2p_l22308_65cf54296e_1, local_t2p_l22309_d82b148bab_2, local_t2p_l22310_d6bd07bdf4_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e"
    with state._heap.frame(state, (local_t2p_l22307_06afb30a29_0, local_t2p_l22308_65cf54296e_1, local_t2p_l22309_d82b148bab_2, local_t2p_l22310_d6bd07bdf4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22310_d6bd07bdf4_3.get()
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

def fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421(state, local_t2p_l22311_300dab39fa_0, local_t2p_l22312_7803b03a12_1, local_t2p_l22313_70b9f3f4d6_2, local_t2p_l22314_e1b533f1ff_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421"
    with state._heap.frame(state, (local_t2p_l22311_300dab39fa_0, local_t2p_l22312_7803b03a12_1, local_t2p_l22313_70b9f3f4d6_2, local_t2p_l22314_e1b533f1ff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22314_e1b533f1ff_3.get()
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
