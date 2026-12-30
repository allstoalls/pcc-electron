# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663633366336393730363236663631373236343566373437335f733461373334333663363937303632366636313732363434383666373337343566333333333334"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_readText_eae4ebc524(self):
        return self._cell(0)

    @property
    def _slot_writeText_1a2780a45d(self):
        return self._cell(1)

    @property
    def _slot_clear_913a4cb91b(self):
        return self._cell(2)

class Type_t2p_rt_electron_clipboard_ts_JsElectronC_15b29c1ebb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663633366336393730363236663631373236343566373437335f7334613733343536633635363337343732366636653433366336393730363236663631373236343566333433333338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c = False
def fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c"
    global _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron clipboard requires its native text host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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

_linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b = False
def fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b"
    global _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b74c2fd77579
    if not _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_clipboard_metadata_c95c05304b as unit_b74c2fd77579
        _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l24527_7c3f35bf08_1 = value_1
                _roots.scopes[-1].append(local_t2p_l24527_7c3f35bf08_1)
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
                    _stmt_stack.append([])
                    try:
                        def value_3():
                            def invoke():
                                return fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52(state, _Cell(argument0))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke():
                                return fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84(state)
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _roots.keep(Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(value_4, value_6, value_8))
                        local_t2p_l24528_cb7c782466_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l24528_cb7c782466_9)
                    value_12 = value_11
                local_t2p_l24529_4766197d3d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l24529_4766197d3d_12)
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
                        value_14 = local_t2p_l24527_7c3f35bf08_1
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        value_16 = local_t2p_l24529_4766197d3d_12
                        value_17 = Type_t2p_rt_electron_clipboard_ts_JsElectronC_15b29c1ebb(value_15, value_16, True)
                        local_t2p_l24530_bf57f81a82_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l24530_bf57f81a82_17)
                    value_20 = value_19
                local_t2p_l24531_d194ab2c85_20 = value_20
                _roots.scopes[-1].append(local_t2p_l24531_d194ab2c85_20)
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
                value_22 = unit_b74c2fd77579.fn_t2p_rt_electron_clipboard_metadata_ts_js_6de64c73e4(state)
                _stmt_stack[-1].append(value_22)
                local_t2p_l24532_1a4d1cb029_22 = value_22
                _roots.scopes[-1].append(local_t2p_l24532_1a4d1cb029_22)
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
                    local_t2p_l24533_f05dd5de1a_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l24533_f05dd5de1a_23
                            value_26 = local_t2p_l24532_1a4d1cb029_22
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = local_t2p_l24532_1a4d1cb029_22
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = local_t2p_l24533_f05dd5de1a_23
                                    value_36 = value_35
                                    if math.isnan(value_36):
                                        value_36 = 0
                                    elif math.isinf(value_36):
                                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                    else:
                                        value_36 = int(value_36)
                                    value_37 = int(value_36) & ((1 << 64) - 1)
                                    if value_37 < 0 or value_37 >= len(value_34.cells):
                                        raise PortableFault(1, None)
                                    value_38 = value_34.cells[value_37].get()
                                    local_t2p_l24534_9443f3f707_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l24534_9443f3f707_38)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_40 = local_t2p_l24534_9443f3f707_38
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                    local_t2p_l24535_8319619fa7_42 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l24535_8319619fa7_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l24534_9443f3f707_38
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l24534_9443f3f707_38
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(True)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l24531_d194ab2c85_20
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l24535_8319619fa7_42
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    def value_60(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_61 = capture0.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture1.get()
                                            value_64 = _Cell(value_63)
                                            return value_60(value_62, value_64)
                                        return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987), (state, capture0, capture1,))
                                    value_65 = _roots.keep(value_60(value_57, value_59))
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_45, value_49, value_53, value_54, value_55, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l24536_4960e2149b_67 = _roots.bind(_Cell(value_67))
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
                                    value_69 = local_t2p_l24534_9443f3f707_38
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                    value_72 = value_71
                                    if value_71:
                                        value_73 = local_t2p_l24536_4960e2149b_67.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _storage._read_tag_722c8d56560652(value_73, _roots.operands[-1])
                                        value_75 = value_74 == 7
                                        value_72 = value_75
                                    if value_72:
                                        def value_76():
                                            nonlocal local_t2p_l24533_f05dd5de1a_23, local_t2p_l24535_8319619fa7_42
                                            with _roots.heap.statement_context:
                                                value_77 = None
                                                try:
                                                    value_79 = local_t2p_l24536_4960e2149b_67.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    if value_79.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79._read(0)
                                                    _stmt_stack[-1].append(value_80)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    _stmt_stack[-1].append(value_81)
                                                    value_78 = value_81
                                                except PortableFault as value_82:
                                                    value_77 = value_82
                                                    value_78 = None
                                                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = _Cell(value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _Cell("prototype")
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, value_85)
                                                _stmt_stack[-1].append(value_86)
                                                if value_77 is not None:
                                                    raise value_77
                                                value_78._cell(0).value = _storage._store_722c8d56560652(value_78._cell(0).value, value_86)
                                        value_76()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l24527_7c3f35bf08_1
                                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l24535_8319619fa7_42
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l24536_4960e2149b_67.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _storage._copy_722c8d56560652(value_92, False)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, value_91, value_94)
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
                                value_96 = local_t2p_l24533_f05dd5de1a_23
                                value_97 = value_96 + 1.0
                                local_t2p_l24533_f05dd5de1a_23 = value_97
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_98 = local_t2p_l24531_d194ab2c85_20
                _roots.operands[0].append(value_98)
                return value_98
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

_linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2 = False
def fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2(state, local_t2p_l24537_1698180e9c_0, local_t2p_l24538_d552d9e8c8_1) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2"
    global _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2 = True
    with state._heap.frame(state, (local_t2p_l24537_1698180e9c_0, local_t2p_l24538_d552d9e8c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24537_1698180e9c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: cannot bind a retired clipboard host")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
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
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l24537_1698180e9c_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l24538_d552d9e8c8_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(1).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, local_t2p_l24539_ffc4919c4c_0) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233"
    with state._heap.frame(state, (local_t2p_l24539_ffc4919c4c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l24539_ffc4919c4c_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l24539_ffc4919c4c_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_12():
                            def invoke():
                                return fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                            def clone():
                                return value_12()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c), (state, ))
                        value_13 = _roots.keep(value_12())
                        def value_14():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd(state, _Cell(argument0))
                            def clone():
                                return value_14()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd), (state, ))
                        value_15 = _roots.keep(value_14())
                        def value_16():
                            def invoke():
                                return fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b(state)
                            def clone():
                                return value_16()
                            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b), (state, ))
                        value_17 = _roots.keep(value_16())
                        value_18 = _roots.keep(Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(value_13, value_15, value_17))
                        local_t2p_l24540_8acbceb6fd_18 = _roots.bind(_Cell(value_18))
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
                    value_20 = _roots.keep(local_t2p_l24540_8acbceb6fd_18)
                    value_21 = value_20
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_21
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

def fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52(state, local_t2p_l24541_d9a38421e5_0):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52"
    with state._heap.frame(state, (local_t2p_l24541_d9a38421e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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

def fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84(state) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                _stmt_stack[-1].append(value_1)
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

_linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987 = False
def fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987(state, local_t2p_l24542_47c97bd13d_0, local_t2p_l24543_c7a277f3a6_1, local_t2p_l24544_2a84ab5816_2, local_t2p_l24545_6c666cff47_3, local_t2p_l24546_4f337cbd13_4, local_t2p_l24547_92eb447c65_5):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987"
    global _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987 = True
    with state._heap.frame(state, (local_t2p_l24542_47c97bd13d_0, local_t2p_l24543_c7a277f3a6_1, local_t2p_l24544_2a84ab5816_2, local_t2p_l24545_6c666cff47_3, local_t2p_l24546_4f337cbd13_4, local_t2p_l24547_92eb447c65_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24542_47c97bd13d_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: Electron clipboard host has retired")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l24543_c7a277f3a6_1.get()
                value_14 = value_13 == "writeText"
                if value_14:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l24547_92eb447c65_5.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            local_t2p_l24548_4bedf08cc6_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l24548_4bedf08cc6_18)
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
                            value_20 = local_t2p_l24548_4bedf08cc6_18
                            value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                            value_22 = value_21 != 4
                            if value_22:
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l24548_4bedf08cc6_18
                                    value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                                    value_25 = value_24 == 0
                                    if value_25:
                                        value_26 = "undefined"
                                    else:
                                        value_27 = local_t2p_l24548_4bedf08cc6_18
                                        value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                                        value_29 = value_28 == 1
                                        if value_29:
                                            value_30 = "null"
                                        else:
                                            value_30 = ""
                                        value_26 = value_30
                                    value_31 = "Error processing argument at index 0, conversion failure from " + value_26
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    _roots.operands[0].append(value_33)
                                    return value_33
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
                            value_34 = local_t2p_l24542_47c97bd13d_0.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l24548_4bedf08cc6_18
                            if value_39.tag != 4:
                                raise PortableFault(1, None)
                            value_40 = value_39._read(0)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_41 = value_38.invoke(value_40)
                            _stmt_stack[-1].append(value_41)
                            _roots.operands[0].append(value_41)
                            return value_41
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
                value_42 = local_t2p_l24543_c7a277f3a6_1.get()
                value_43 = value_42 == "readText"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l24542_47c97bd13d_0.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.invoke()
                        _stmt_stack[-1].append(value_49)
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l24543_c7a277f3a6_1.get()
                value_51 = value_50 == "clear"
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l24542_47c97bd13d_0.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.invoke()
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
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_58)
                        _roots.operands[0].append(value_58)
                        return value_58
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
                value_59 = local_t2p_l24543_c7a277f3a6_1.get()
                value_60 = "t2p: Electron clipboard." + value_59
                value_61 = value_60 + " requires its original format/ClipboardItem protocol"
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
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

def fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd(state, local_t2p_l24549_93361d451e_0):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd"
    with state._heap.frame(state, (local_t2p_l24549_93361d451e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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

def fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b(state) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
                _stmt_stack[-1].append(value_1)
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
