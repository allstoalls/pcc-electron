# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f7334613733353037323666373436663633366636633533363336383635366436353566333933333338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_scheme_cd89249445(self):
        return self._cell(0)

    @property
    def _slot_standard_fe6d3468cf(self):
        return self._cell(1)

    @property
    def _slot_secure_6a934b4514(self):
        return self._cell(2)

    @property
    def _slot_bypassCSP_3be72a2a11(self):
        return self._cell(3)

    @property
    def _slot_allowServiceWorkers_543d8b3a6f(self):
        return self._cell(4)

    @property
    def _slot_supportFetchAPI_4a1f0baff4(self):
        return self._cell(5)

    @property
    def _slot_corsEnabled_2fa26fd847(self):
        return self._cell(6)

    @property
    def _slot_stream_dca83e717b(self):
        return self._cell(7)

    @property
    def _slot_codeCache_6fb6e52bcb(self):
        return self._cell(8)

class Type_t2p_rt_electron_protocol_ts_JsProtocolHo_fb2641deab(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f733461373335303732366637343666363336663663343836663733373435663331333133343333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_schemes_a53e9e45d6(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f73343836313665363436633635373235663331333233343336"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_scheme_cd89249445(self):
        return self._cell(0)

    @property
    def _slot_intercept_2ba9ed81ae(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f73353037323666373436663633366636633532363536373639373337343732373935663331333333313335"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(1)

class Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f7334613733343536633635363337343732366636653530373236663734366636333666366335663331333333383334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_session_3f3af1eceb(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(3)

    @property
    def _slot_global_8001c27439(self):
        return self._cell(4)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_http_e0603c499a(self):
        return self._cell(7)

    @property
    def _slot_standards_0b21aaddae(self):
        return self._cell(8)

    @property
    def _slot_registries_06402afab8(self):
        return self._cell(9)

    @property
    def _slot_defaultProtocol_eb91fc1628(self):
        return self._cell(10)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(11)

_linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = False
def fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9"
    global _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron protocol requires its native document host")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_protocol_ts_JsProtocolHo_fb2641deab(value_2, value_4, value_6))
                        local_t2p_l11779_4b5f01160e_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l11779_4b5f01160e_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = False
def fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, local_t2p_l11780_ac9d2ca167_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70"
    global _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = True
    with state._heap.frame(state, (local_t2p_l11780_ac9d2ca167_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11780_ac9d2ca167_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: Electron protocol owner is retired")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = False
def fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, local_t2p_l11781_5b8894d9c3_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399"
    global _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399, unit_8bbb157562b1, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = True
    with state._heap.frame(state, (local_t2p_l11781_5b8894d9c3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l11781_5b8894d9c3_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, local_t2p_l11782_397410beda_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l11782_397410beda_0.get()
            value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
            value_4 = value_3 == 6
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l11782_397410beda_0.get()
                if value_6.tag != 6:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                value_10 = _storage._copy_798546d244897c(value_9, False)
                value_11 = value_10.tag
                value_12 = value_11 == 3
                value_5 = value_12
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11782_397410beda_0, _leaf_result))

def fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("Argument must be an array of custom schemes.")
                _roots.operands[-1].append(value_1)
                value_2 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, local_t2p_l11783_322d4d56c2_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80"
    with state._heap.frame(state, (local_t2p_l11783_322d4d56c2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11783_322d4d56c2_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l11784_6ae9d8ab0d_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l11784_6ae9d8ab0d_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l11785_7e6f81bfa4_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l11785_7e6f81bfa4_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(len(value_11.cells))
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11786_640d954d9c_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l11786_640d954d9c_15
                            value_18 = local_t2p_l11785_7e6f81bfa4_8.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            try:
                                value_25 = local_t2p_l11785_7e6f81bfa4_8.get()
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l11786_640d954d9c_15
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                local_t2p_l11787_c7c7157d43_30 = value_30
                            finally:
                                _roots.heap.poll()
                            try:
                                value_32 = local_t2p_l11787_c7c7157d43_30
                                value_33 = value_32 >= 65.0
                                value_34 = value_33
                                if value_33:
                                    value_35 = local_t2p_l11787_c7c7157d43_30
                                    value_36 = value_35 <= 90.0
                                    value_34 = value_36
                                value_37 = value_34
                                if not value_34:
                                    value_38 = local_t2p_l11787_c7c7157d43_30
                                    value_39 = value_38 >= 97.0
                                    value_40 = value_39
                                    if value_39:
                                        value_41 = local_t2p_l11787_c7c7157d43_30
                                        value_42 = value_41 <= 122.0
                                        value_40 = value_42
                                    value_37 = value_40
                                local_t2p_l11788_25b8a3800d_42 = value_37
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l11788_25b8a3800d_42
                                value_45 = _roots.keep(not (value_44))
                                value_46 = value_45
                                if value_45:
                                    value_47 = local_t2p_l11786_640d954d9c_15
                                    value_48 = value_47 == 0.0
                                    value_49 = value_48
                                    if not value_48:
                                        value_50 = local_t2p_l11787_c7c7157d43_30
                                        value_51 = value_50 >= 48.0
                                        value_52 = value_51
                                        if value_51:
                                            value_53 = local_t2p_l11787_c7c7157d43_30
                                            value_54 = value_53 <= 57.0
                                            value_52 = value_54
                                        value_55 = value_52
                                        if not value_52:
                                            value_56 = local_t2p_l11787_c7c7157d43_30
                                            value_57 = value_56 == 43.0
                                            value_55 = value_57
                                        value_58 = value_55
                                        if not value_55:
                                            value_59 = local_t2p_l11787_c7c7157d43_30
                                            value_60 = value_59 == 45.0
                                            value_58 = value_60
                                        value_61 = value_58
                                        if not value_58:
                                            value_62 = local_t2p_l11787_c7c7157d43_30
                                            value_63 = value_62 == 46.0
                                            value_61 = value_63
                                        value_64 = _roots.keep(not (value_61))
                                        value_49 = value_64
                                    value_46 = value_49
                                if value_46:
                                    try:
                                        return False
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l11786_640d954d9c_15
                                value_66 = value_65 + 1.0
                                local_t2p_l11786_640d954d9c_15 = value_66
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = False
def fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, local_t2p_l11789_ea81691d0d_0, local_t2p_l11790_4a62e3a67c_1) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e"
    global _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = True
    with state._heap.frame(state, (local_t2p_l11789_ea81691d0d_0, local_t2p_l11790_4a62e3a67c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11789_ea81691d0d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_8 = local_t2p_l11789_ea81691d0d_0.get()
                            _roots.operands[-1].append(value_8)
                            value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _roots.operands[-1].append(value_10)
                            value_11 = local_t2p_l11790_4a62e3a67c_1.get()
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                            raise _Return(value_15)
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l11791_b16f6cc93b_15 = _roots.bind(_Cell(value_7.value))
                                with _roots.heap.statement_context:
                                    raise _Return(False)
                        else:
                            raise
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            pass
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = False
def fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, local_t2p_l11792_67cfcf73b2_0, local_t2p_l11793_bccc67d03f_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31"
    global _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = True
    with state._heap.frame(state, (local_t2p_l11792_67cfcf73b2_0, local_t2p_l11793_bccc67d03f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11792_67cfcf73b2_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11793_bccc67d03f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l11794_63eedbd9b8_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l11792_67cfcf73b2_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.invoke()
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = _Cell("protocol.registerSchemesAsPrivileged should be called before app is ready")
                        _roots.operands[-1].append(value_17)
                        value_18 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_17)
                        _roots.operands[-1].append(value_18)
                        raise _Return(value_18)
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11794_63eedbd9b8_9.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, value_21)
                value_23 = _roots.keep(not (value_22))
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                        _roots.operands[-1].append(value_24)
                        raise _Return(value_24)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l11795_ca9dc8c319_25 = _roots.bind(_Cell(value_25))
                    finally:
                        _roots.heap.poll()
                    value_27 = _roots.keep(local_t2p_l11795_ca9dc8c319_25)
                    value_28 = _roots.keep(value_27)
                local_t2p_l11796_85142cdc64_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l11794_63eedbd9b8_9.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_32)
                local_t2p_l11797_6d095153a3_33 = value_33
            with _roots.heap.statement_context:
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_35)
                local_t2p_l11798_ad1a3a7123_35 = _roots.bind(_Cell(value_35))
            try:
                local_t2p_l11799_471508e44c_36 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11800_98f664125c_37 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l11800_98f664125c_37
                            value_40 = local_t2p_l11797_6d095153a3_33
                            value_41 = value_39 < value_40
                            value_42 = value_41
                        finally:
                            _roots.heap.poll()
                        if not value_42:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l11799_471508e44c_36 = False
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_43)
                                    local_t2p_l11801_df7b21a43c_43 = _roots.bind(_Cell(value_43))
                                with _roots.heap.statement_context:
                                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_45)
                                    local_t2p_l11802_d3bbd5617b_45 = _roots.bind(_Cell(value_45))
                                with _roots.heap.statement_context:
                                    value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_47)
                                    local_t2p_l11803_bbfd3270d9_47 = _roots.bind(_Cell(value_47))
                                with _roots.heap.statement_context:
                                    value_49 = _roots.keep(None)
                                    try:
                                        try:
                                            def value_51():
                                                nonlocal local_t2p_l11797_6d095153a3_33, local_t2p_l11799_471508e44c_36, local_t2p_l11800_98f664125c_37
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l11794_63eedbd9b8_9.get()
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                    _roots.operands[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = local_t2p_l11800_98f664125c_37
                                                    value_56 = _Cell(value_55)
                                                    _roots.operands[-1].append(value_56)
                                                    value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_54, value_56)
                                                    _roots.operands[-1].append(value_57)
                                                    local_t2p_l11801_df7b21a43c_43.value = _storage._store_37f69ecb266d05(local_t2p_l11801_df7b21a43c_43.value, value_57)
                                                with _roots.heap.statement_context:
                                                    value_58 = local_t2p_l11801_df7b21a43c_43.get()
                                                    _roots.operands[-1].append(value_58)
                                                    value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                                                    value_60 = value_59 != 6
                                                    if value_60:
                                                        with _roots.heap.statement_context:
                                                            value_61 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                            _roots.operands[-1].append(value_61)
                                                            raise _Return(value_61)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_62 = local_t2p_l11801_df7b21a43c_43.get()
                                                    _roots.operands[-1].append(value_62)
                                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                                    _roots.operands[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = _Cell("scheme")
                                                    _roots.operands[-1].append(value_65)
                                                    value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_64, value_65)
                                                    _roots.operands[-1].append(value_66)
                                                    local_t2p_l11802_d3bbd5617b_45.value = _storage._store_37f69ecb266d05(local_t2p_l11802_d3bbd5617b_45.value, value_66)
                                            value_51()
                                        except _Thrown as value_50:
                                            if value_50.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l11804_0ce4db6789_66 = _roots.bind(_Cell(value_50.value))
                                                    with _roots.heap.statement_context:
                                                        value_68 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                        _roots.operands[-1].append(value_68)
                                                        raise _Return(value_68)
                                            else:
                                                raise
                                    except BaseException as value_50:
                                        value_49 = value_50
                                    if not isinstance(value_49, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_49):
                                                pass
                                        except BaseException as value_50:
                                            value_49 = value_50
                                    if value_49 is not None:
                                        raise value_49
                                with _roots.heap.statement_context:
                                    value_69 = local_t2p_l11802_d3bbd5617b_45.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _storage._read_tag_37f69ecb266d05(value_69, _roots.operands[-1])
                                    value_71 = value_70 != 4
                                    if value_71:
                                        def value_72():
                                            nonlocal local_t2p_l11797_6d095153a3_33, local_t2p_l11799_471508e44c_36, local_t2p_l11800_98f664125c_37
                                            with _roots.heap.statement_context:
                                                value_73 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                _roots.operands[-1].append(value_73)
                                                raise _Return(value_73)
                                        value_72()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_74 = _roots.keep(None)
                                    try:
                                        try:
                                            def value_76():
                                                nonlocal local_t2p_l11797_6d095153a3_33, local_t2p_l11799_471508e44c_36, local_t2p_l11800_98f664125c_37
                                                with _roots.heap.statement_context:
                                                    value_77 = local_t2p_l11801_df7b21a43c_43.get()
                                                    _roots.operands[-1].append(value_77)
                                                    value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                                    _roots.operands[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _roots.operands[-1].append(value_79)
                                                    value_80 = _Cell("privileges")
                                                    _roots.operands[-1].append(value_80)
                                                    value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_79, value_80)
                                                    _roots.operands[-1].append(value_81)
                                                    local_t2p_l11803_bbfd3270d9_47.value = _storage._store_37f69ecb266d05(local_t2p_l11803_bbfd3270d9_47.value, value_81)
                                            value_76()
                                        except _Thrown as value_75:
                                            if value_75.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l11805_0d92c427dc_81 = _roots.bind(_Cell(value_75.value))
                                                    try:
                                                        value_83 = local_t2p_l11805_0d92c427dc_81.get()
                                                        value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                                        local_t2p_l11798_ad1a3a7123_35.value = _storage._store_37f69ecb266d05(local_t2p_l11798_ad1a3a7123_35.value, value_84)
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        local_t2p_l11799_471508e44c_36 = True
                                                    finally:
                                                        _roots.heap.poll()
                                            else:
                                                raise
                                    except BaseException as value_75:
                                        value_74 = value_75
                                    if not isinstance(value_74, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_74):
                                                pass
                                        except BaseException as value_75:
                                            value_74 = value_75
                                    if value_74 is not None:
                                        raise value_74
                                with _roots.heap.statement_context:
                                    value_85 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell("standard")
                                    _roots.operands[-1].append(value_88)
                                    value_89 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_87, value_88)
                                    local_t2p_l11806_cd43e1ee92_89 = value_89
                                with _roots.heap.statement_context:
                                    value_91 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_91)
                                    value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell("secure")
                                    _roots.operands[-1].append(value_94)
                                    value_95 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_93, value_94)
                                    local_t2p_l11807_a1b672772d_95 = value_95
                                with _roots.heap.statement_context:
                                    value_97 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _Cell("bypassCSP")
                                    _roots.operands[-1].append(value_100)
                                    value_101 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_99, value_100)
                                    local_t2p_l11808_1fc486353a_101 = value_101
                                with _roots.heap.statement_context:
                                    value_103 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _roots.operands[-1].append(value_105)
                                    value_106 = _Cell("allowServiceWorkers")
                                    _roots.operands[-1].append(value_106)
                                    value_107 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_105, value_106)
                                    local_t2p_l11809_72fd50c8f1_107 = value_107
                                with _roots.heap.statement_context:
                                    value_109 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _Cell("supportFetchAPI")
                                    _roots.operands[-1].append(value_112)
                                    value_113 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_111, value_112)
                                    local_t2p_l11810_2cdfa60fbd_113 = value_113
                                with _roots.heap.statement_context:
                                    value_115 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                    _roots.operands[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _Cell("corsEnabled")
                                    _roots.operands[-1].append(value_118)
                                    value_119 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_117, value_118)
                                    local_t2p_l11811_9d19cb074a_119 = value_119
                                with _roots.heap.statement_context:
                                    value_121 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_121)
                                    value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                    _roots.operands[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _roots.operands[-1].append(value_123)
                                    value_124 = _Cell("stream")
                                    _roots.operands[-1].append(value_124)
                                    value_125 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_123, value_124)
                                    local_t2p_l11812_cc85eaa0fe_125 = value_125
                                with _roots.heap.statement_context:
                                    value_127 = local_t2p_l11803_bbfd3270d9_47.get()
                                    _roots.operands[-1].append(value_127)
                                    value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                    _roots.operands[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _roots.operands[-1].append(value_129)
                                    value_130 = _Cell("codeCache")
                                    _roots.operands[-1].append(value_130)
                                    value_131 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_129, value_130)
                                    local_t2p_l11813_98c3e41de6_131 = value_131
                                with _roots.heap.statement_context:
                                    value_133 = local_t2p_l11796_85142cdc64_28.get()
                                    _roots.operands[-1].append(value_133)
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    _roots.operands[-1].append(value_134)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_135 = local_t2p_l11802_d3bbd5617b_45.get()
                                            if value_135.tag != 4:
                                                raise PortableFault(1, None)
                                            value_136 = value_135._read(0)
                                            value_137 = local_t2p_l11806_cd43e1ee92_89
                                            value_138 = local_t2p_l11807_a1b672772d_95
                                            value_139 = local_t2p_l11808_1fc486353a_101
                                            value_140 = local_t2p_l11809_72fd50c8f1_107
                                            value_141 = local_t2p_l11810_2cdfa60fbd_113
                                            value_142 = local_t2p_l11811_9d19cb074a_119
                                            value_143 = local_t2p_l11812_cc85eaa0fe_125
                                            value_144 = local_t2p_l11813_98c3e41de6_131
                                            value_145 = Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(value_136, value_137, value_138, value_139, value_140, value_141, value_142, value_143, value_144)
                                            local_t2p_l11814_66f4e4247c_145 = _roots.bind(_Cell(value_145))
                                        finally:
                                            _roots.heap.poll()
                                        value_147 = _roots.keep(local_t2p_l11814_66f4e4247c_145)
                                        value_148 = _roots.keep(value_147)
                                    value_149 = _roots.keep(value_134.capacity)
                                    try:
                                        value_134.cells.append(_Cell(value_148))
                                        value_150 = _roots.keep(len(value_134.cells))
                                        value_134.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                        if value_134.capacity != value_149:
                                            value_134.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_151 = local_t2p_l11800_98f664125c_37
                                value_152 = value_151 + 1.0
                                local_t2p_l11800_98f664125c_37 = value_152
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11815_404f463290_152 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_154 = local_t2p_l11815_404f463290_152
                            value_155 = local_t2p_l11796_85142cdc64_28.get()
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = len(value_156.cells)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            value_159 = float(value_158)
                            value_160 = value_154 < value_159
                            value_161 = value_160
                        finally:
                            _roots.heap.poll()
                        if not value_161:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = local_t2p_l11796_85142cdc64_28.get()
                                    if value_162 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_162.get()
                                    value_164 = local_t2p_l11815_404f463290_152
                                    value_165 = value_164
                                    if math.isnan(value_165):
                                        value_165 = 0
                                    elif math.isinf(value_165):
                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                    else:
                                        value_165 = int(value_165)
                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                    if value_166 < 0 or value_166 >= len(value_163.cells):
                                        raise PortableFault(1, None)
                                    value_167 = value_163.cells[value_166].get()
                                    local_t2p_l11816_ee5cdd3659_167 = _roots.bind(_Cell(value_167))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_169 = local_t2p_l11816_ee5cdd3659_167.get()
                                    _roots.operands[-1].append(value_169)
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _roots.operands[-1].append(value_170)
                                    value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                                    value_172 = _Cell(value_171)
                                    _roots.operands[-1].append(value_172)
                                    value_173 = fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, value_172)
                                    value_174 = _roots.keep(not (value_173))
                                    if value_174:
                                        def value_175():
                                            nonlocal local_t2p_l11797_6d095153a3_33, local_t2p_l11799_471508e44c_36, local_t2p_l11815_404f463290_152
                                            with _roots.heap.statement_context:
                                                value_176 = local_t2p_l11816_ee5cdd3659_167.get()
                                                _roots.operands[-1].append(value_176)
                                                if value_176 is None:
                                                    raise PortableFault(1, None)
                                                value_177 = value_176.get()
                                                _roots.operands[-1].append(value_177)
                                                value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                                value_179 = "Invalid scheme name '" + value_178
                                                value_180 = value_179 + "'. Scheme names must start with an ASCII letter and contain only ASCII letters, digits, '+', '-', or '.'."
                                                value_181 = _Cell(value_180)
                                                _roots.operands[-1].append(value_181)
                                                value_182 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_181)
                                                _roots.operands[-1].append(value_182)
                                                raise _Return(value_182)
                                        value_175()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_183 = local_t2p_l11816_ee5cdd3659_167.get()
                                    _roots.operands[-1].append(value_183)
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    _roots.operands[-1].append(value_184)
                                    value_185 = (value_184._fields[8].get() if value_184._addressed & (1 << 8) else value_184._fields[8])
                                    value_186 = value_185
                                    if value_185:
                                        value_187 = local_t2p_l11816_ee5cdd3659_167.get()
                                        _roots.operands[-1].append(value_187)
                                        if value_187 is None:
                                            raise PortableFault(1, None)
                                        value_188 = value_187.get()
                                        _roots.operands[-1].append(value_188)
                                        value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                                        value_190 = _roots.keep(not (value_189))
                                        value_186 = value_190
                                    if value_186:
                                        def value_191():
                                            nonlocal local_t2p_l11797_6d095153a3_33, local_t2p_l11799_471508e44c_36, local_t2p_l11815_404f463290_152
                                            with _roots.heap.statement_context:
                                                value_192 = _Cell("Code cache can only be enabled when the custom scheme is registered as standard scheme.")
                                                _roots.operands[-1].append(value_192)
                                                value_193 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_192)
                                                _roots.operands[-1].append(value_193)
                                                raise _Return(value_193)
                                        value_191()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_194 = local_t2p_l11815_404f463290_152
                                value_195 = value_194 + 1.0
                                local_t2p_l11815_404f463290_152 = value_195
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_196 = _Vector([], 0)
                        local_t2p_l11817_bc962d5692_196 = _roots.bind(_Cell(value_196))
                    finally:
                        _roots.heap.poll()
                    value_198 = _roots.keep(local_t2p_l11817_bc962d5692_196)
                    value_199 = _roots.keep(value_198)
                local_t2p_l11818_65d83ef787_199 = _roots.bind(_Cell(value_199))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11819_50ca1f0397_200 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_202 = local_t2p_l11819_50ca1f0397_200
                            value_203 = local_t2p_l11796_85142cdc64_28.get()
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            value_205 = len(value_204.cells)
                            value_206 = int(value_205) & ((1 << 64) - 1)
                            value_207 = float(value_206)
                            value_208 = value_202 < value_207
                            value_209 = value_208
                        finally:
                            _roots.heap.poll()
                        if not value_209:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_210 = local_t2p_l11796_85142cdc64_28.get()
                                _roots.operands[-1].append(value_210)
                                if value_210 is None:
                                    raise PortableFault(1, None)
                                value_211 = value_210.get()
                                _roots.operands[-1].append(value_211)
                                value_212 = local_t2p_l11819_50ca1f0397_200
                                value_213 = _roots.keep(value_212)
                                if math.isnan(value_213):
                                    value_213 = 0
                                elif math.isinf(value_213):
                                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                                else:
                                    value_213 = int(value_213)
                                value_214 = int(value_213) & ((1 << 64) - 1)
                                if value_214 < 0 or value_214 >= len(value_211.cells):
                                    raise PortableFault(1, None)
                                value_215 = value_211.cells[value_214].get()
                                _roots.operands[-1].append(value_215)
                                if value_215 is None:
                                    raise PortableFault(1, None)
                                value_216 = value_215.get()
                                _roots.operands[-1].append(value_216)
                                value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                                if value_217:
                                    with _roots.heap.statement_context:
                                        value_218 = local_t2p_l11818_65d83ef787_199.get()
                                        _roots.operands[-1].append(value_218)
                                        if value_218 is None:
                                            raise PortableFault(1, None)
                                        value_219 = value_218.get()
                                        _roots.operands[-1].append(value_219)
                                        value_220 = local_t2p_l11796_85142cdc64_28.get()
                                        _roots.operands[-1].append(value_220)
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _roots.operands[-1].append(value_221)
                                        value_222 = local_t2p_l11819_50ca1f0397_200
                                        value_223 = _roots.keep(value_222)
                                        if math.isnan(value_223):
                                            value_223 = 0
                                        elif math.isinf(value_223):
                                            value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                        else:
                                            value_223 = int(value_223)
                                        value_224 = int(value_223) & ((1 << 64) - 1)
                                        if value_224 < 0 or value_224 >= len(value_221.cells):
                                            raise PortableFault(1, None)
                                        value_225 = value_221.cells[value_224].get()
                                        _roots.operands[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _roots.operands[-1].append(value_226)
                                        value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                                        value_228 = _roots.keep(value_219.capacity)
                                        try:
                                            value_219.cells.append(_Cell(value_227))
                                            value_229 = _roots.keep(len(value_219.cells))
                                            value_219.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                            if value_219.capacity != value_228:
                                                value_219.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_230 = local_t2p_l11819_50ca1f0397_200
                                value_231 = value_230 + 1.0
                                local_t2p_l11819_50ca1f0397_200 = value_231
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_232 = local_t2p_l11792_67cfcf73b2_0.get()
                _roots.operands[-1].append(value_232)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_233)
            with _roots.heap.statement_context:
                value_235 = local_t2p_l11792_67cfcf73b2_0.get()
                _roots.operands[-1].append(value_235)
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235.get()
                _roots.operands[-1].append(value_236)
                value_237 = (value_236._fields[6].get() if value_236._addressed & (1 << 6) else value_236._fields[6])
                _roots.operands[-1].append(value_237)
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237.get()
                _roots.operands[-1].append(value_238)
                value_239 = (value_238._fields[1].get() if value_238._addressed & (1 << 1) else value_238._fields[1])
                _roots.operands[-1].append(value_239)
                value_240 = local_t2p_l11796_85142cdc64_28.get()
                _roots.operands[-1].append(value_240)
                if value_239 is None:
                    raise PortableFault(1, None)
                value_241 = value_239.invoke(value_240)
            with _roots.heap.statement_context:
                value_242 = local_t2p_l11792_67cfcf73b2_0.get()
                _roots.operands[-1].append(value_242)
                value_243 = _Cell(value_242)
                _roots.operands[-1].append(value_243)
                value_244 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_243)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11820_884d457d3c_244 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_246 = local_t2p_l11820_884d457d3c_244
                            value_247 = local_t2p_l11818_65d83ef787_199.get()
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247.get()
                            value_249 = len(value_248.cells)
                            value_250 = int(value_249) & ((1 << 64) - 1)
                            value_251 = float(value_250)
                            value_252 = value_246 < value_251
                            value_253 = value_252
                        finally:
                            _roots.heap.poll()
                        if not value_253:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_254 = local_t2p_l11792_67cfcf73b2_0.get()
                                _roots.operands[-1].append(value_254)
                                if value_254 is None:
                                    raise PortableFault(1, None)
                                value_255 = value_254.get()
                                _roots.operands[-1].append(value_255)
                                value_256 = (value_255._fields[8].get() if value_255._addressed & (1 << 8) else value_255._fields[8])
                                _roots.operands[-1].append(value_256)
                                if value_256 is None:
                                    raise PortableFault(1, None)
                                value_257 = value_256.get()
                                _roots.operands[-1].append(value_257)
                                value_258 = local_t2p_l11818_65d83ef787_199.get()
                                _roots.operands[-1].append(value_258)
                                if value_258 is None:
                                    raise PortableFault(1, None)
                                value_259 = value_258.get()
                                _roots.operands[-1].append(value_259)
                                value_260 = local_t2p_l11820_884d457d3c_244
                                value_261 = _roots.keep(value_260)
                                if math.isnan(value_261):
                                    value_261 = 0
                                elif math.isinf(value_261):
                                    value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                else:
                                    value_261 = int(value_261)
                                value_262 = int(value_261) & ((1 << 64) - 1)
                                if value_262 < 0 or value_262 >= len(value_259.cells):
                                    raise PortableFault(1, None)
                                value_263 = value_259.cells[value_262].get()
                                value_264 = _roots.keep(value_257.capacity)
                                try:
                                    value_257.cells.append(_Cell(value_263))
                                    value_265 = _roots.keep(len(value_257.cells))
                                    value_257.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
                                    if value_257.capacity != value_264:
                                        value_257.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_266 = local_t2p_l11820_884d457d3c_244
                                value_267 = value_266 + 1.0
                                local_t2p_l11820_884d457d3c_244 = value_267
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_268 = local_t2p_l11799_471508e44c_36
                if value_268:
                    with _roots.heap.statement_context:
                        value_269 = local_t2p_l11798_ad1a3a7123_35.get()
                        _roots.operands[-1].append(value_269)
                        value_270 = _storage._copy_37f69ecb266d05(value_269, False)
                        _roots.operands[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _roots.operands[-1].append(value_271)
                        value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_271)
                        _roots.operands[-1].append(value_272)
                        raise _Return(value_272)
                else:
                    pass
            with _roots.heap.statement_context:
                value_273 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_273)
                raise _Return(value_273)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = False
def fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, local_t2p_l11821_dcc2b3b1ee_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69"
    global _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = True
    with state._heap.frame(state, (local_t2p_l11821_dcc2b3b1ee_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("http")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("https")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("file")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_7, value_10], 3))
                        local_t2p_l11822_f7ea99b7c9_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l11822_f7ea99b7c9_11)
                    value_14 = _roots.keep(value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l11823_0d91ea644b_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l11823_0d91ea644b_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell("includes")
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l11823_0d91ea644b_16.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l11821_dcc2b3b1ee_0.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_29], 1)
                        local_t2p_l11824_43678e99ac_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l11824_43678e99ac_30)
                    value_33 = _roots.keep(value_32)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("[\"http\",\"https\",\"file\"].includes")
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(True)
                _roots.operands[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_23, value_26, value_34, value_35, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_38)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = False
def fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, local_t2p_l11825_16d43dc705_0, local_t2p_l11826_69de6043b1_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c"
    global _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c, unit_232313f05355, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = True
    with state._heap.frame(state, (local_t2p_l11825_16d43dc705_0, local_t2p_l11826_69de6043b1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11825_16d43dc705_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11827_5af7c70e72_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l11827_5af7c70e72_5
                            value_8 = local_t2p_l11825_16d43dc705_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[9].get() if value_9._addressed & (1 << 9) else value_9._fields[9])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_7 < value_14
                            value_16 = value_15
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l11825_16d43dc705_0.get()
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[9].get() if value_18._addressed & (1 << 9) else value_18._fields[9])
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l11827_5af7c70e72_5
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l11826_69de6043b1_1.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_28, value_31)
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l11825_16d43dc705_0.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[9].get() if value_34._addressed & (1 << 9) else value_34._fields[9])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l11827_5af7c70e72_5
                                        value_38 = value_37
                                        if math.isnan(value_38):
                                            value_38 = 0
                                        elif math.isinf(value_38):
                                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                        else:
                                            value_38 = int(value_38)
                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                        if value_39 < 0 or value_39 >= len(value_36.cells):
                                            raise PortableFault(1, None)
                                        value_40 = value_36.cells[value_39].get()
                                        _roots.operands[0].append(value_40)
                                        return value_40
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_41 = local_t2p_l11827_5af7c70e72_5
                                value_42 = value_41 + 1.0
                                local_t2p_l11827_5af7c70e72_5 = value_42
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_43 = _Cell("Illegal invocation: Function must be called on an object of type Protocol")
                _roots.operands[-1].append(value_43)
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_43)
                _roots.operands[-1].append(value_44)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = _Vector([], 0)
                                local_t2p_l11828_a7cd07409f_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l11828_a7cd07409f_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_45, value_49))
                        local_t2p_l11829_41fe2a97b8_50 = _roots.bind(_Cell(value_50))
                    value_52 = _roots.keep(local_t2p_l11829_41fe2a97b8_50)
                    value_53 = _roots.keep(value_52)
                _roots.operands[0].append(value_53)
                return value_53
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, local_t2p_l11830_c28a3470c7_0, local_t2p_l11831_ed913845dc_1, local_t2p_l11832_d134f4ff3a_2) -> float:
    "Generated function: fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5"
    with state._heap.frame(state, (local_t2p_l11830_c28a3470c7_0, local_t2p_l11831_ed913845dc_1, local_t2p_l11832_d134f4ff3a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11833_4c5a570bd7_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l11833_4c5a570bd7_3
                            value_6 = local_t2p_l11830_c28a3470c7_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l11830_c28a3470c7_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l11833_4c5a570bd7_3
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
                                    local_t2p_l11834_7624d3993c_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l11834_7624d3993c_22.get()
                                    _roots.operands[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    value_27 = local_t2p_l11831_ed913845dc_1.get()
                                    value_28 = value_26 == value_27
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l11834_7624d3993c_22.get()
                                        _roots.operands[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _roots.operands[-1].append(value_31)
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        value_33 = local_t2p_l11832_d134f4ff3a_2.get()
                                        value_34 = value_32 == value_33
                                        value_29 = value_34
                                    if value_29:
                                        def value_35():
                                            nonlocal local_t2p_l11833_4c5a570bd7_3
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l11833_4c5a570bd7_3
                                                raise _Return(value_36)
                                        value_35()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l11833_4c5a570bd7_3
                                value_38 = value_37 + 1.0
                                local_t2p_l11833_4c5a570bd7_3 = value_38
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_39 = -(1.0)
                return value_39
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = False
def fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, local_t2p_l11835_2259c0cb25_0, local_t2p_l11836_82a8b62c62_1, local_t2p_l11837_fd74c3e8a6_2, local_t2p_l11838_a06cf1275e_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b"
    global _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b, unit_51fda80c043a, unit_6ec0dbd18efc, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = True
    with state._heap.frame(state, (local_t2p_l11835_2259c0cb25_0, local_t2p_l11836_82a8b62c62_1, local_t2p_l11837_fd74c3e8a6_2, local_t2p_l11838_a06cf1275e_3,)) as _roots:
        try:
            try:
                value_5 = local_t2p_l11836_82a8b62c62_1.get()
                value_6 = value_5 == "registerProtocol"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l11836_82a8b62c62_1.get()
                    value_9 = value_8 == "interceptProtocol"
                    value_7 = value_9
                local_t2p_l11839_28bb95638c_9 = value_7
            finally:
                _roots.heap.poll()
            try:
                value_11 = local_t2p_l11836_82a8b62c62_1.get()
                value_12 = value_11 == "unregisterProtocol"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l11836_82a8b62c62_1.get()
                    value_15 = value_14 == "uninterceptProtocol"
                    value_13 = value_15
                local_t2p_l11840_47cee122d0_15 = value_13
            finally:
                _roots.heap.poll()
            try:
                value_17 = local_t2p_l11836_82a8b62c62_1.get()
                value_18 = value_17 == "isProtocolRegistered"
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l11836_82a8b62c62_1.get()
                    value_21 = value_20 == "isProtocolIntercepted"
                    value_19 = value_21
                local_t2p_l11841_0c78d68a6c_21 = value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_23 = local_t2p_l11839_28bb95638c_9
                value_24 = _roots.keep(not (value_23))
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l11840_47cee122d0_15
                    value_27 = _roots.keep(not (value_26))
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l11841_0c78d68a6c_21
                    value_30 = _roots.keep(not (value_29))
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l11836_82a8b62c62_1.get()
                    value_33 = value_32 != "getSource"
                    value_31 = value_33
                value_34 = value_31
                if value_31:
                    value_35 = local_t2p_l11836_82a8b62c62_1.get()
                    value_36 = value_35 != "unregisterSource"
                    value_34 = value_36
                if value_34:
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l11836_82a8b62c62_1.get()
                        value_38 = "t2p: Electron protocol." + value_37
                        value_39 = value_38 + " needs its source/native protocol"
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_40)
                        _roots.operands[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_42)
                local_t2p_l11842_22c7f314b9_42 = _roots.bind(_Cell(value_42))
            with _roots.heap.statement_context:
                value_44 = local_t2p_l11839_28bb95638c_9
                if value_44:
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l11838_a06cf1275e_3.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(1.0)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_46, value_47)
                        _roots.operands[-1].append(value_48)
                        local_t2p_l11842_22c7f314b9_42.value = _storage._store_37f69ecb266d05(local_t2p_l11842_22c7f314b9_42.value, value_48)
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l11842_22c7f314b9_42.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_51)
                        value_53 = _roots.keep(not (value_52))
                        if value_53:
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l11842_22c7f314b9_42.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                                value_56 = value_55 == 4
                                if value_56:
                                    value_58 = local_t2p_l11842_22c7f314b9_42.get()
                                    _roots.operands[-1].append(value_58)
                                    if value_58.tag != 4:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    value_57 = value_59
                                else:
                                    value_60 = local_t2p_l11842_22c7f314b9_42.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                                    value_62 = value_61 == 0
                                    if value_62:
                                        value_63 = "undefined"
                                    else:
                                        value_64 = local_t2p_l11842_22c7f314b9_42.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                                        value_66 = value_65 == 1
                                        if value_66:
                                            value_67 = "null"
                                        else:
                                            value_67 = ""
                                        value_63 = value_67
                                    value_57 = value_63
                                value_68 = "Error processing argument at index 1, conversion failure from " + value_57
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_69)
                                _roots.operands[-1].append(value_70)
                                _roots.operands[0].append(value_70)
                                return value_70
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_71 = local_t2p_l11838_a06cf1275e_3.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(0.0)
                _roots.operands[-1].append(value_73)
                value_74 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_72, value_73)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(False)
                _roots.operands[-1].append(value_76)
                value_77 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_75, value_76)
                local_t2p_l11843_93db04bbcf_77 = value_77
            with _roots.heap.statement_context:
                value_79 = local_t2p_l11835_2259c0cb25_0.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l11837_fd74c3e8a6_2.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_80, value_83)
                _roots.operands[-1].append(value_84)
                local_t2p_l11844_9ae4144841_84 = _roots.bind(_Cell(value_84))
            try:
                value_86 = local_t2p_l11836_82a8b62c62_1.get()
                value_87 = value_86 == "interceptProtocol"
                value_88 = value_87
                if not value_87:
                    value_89 = local_t2p_l11836_82a8b62c62_1.get()
                    value_90 = value_89 == "isProtocolIntercepted"
                    value_88 = value_90
                value_91 = value_88
                if not value_88:
                    value_92 = local_t2p_l11836_82a8b62c62_1.get()
                    value_93 = value_92 == "uninterceptProtocol"
                    value_91 = value_93
                local_t2p_l11845_c55f87bf67_93 = value_91
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_95 = local_t2p_l11844_9ae4144841_84.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l11843_93db04bbcf_77
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l11845_c55f87bf67_93
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_96, value_98, value_100)
                local_t2p_l11846_8b78b78a6f_101 = value_101
            with _roots.heap.statement_context:
                value_103 = local_t2p_l11836_82a8b62c62_1.get()
                value_104 = value_103 == "getSource"
                if value_104:
                    with _roots.heap.statement_context:
                        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                else:
                    pass
            with _roots.heap.statement_context:
                value_106 = local_t2p_l11836_82a8b62c62_1.get()
                value_107 = value_106 == "unregisterSource"
                if value_107:
                    with _roots.heap.statement_context:
                        value_108 = _Cell(False)
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_108)
                        _roots.operands[-1].append(value_109)
                        _roots.operands[0].append(value_109)
                        return value_109
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l11841_0c78d68a6c_21
                if value_110:
                    with _roots.heap.statement_context:
                        value_111 = local_t2p_l11846_8b78b78a6f_101
                        value_112 = value_111 >= 0.0
                        value_113 = _Cell(value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_113)
                        _roots.operands[-1].append(value_114)
                        _roots.operands[0].append(value_114)
                        return value_114
                else:
                    pass
            with _roots.heap.statement_context:
                value_115 = local_t2p_l11839_28bb95638c_9
                if value_115:
                    with _roots.heap.statement_context:
                        value_116 = local_t2p_l11846_8b78b78a6f_101
                        value_117 = value_116 >= 0.0
                        if value_117:
                            with _roots.heap.statement_context:
                                value_118 = _Cell(False)
                                _roots.operands[-1].append(value_118)
                                value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_118)
                                _roots.operands[-1].append(value_119)
                                _roots.operands[0].append(value_119)
                                return value_119
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_120 = local_t2p_l11844_9ae4144841_84.get()
                        _roots.operands[-1].append(value_120)
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        _roots.operands[-1].append(value_121)
                        value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                        _roots.operands[-1].append(value_122)
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.get()
                        _roots.operands[-1].append(value_123)
                        with _roots.heap.scope_context:
                            try:
                                value_124 = local_t2p_l11843_93db04bbcf_77
                                value_125 = local_t2p_l11845_c55f87bf67_93
                                value_126 = local_t2p_l11842_22c7f314b9_42.get()
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                value_128 = Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(value_124, value_125, value_127)
                                local_t2p_l11847_a35d2c698e_128 = _roots.bind(_Cell(value_128))
                            finally:
                                _roots.heap.poll()
                            value_130 = _roots.keep(local_t2p_l11847_a35d2c698e_128)
                            value_131 = _roots.keep(value_130)
                        value_132 = _roots.keep(value_123.capacity)
                        try:
                            value_123.cells.append(_Cell(value_131))
                            value_133 = _roots.keep(len(value_123.cells))
                            value_123.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                            if value_123.capacity != value_132:
                                value_123.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    with _roots.heap.statement_context:
                        value_134 = _Cell(True)
                        _roots.operands[-1].append(value_134)
                        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_134)
                        _roots.operands[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l11846_8b78b78a6f_101
                value_137 = value_136 < 0.0
                if value_137:
                    with _roots.heap.statement_context:
                        value_138 = _Cell(False)
                        _roots.operands[-1].append(value_138)
                        value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_138)
                        _roots.operands[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_140 = _Vector([], 0)
                        local_t2p_l11848_b897daf117_140 = _roots.bind(_Cell(value_140))
                    finally:
                        _roots.heap.poll()
                    value_142 = _roots.keep(local_t2p_l11848_b897daf117_140)
                    value_143 = _roots.keep(value_142)
                local_t2p_l11849_1542368072_143 = _roots.bind(_Cell(value_143))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11850_2ca9b359b7_144 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_146 = local_t2p_l11850_2ca9b359b7_144
                            value_147 = local_t2p_l11844_9ae4144841_84.get()
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147.get()
                            value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_151 = len(value_150.cells)
                            value_152 = int(value_151) & ((1 << 64) - 1)
                            value_153 = float(value_152)
                            value_154 = value_146 < value_153
                            value_155 = value_154
                        finally:
                            _roots.heap.poll()
                        if not value_155:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_156 = local_t2p_l11850_2ca9b359b7_144
                                value_157 = local_t2p_l11846_8b78b78a6f_101
                                value_158 = value_156 != value_157
                                if value_158:
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l11849_1542368072_143.get()
                                        _roots.operands[-1].append(value_159)
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159.get()
                                        _roots.operands[-1].append(value_160)
                                        value_161 = local_t2p_l11844_9ae4144841_84.get()
                                        _roots.operands[-1].append(value_161)
                                        if value_161 is None:
                                            raise PortableFault(1, None)
                                        value_162 = value_161.get()
                                        _roots.operands[-1].append(value_162)
                                        value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                                        _roots.operands[-1].append(value_163)
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        _roots.operands[-1].append(value_164)
                                        value_165 = local_t2p_l11850_2ca9b359b7_144
                                        value_166 = _roots.keep(value_165)
                                        if math.isnan(value_166):
                                            value_166 = 0
                                        elif math.isinf(value_166):
                                            value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                        else:
                                            value_166 = int(value_166)
                                        value_167 = int(value_166) & ((1 << 64) - 1)
                                        if value_167 < 0 or value_167 >= len(value_164.cells):
                                            raise PortableFault(1, None)
                                        value_168 = value_164.cells[value_167].get()
                                        _roots.operands[-1].append(value_168)
                                        value_169 = _roots.keep(value_160.capacity)
                                        try:
                                            value_160.cells.append(_Cell(value_168))
                                            value_170 = _roots.keep(len(value_160.cells))
                                            value_160.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                                            if value_160.capacity != value_169:
                                                value_160.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_171 = local_t2p_l11850_2ca9b359b7_144
                                value_172 = value_171 + 1.0
                                local_t2p_l11850_2ca9b359b7_144 = value_172
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_173 = None
                try:
                    value_175 = local_t2p_l11844_9ae4144841_84.get()
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175.get()
                    value_174 = value_176
                except PortableFault as value_177:
                    value_173 = value_177
                    value_174 = None
                value_178 = local_t2p_l11849_1542368072_143.get()
                if value_173 is not None:
                    raise value_173
                value_174._cell(1).value = value_178
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_179 = _Cell(True)
                _roots.operands[-1].append(value_179)
                value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_179)
                _roots.operands[-1].append(value_180)
                _roots.operands[0].append(value_180)
                return value_180
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = False
def fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, local_t2p_l11851_7a647a88e0_0, local_t2p_l11852_9034705657_1, local_t2p_l11853_2cad2db588_2, local_t2p_l11854_021ff784ab_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2"
    global _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = True
    with state._heap.frame(state, (local_t2p_l11851_7a647a88e0_0, local_t2p_l11852_9034705657_1, local_t2p_l11853_2cad2db588_2, local_t2p_l11854_021ff784ab_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11851_7a647a88e0_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11852_9034705657_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l11855_fe588bbd2a_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l11855_fe588bbd2a_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("call")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l11856_1c4d916d2a_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l11856_1c4d916d2a_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l11855_fe588bbd2a_10.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = local_t2p_l11851_7a647a88e0_0.get()
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l11853_2cad2db588_2.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_26, value_29], 2)
                        local_t2p_l11857_908c3fc4d6_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l11857_908c3fc4d6_30)
                    value_33 = _roots.keep(value_32)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l11854_021ff784ab_3.get()
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(True)
                _roots.operands[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_20, value_23, value_34, value_36, value_37)
                _roots.operands[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = False
def fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, local_t2p_l11858_8ab75dfc13_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_resultError__66579973cf"
    global _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = True
    with state._heap.frame(state, (local_t2p_l11858_8ab75dfc13_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l11859_07e76abb94_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11859_07e76abb94_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("error")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11858_8ab75dfc13_0.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_6, value_7, value_11)
            try:
                value_13 = local_t2p_l11859_07e76abb94_2.get()
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = False
def fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, local_t2p_l11860_9db8fcbb00_0, local_t2p_l11861_c5c6468590_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723"
    global _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = True
    with state._heap.frame(state, (local_t2p_l11860_9db8fcbb00_0, local_t2p_l11861_c5c6468590_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Protocol.handler")
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l11860_9db8fcbb00_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11861_c5c6468590_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_9(value_11, value_14)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222), (state, capture0, capture1,))
                value_15 = _roots.keep(value_9(value_5, value_8))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_3, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l11862_2dab1c7c75_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11862_2dab1c7c75_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 == 6
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _roots.keep(None)
                        try:
                            value_24 = local_t2p_l11862_2dab1c7c75_17.get()
                            _roots.operands[-1].append(value_24)
                            if value_24.tag != 6:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            _roots.operands[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _roots.operands[-1].append(value_26)
                            value_23 = value_26
                        except PortableFault as value_27:
                            value_22 = value_27
                            value_23 = None
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_78bad04333(state)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("prototype")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                        _roots.operands[-1].append(value_31)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(0).value = _storage._store_37f69ecb266d05(value_23._cell(0).value, value_31)
                else:
                    pass
            try:
                value_32 = local_t2p_l11862_2dab1c7c75_17.get()
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = False
def fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, local_t2p_l11863_6811891736_0, local_t2p_l11864_a00b655ee3_1, local_t2p_l11865_de247496de_2, local_t2p_l11866_aea5511f25_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9"
    global _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = True
    with state._heap.frame(state, (local_t2p_l11863_6811891736_0, local_t2p_l11864_a00b655ee3_1, local_t2p_l11865_de247496de_2, local_t2p_l11866_aea5511f25_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11863_6811891736_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l11866_aea5511f25_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l11867_26611e205b_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l11867_26611e205b_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, value_15)
                local_t2p_l11868_3733262958_16 = value_16
            with _roots.heap.statement_context:
                value_18 = local_t2p_l11864_a00b655ee3_1.get()
                value_19 = value_18 == "handle"
                if value_19:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l11865_de247496de_2.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = local_t2p_l11868_3733262958_16
                            if value_23:
                                value_24 = "interceptProtocol"
                            else:
                                value_24 = "registerProtocol"
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_25)
                            _roots.operands[-1].append(value_26)
                            local_t2p_l11869_881735ef23_26 = _roots.bind(_Cell(value_26))
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l11869_881735ef23_26.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell("call")
                            _roots.operands[-1].append(value_31)
                            value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                            _roots.operands[-1].append(value_32)
                            local_t2p_l11870_a2ee4cfb30_32 = _roots.bind(_Cell(value_32))
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l11863_6811891736_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = local_t2p_l11866_aea5511f25_3.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(1.0)
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, value_35, value_40)
                            _roots.operands[-1].append(value_41)
                            local_t2p_l11871_4e5845c15a_41 = _roots.bind(_Cell(value_41))
                        with _roots.heap.statement_context:
                            value_43 = local_t2p_l11870_a2ee4cfb30_32.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l11869_881735ef23_26.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l11865_de247496de_2.get()
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    value_51 = _Cell(value_50)
                                    value_52 = local_t2p_l11867_26611e205b_11.get()
                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                    value_54 = _Cell(value_53)
                                    value_55 = local_t2p_l11871_4e5845c15a_41.get()
                                    value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                    value_57 = _Cell(value_56)
                                    value_58 = _Vector([value_51, value_54, value_57], 3)
                                    local_t2p_l11872_63fcc6ba71_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    _roots.heap.poll()
                                value_60 = _roots.keep(local_t2p_l11872_63fcc6ba71_58)
                                value_61 = _roots.keep(value_60)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(True)
                            _roots.operands[-1].append(value_64)
                            value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_45, value_48, value_62, value_63, value_64)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_66)
                            value_68 = _roots.keep(not (value_67))
                            if value_68:
                                with _roots.heap.statement_context:
                                    value_69 = local_t2p_l11867_26611e205b_11.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_71)
                                    value_73 = "Failed to register protocol: " + value_72
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_74)
                                    _roots.operands[-1].append(value_75)
                                    _roots.operands[0].append(value_75)
                                    return value_75
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_76 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_76)
                            _roots.operands[0].append(value_76)
                            return value_76
                else:
                    pass
            with _roots.heap.statement_context:
                value_77 = local_t2p_l11864_a00b655ee3_1.get()
                value_78 = value_77 == "unhandle"
                if value_78:
                    with _roots.heap.statement_context:
                        value_79 = local_t2p_l11865_de247496de_2.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = local_t2p_l11868_3733262958_16
                        if value_82:
                            value_83 = "uninterceptProtocol"
                        else:
                            value_83 = "unregisterProtocol"
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = local_t2p_l11867_26611e205b_11.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                        _roots.operands[-1].append(value_88)
                        value_89 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_81, value_84, value_87, value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_90)
                        value_92 = _roots.keep(not (value_91))
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l11865_de247496de_2.get()
                            _roots.operands[-1].append(value_94)
                            value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("unregisterSource")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l11865_de247496de_2.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _roots.operands[-1].append(value_102)
                            with _roots.heap.scope_context:
                                try:
                                    value_103 = local_t2p_l11867_26611e205b_11.get()
                                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                    value_105 = _Cell(value_104)
                                    value_106 = _Vector([value_105], 1)
                                    local_t2p_l11873_9b854b9bf7_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    _roots.heap.poll()
                                value_108 = _roots.keep(local_t2p_l11873_9b854b9bf7_106)
                                value_109 = _roots.keep(value_108)
                            value_110 = _Cell(value_109)
                            _roots.operands[-1].append(value_110)
                            value_111 = _Cell("this.unregisterSource")
                            _roots.operands[-1].append(value_111)
                            value_112 = _Cell(True)
                            _roots.operands[-1].append(value_112)
                            value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_99, value_102, value_110, value_111, value_112)
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_114)
                            value_116 = _roots.keep(not (value_115))
                            value_93 = value_116
                        if value_93:
                            with _roots.heap.statement_context:
                                value_117 = local_t2p_l11867_26611e205b_11.get()
                                _roots.operands[-1].append(value_117)
                                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                _roots.operands[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _roots.operands[-1].append(value_119)
                                value_120 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_119)
                                value_121 = "Failed to unhandle protocol: " + value_120
                                value_122 = _Cell(value_121)
                                _roots.operands[-1].append(value_122)
                                value_123 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_122)
                                _roots.operands[-1].append(value_123)
                                _roots.operands[0].append(value_123)
                                return value_123
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_124)
                        _roots.operands[0].append(value_124)
                        return value_124
                else:
                    pass
            with _roots.heap.statement_context:
                value_125 = local_t2p_l11865_de247496de_2.get()
                _roots.operands[-1].append(value_125)
                value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = local_t2p_l11868_3733262958_16
                if value_128:
                    value_129 = "isProtocolIntercepted"
                else:
                    value_129 = "isProtocolRegistered"
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = local_t2p_l11867_26611e205b_11.get()
                _roots.operands[-1].append(value_131)
                value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                _roots.operands[-1].append(value_134)
                value_135 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_127, value_130, value_133, value_134)
                _roots.operands[-1].append(value_135)
                local_t2p_l11874_44e0b496eb_135 = _roots.bind(_Cell(value_135))
            with _roots.heap.statement_context:
                value_137 = local_t2p_l11874_44e0b496eb_135.get()
                _roots.operands[-1].append(value_137)
                value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_139)
                if value_140:
                    value_142 = local_t2p_l11874_44e0b496eb_135.get()
                    _roots.operands[-1].append(value_142)
                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                    _roots.operands[-1].append(value_143)
                    value_141 = value_143
                else:
                    value_144 = local_t2p_l11865_de247496de_2.get()
                    _roots.operands[-1].append(value_144)
                    value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                    _roots.operands[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _roots.operands[-1].append(value_146)
                    value_147 = _Cell("getSource")
                    _roots.operands[-1].append(value_147)
                    value_148 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_146, value_147)
                    _roots.operands[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _roots.operands[-1].append(value_149)
                    value_150 = local_t2p_l11865_de247496de_2.get()
                    _roots.operands[-1].append(value_150)
                    value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                    _roots.operands[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _roots.operands[-1].append(value_152)
                    with _roots.heap.scope_context:
                        try:
                            value_153 = local_t2p_l11867_26611e205b_11.get()
                            value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                            value_155 = _Cell(value_154)
                            value_156 = _Vector([value_155], 1)
                            local_t2p_l11875_e94853f45c_156 = _roots.bind(_Cell(value_156))
                        finally:
                            _roots.heap.poll()
                        value_158 = _roots.keep(local_t2p_l11875_e94853f45c_156)
                        value_159 = _roots.keep(value_158)
                    value_160 = _Cell(value_159)
                    _roots.operands[-1].append(value_160)
                    value_161 = _Cell("this.getSource")
                    _roots.operands[-1].append(value_161)
                    value_162 = _Cell(True)
                    _roots.operands[-1].append(value_162)
                    value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_149, value_152, value_160, value_161, value_162)
                    _roots.operands[-1].append(value_163)
                    value_164 = _Cell(value_163)
                    _roots.operands[-1].append(value_164)
                    value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_165)
                    value_166 = _Cell(value_165)
                    _roots.operands[-1].append(value_166)
                    value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_164, value_166)
                    value_168 = _roots.keep(not (value_167))
                    value_169 = _Cell(value_168)
                    _roots.operands[-1].append(value_169)
                    value_170 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_169)
                    _roots.operands[-1].append(value_170)
                    value_141 = value_170
                _roots.operands[0].append(value_141)
                return value_141
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = False
def fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, local_t2p_l11876_ebf669575d_0, local_t2p_l11877_a83d817c4c_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a"
    global _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a, unit_1827dcb0993c, unit_6ec0dbd18efc, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = True
    with state._heap.frame(state, (local_t2p_l11876_ebf669575d_0, local_t2p_l11877_a83d817c4c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l11878_b4a94c6f4d_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11879_0d51de9a2f_4 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l11879_0d51de9a2f_4
                            value_7 = local_t2p_l11878_b4a94c6f4d_3.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l11878_b4a94c6f4d_3.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = local_t2p_l11879_0d51de9a2f_4
                                value_17 = _roots.keep(value_16)
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l11876_ebf669575d_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l11878_b4a94c6f4d_3.get()
                                        _roots.operands[-1].append(value_24)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _roots.operands[-1].append(value_25)
                                        value_26 = local_t2p_l11879_0d51de9a2f_4
                                        value_27 = _roots.keep(value_26)
                                        if math.isnan(value_27):
                                            value_27 = 0
                                        elif math.isinf(value_27):
                                            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                        else:
                                            value_27 = int(value_27)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        if value_28 < 0 or value_28 >= len(value_25.cells):
                                            raise PortableFault(1, None)
                                        value_29 = value_25.cells[value_28].get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = local_t2p_l11877_a83d817c4c_1.get()
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_30, value_32)
                                        _roots.operands[-1].append(value_33)
                                        _roots.operands[0].append(value_33)
                                        return value_33
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l11879_0d51de9a2f_4
                                value_35 = value_34 + 1.0
                                local_t2p_l11879_0d51de9a2f_4 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_36 = local_t2p_l11876_ebf669575d_0.get()
                value_37 = "t2p: protocol native metadata absent: " + value_36
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, local_t2p_l11880_598818fdf9_0, local_t2p_l11881_85dd90746a_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b, unit_1827dcb0993c, unit_232313f05355, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d0555a11aee2, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = True
    with state._heap.frame(state, (local_t2p_l11880_598818fdf9_0, local_t2p_l11881_85dd90746a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l11882_66b9181915_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l11882_66b9181915_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_15, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l11883_1107dd76a9_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_22)
                local_t2p_l11884_940f274415_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l11883_1107dd76a9_20.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_26, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_30)
                _roots.operands[-1].append(value_31)
                local_t2p_l11885_db230eb6c7_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l11884_940f274415_22.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l11885_db230eb6c7_31.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l11883_1107dd76a9_20.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l11881_85dd90746a_1.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l11880_598818fdf9_0.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
                        _roots.operands[-1].append(value_43)
                        value_44 = local_t2p_l11881_85dd90746a_1.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_46)
                        _roots.operands[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = _Vector([], 0)
                                local_t2p_l11886_06e91e1f17_48 = _roots.bind(_Cell(value_48))
                            finally:
                                _roots.heap.poll()
                            value_50 = _roots.keep(local_t2p_l11886_06e91e1f17_48)
                            value_51 = _roots.keep(value_50)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l11885_db230eb6c7_31.get()
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                        _roots.operands[-1].append(value_53)
                                        def value_54():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_55 = _Vector([], 0)
                                                    local_t2p_l11887_7e8cb421d5_55 = _roots.bind(_Cell(value_55))
                                                finally:
                                                    _roots.heap.poll()
                                                value_57 = _roots.keep(local_t2p_l11887_7e8cb421d5_55)
                                                value_58 = _roots.keep(value_57)
                                            return value_58
                                        value_59 = _roots.keep(value_54())
                                        value_60 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_53, value_59))
                                        local_t2p_l11888_aa08aaba7d_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l11888_aa08aaba7d_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = _roots.keep(_Vector([value_64], 1))
                                local_t2p_l11889_a9a59b14e4_65 = _roots.bind(_Cell(value_65))
                            value_67 = _roots.keep(local_t2p_l11889_a9a59b14e4_65)
                            value_68 = _roots.keep(value_67)
                        value_69 = local_t2p_l11885_db230eb6c7_31.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        def value_72(capture0):
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, capture0)
                            def clone():
                                value_73 = capture0.get()
                                value_74 = _storage._copy_37f69ecb266d05(value_73, True)
                                value_75 = _Cell(value_74)
                                return value_72(value_75)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7), (state, capture0,))
                        value_76 = _roots.keep(value_72(value_71))
                        value_77 = _roots.keep(Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(value_34, value_36, value_38, value_39, value_41, value_42, value_43, value_47, value_51, value_68, value_76, True))
                        local_t2p_l11890_97e896a8f9_77 = _roots.bind(_Cell(value_77))
                    value_79 = _roots.keep(local_t2p_l11890_97e896a8f9_77)
                    value_80 = _roots.keep(value_79)
                local_t2p_l11891_2078342b98_80 = _roots.bind(_Cell(value_80))
            with _roots.heap.statement_context:
                value_82 = _roots.keep(None)
                try:
                    value_84 = local_t2p_l11891_2078342b98_80.get()
                    _roots.operands[-1].append(value_84)
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    _roots.operands[-1].append(value_85)
                    value_83 = value_85
                except PortableFault as value_86:
                    value_82 = value_86
                    value_83 = None
                value_87 = local_t2p_l11885_db230eb6c7_31.get()
                _roots.operands[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = local_t2p_l11891_2078342b98_80.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                def value_92(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, capture0, capture1)
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _storage._copy_37f69ecb266d05(value_93, True)
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        return value_92(value_95, value_97)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3), (state, capture0, capture1,))
                value_98 = _roots.keep(value_92(value_89, value_91))
                if value_82 is not None:
                    raise value_82
                value_83._cell(10).value = value_98
            with _roots.heap.statement_context:
                value_99 = local_t2p_l11885_db230eb6c7_31.get()
                _roots.operands[-1].append(value_99)
                value_100 = _storage._read_tag_37f69ecb266d05(value_99, _roots.operands[-1])
                value_101 = value_100 == 6
                if value_101:
                    try:
                        value_102 = None
                        try:
                            value_104 = local_t2p_l11885_db230eb6c7_31.get()
                            if value_104.tag != 6:
                                raise PortableFault(1, None)
                            value_105 = value_104._read(0)
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            value_103 = value_106
                        except PortableFault as value_107:
                            value_102 = value_107
                            value_103 = None
                        if value_102 is not None:
                            raise value_102
                        value_103._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = _Cell("Protocol.base.constructor")
                _roots.operands[-1].append(value_108)
                def value_109():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_109()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa), (state, ))
                value_110 = _roots.keep(value_109())
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_108, value_111)
                _roots.operands[-1].append(value_112)
                local_t2p_l11892_b6baaffac5_112 = _roots.bind(_Cell(value_112))
            with _roots.heap.statement_context:
                value_114 = local_t2p_l11882_66b9181915_11.get()
                _roots.operands[-1].append(value_114)
                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("constructor")
                _roots.operands[-1].append(value_117)
                value_118 = local_t2p_l11892_b6baaffac5_112.get()
                _roots.operands[-1].append(value_118)
                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(False)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(True)
                _roots.operands[-1].append(value_122)
                value_123 = _Cell(True)
                _roots.operands[-1].append(value_123)
                value_124 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_116, value_117, value_120, value_121, value_122, value_123)
            with _roots.heap.statement_context:
                value_125 = local_t2p_l11892_b6baaffac5_112.get()
                _roots.operands[-1].append(value_125)
                value_126 = _storage._read_tag_37f69ecb266d05(value_125, _roots.operands[-1])
                value_127 = value_126 == 6
                if value_127:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l11893_293d2d6344_127 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_129 = local_t2p_l11893_293d2d6344_127
                                    value_130 = local_t2p_l11892_b6baaffac5_112.get()
                                    if value_130.tag != 6:
                                        raise PortableFault(1, None)
                                    value_131 = value_130._read(0)
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    value_133 = (value_132._fields[3].get() if value_132._addressed & (1 << 3) else value_132._fields[3])
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    value_135 = len(value_134.cells)
                                    value_136 = int(value_135) & ((1 << 64) - 1)
                                    value_137 = float(value_136)
                                    value_138 = value_129 < value_137
                                    value_139 = value_138
                                finally:
                                    _roots.heap.poll()
                                if not value_139:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l11892_b6baaffac5_112.get()
                                            if value_140.tag != 6:
                                                raise PortableFault(1, None)
                                            value_141 = value_140._read(0)
                                            if value_141 is None:
                                                raise PortableFault(1, None)
                                            value_142 = value_141.get()
                                            value_143 = (value_142._fields[3].get() if value_142._addressed & (1 << 3) else value_142._fields[3])
                                            if value_143 is None:
                                                raise PortableFault(1, None)
                                            value_144 = value_143.get()
                                            value_145 = local_t2p_l11893_293d2d6344_127
                                            value_146 = value_145
                                            if math.isnan(value_146):
                                                value_146 = 0
                                            elif math.isinf(value_146):
                                                value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                            else:
                                                value_146 = int(value_146)
                                            value_147 = int(value_146) & ((1 << 64) - 1)
                                            if value_147 < 0 or value_147 >= len(value_144.cells):
                                                raise PortableFault(1, None)
                                            value_148 = value_144.cells[value_147].get()
                                            local_t2p_l11894_5025f4963f_148 = _roots.bind(_Cell(value_148))
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_150 = local_t2p_l11894_5025f4963f_148.get()
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                                            value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                            local_t2p_l11895_4d3692c540_153 = _roots.bind(_Cell(value_153))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_155 = local_t2p_l11895_4d3692c540_153.get()
                                            _roots.operands[-1].append(value_155)
                                            value_156 = _storage._read_tag_37f69ecb266d05(value_155, _roots.operands[-1])
                                            value_157 = value_156 == 4
                                            value_158 = value_157
                                            if value_157:
                                                value_159 = local_t2p_l11895_4d3692c540_153.get()
                                                _roots.operands[-1].append(value_159)
                                                if value_159.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159._read(0)
                                                value_161 = value_160 == "prototype"
                                                value_158 = value_161
                                            if value_158:
                                                def value_162():
                                                    nonlocal local_t2p_l11893_293d2d6344_127
                                                    try:
                                                        value_163 = None
                                                        try:
                                                            value_165 = local_t2p_l11894_5025f4963f_148.get()
                                                            if value_165 is None:
                                                                raise PortableFault(1, None)
                                                            value_166 = value_165.get()
                                                            value_164 = value_166
                                                        except PortableFault as value_167:
                                                            value_163 = value_167
                                                            value_164 = None
                                                        if value_163 is not None:
                                                            raise value_163
                                                        value_164._cell(8).value = "native Protocol ancestor prototype needs its template protocol"
                                                    finally:
                                                        _roots.heap.poll()
                                                value_162()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_168 = local_t2p_l11893_293d2d6344_127
                                        value_169 = value_168 + 1.0
                                        local_t2p_l11893_293d2d6344_127 = value_169
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = _roots.keep(None)
                try:
                    value_172 = local_t2p_l11891_2078342b98_80.get()
                    _roots.operands[-1].append(value_172)
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172.get()
                    _roots.operands[-1].append(value_173)
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                value_175 = _Cell("Protocol")
                _roots.operands[-1].append(value_175)
                def value_176():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_176()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_175, value_178)
                _roots.operands[-1].append(value_179)
                if value_170 is not None:
                    raise value_170
                value_171._cell(3).value = _storage._store_37f69ecb266d05(value_171._cell(3).value, value_179)
            with _roots.heap.statement_context:
                value_180 = local_t2p_l11891_2078342b98_80.get()
                _roots.operands[-1].append(value_180)
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180.get()
                _roots.operands[-1].append(value_181)
                value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                _roots.operands[-1].append(value_182)
                value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = _Cell("prototype")
                _roots.operands[-1].append(value_185)
                value_186 = local_t2p_l11883_1107dd76a9_20.get()
                _roots.operands[-1].append(value_186)
                value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                _roots.operands[-1].append(value_187)
                value_188 = _Cell(value_187)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(False)
                _roots.operands[-1].append(value_189)
                value_190 = _Cell(True)
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(False)
                _roots.operands[-1].append(value_191)
                value_192 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_184, value_185, value_188, value_189, value_190, value_191)
            with _roots.heap.statement_context:
                value_193 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state)
                _roots.operands[-1].append(value_193)
                local_t2p_l11896_91aa571148_193 = _roots.bind(_Cell(value_193))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11897_6ffae17f7b_194 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_196 = local_t2p_l11897_6ffae17f7b_194
                            value_197 = local_t2p_l11896_91aa571148_193.get()
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197.get()
                            value_199 = len(value_198.cells)
                            value_200 = int(value_199) & ((1 << 64) - 1)
                            value_201 = float(value_200)
                            value_202 = value_196 < value_201
                            value_203 = value_202
                        finally:
                            _roots.heap.poll()
                        if not value_203:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_204 = local_t2p_l11896_91aa571148_193.get()
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    value_206 = local_t2p_l11897_6ffae17f7b_194
                                    value_207 = value_206
                                    if math.isnan(value_207):
                                        value_207 = 0
                                    elif math.isinf(value_207):
                                        value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                    else:
                                        value_207 = int(value_207)
                                    value_208 = int(value_207) & ((1 << 64) - 1)
                                    if value_208 < 0 or value_208 >= len(value_205.cells):
                                        raise PortableFault(1, None)
                                    value_209 = value_205.cells[value_208].get()
                                    local_t2p_l11898_78ae3b2afc_209 = _roots.bind(_Cell(value_209))
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_211 = local_t2p_l11898_78ae3b2afc_209.get()
                                    if value_211 is None:
                                        raise PortableFault(1, None)
                                    value_212 = value_211.get()
                                    value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                                    local_t2p_l11899_139335efdd_213 = value_213
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_215 = local_t2p_l11898_78ae3b2afc_209.get()
                                    _roots.operands[-1].append(value_215)
                                    if value_215 is None:
                                        raise PortableFault(1, None)
                                    value_216 = value_215.get()
                                    _roots.operands[-1].append(value_216)
                                    value_217 = (value_216._fields[0].get() if value_216._addressed & (1 << 0) else value_216._fields[0])
                                    value_218 = value_217 == "Protocol.prototype"
                                    if value_218:
                                        def value_219():
                                            nonlocal local_t2p_l11897_6ffae17f7b_194, local_t2p_l11899_139335efdd_213
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_220 = local_t2p_l11899_139335efdd_213
                                                    value_221 = value_220 == "constructor"
                                                    if value_221:
                                                        value_223 = local_t2p_l11891_2078342b98_80.get()
                                                        _roots.operands[-1].append(value_223)
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        _roots.operands[-1].append(value_224)
                                                        value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
                                                        _roots.operands[-1].append(value_225)
                                                        value_226 = _storage._copy_37f69ecb266d05(value_225, False)
                                                        _roots.operands[-1].append(value_226)
                                                        value_222 = value_226
                                                    else:
                                                        value_227 = local_t2p_l11899_139335efdd_213
                                                        value_228 = "Protocol.prototype." + value_227
                                                        value_229 = _Cell(value_228)
                                                        _roots.operands[-1].append(value_229)
                                                        value_230 = local_t2p_l11891_2078342b98_80.get()
                                                        _roots.operands[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _roots.operands[-1].append(value_231)
                                                        value_232 = local_t2p_l11899_139335efdd_213
                                                        value_233 = _Cell(value_232)
                                                        _roots.operands[-1].append(value_233)
                                                        def value_234(capture0, capture1):
                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_235 = capture0.get()
                                                                value_236 = _Cell(value_235)
                                                                value_237 = capture1.get()
                                                                value_238 = _Cell(value_237)
                                                                return value_234(value_236, value_238)
                                                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a), (state, capture0, capture1,))
                                                        value_239 = _roots.keep(value_234(value_231, value_233))
                                                        value_240 = _Cell(value_239)
                                                        _roots.operands[-1].append(value_240)
                                                        value_241 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_229, value_240)
                                                        _roots.operands[-1].append(value_241)
                                                        value_222 = value_241
                                                    local_t2p_l11900_56fec334d6_241 = _roots.bind(_Cell(value_222))
                                                with _roots.heap.statement_context:
                                                    value_243 = local_t2p_l11883_1107dd76a9_20.get()
                                                    _roots.operands[-1].append(value_243)
                                                    value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                                                    _roots.operands[-1].append(value_244)
                                                    value_245 = _Cell(value_244)
                                                    _roots.operands[-1].append(value_245)
                                                    value_246 = local_t2p_l11899_139335efdd_213
                                                    value_247 = _Cell(value_246)
                                                    _roots.operands[-1].append(value_247)
                                                    value_248 = local_t2p_l11900_56fec334d6_241.get()
                                                    _roots.operands[-1].append(value_248)
                                                    value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                                    _roots.operands[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _roots.operands[-1].append(value_250)
                                                    value_251 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_251)
                                                    if value_251 is None:
                                                        raise PortableFault(1, None)
                                                    value_252 = value_251.get()
                                                    _roots.operands[-1].append(value_252)
                                                    value_253 = (value_252._fields[2].get() if value_252._addressed & (1 << 2) else value_252._fields[2])
                                                    value_254 = _Cell(value_253)
                                                    _roots.operands[-1].append(value_254)
                                                    value_255 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_255)
                                                    if value_255 is None:
                                                        raise PortableFault(1, None)
                                                    value_256 = value_255.get()
                                                    _roots.operands[-1].append(value_256)
                                                    value_257 = (value_256._fields[4].get() if value_256._addressed & (1 << 4) else value_256._fields[4])
                                                    value_258 = _Cell(value_257)
                                                    _roots.operands[-1].append(value_258)
                                                    value_259 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_259)
                                                    if value_259 is None:
                                                        raise PortableFault(1, None)
                                                    value_260 = value_259.get()
                                                    _roots.operands[-1].append(value_260)
                                                    value_261 = (value_260._fields[3].get() if value_260._addressed & (1 << 3) else value_260._fields[3])
                                                    value_262 = _Cell(value_261)
                                                    _roots.operands[-1].append(value_262)
                                                    value_263 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_245, value_247, value_250, value_254, value_258, value_262)
                                        value_219()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_264 = local_t2p_l11898_78ae3b2afc_209.get()
                                    _roots.operands[-1].append(value_264)
                                    if value_264 is None:
                                        raise PortableFault(1, None)
                                    value_265 = value_264.get()
                                    _roots.operands[-1].append(value_265)
                                    value_266 = (value_265._fields[0].get() if value_265._addressed & (1 << 0) else value_265._fields[0])
                                    value_267 = value_266 == "protocol"
                                    if value_267:
                                        def value_268():
                                            nonlocal local_t2p_l11897_6ffae17f7b_194, local_t2p_l11899_139335efdd_213
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_269 = local_t2p_l11899_139335efdd_213
                                                    value_270 = "protocol." + value_269
                                                    value_271 = _Cell(value_270)
                                                    _roots.operands[-1].append(value_271)
                                                    value_272 = local_t2p_l11891_2078342b98_80.get()
                                                    _roots.operands[-1].append(value_272)
                                                    value_273 = _Cell(value_272)
                                                    _roots.operands[-1].append(value_273)
                                                    value_274 = local_t2p_l11899_139335efdd_213
                                                    value_275 = _Cell(value_274)
                                                    _roots.operands[-1].append(value_275)
                                                    def value_276(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_277 = capture0.get()
                                                            value_278 = _Cell(value_277)
                                                            value_279 = capture1.get()
                                                            value_280 = _Cell(value_279)
                                                            return value_276(value_278, value_280)
                                                        return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76), (state, capture0, capture1,))
                                                    value_281 = _roots.keep(value_276(value_273, value_275))
                                                    value_282 = _Cell(value_281)
                                                    _roots.operands[-1].append(value_282)
                                                    value_283 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_271, value_282)
                                                    _roots.operands[-1].append(value_283)
                                                    local_t2p_l11901_53b43e1cfb_283 = _roots.bind(_Cell(value_283))
                                                with _roots.heap.statement_context:
                                                    value_285 = local_t2p_l11884_940f274415_22.get()
                                                    _roots.operands[-1].append(value_285)
                                                    value_286 = _storage._copy_37f69ecb266d05(value_285, False)
                                                    _roots.operands[-1].append(value_286)
                                                    value_287 = _Cell(value_286)
                                                    _roots.operands[-1].append(value_287)
                                                    value_288 = local_t2p_l11899_139335efdd_213
                                                    value_289 = _Cell(value_288)
                                                    _roots.operands[-1].append(value_289)
                                                    value_290 = local_t2p_l11901_53b43e1cfb_283.get()
                                                    _roots.operands[-1].append(value_290)
                                                    value_291 = _storage._copy_37f69ecb266d05(value_290, False)
                                                    _roots.operands[-1].append(value_291)
                                                    value_292 = _Cell(value_291)
                                                    _roots.operands[-1].append(value_292)
                                                    value_293 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_293)
                                                    if value_293 is None:
                                                        raise PortableFault(1, None)
                                                    value_294 = value_293.get()
                                                    _roots.operands[-1].append(value_294)
                                                    value_295 = (value_294._fields[2].get() if value_294._addressed & (1 << 2) else value_294._fields[2])
                                                    value_296 = _Cell(value_295)
                                                    _roots.operands[-1].append(value_296)
                                                    value_297 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_297)
                                                    if value_297 is None:
                                                        raise PortableFault(1, None)
                                                    value_298 = value_297.get()
                                                    _roots.operands[-1].append(value_298)
                                                    value_299 = (value_298._fields[4].get() if value_298._addressed & (1 << 4) else value_298._fields[4])
                                                    value_300 = _Cell(value_299)
                                                    _roots.operands[-1].append(value_300)
                                                    value_301 = local_t2p_l11898_78ae3b2afc_209.get()
                                                    _roots.operands[-1].append(value_301)
                                                    if value_301 is None:
                                                        raise PortableFault(1, None)
                                                    value_302 = value_301.get()
                                                    _roots.operands[-1].append(value_302)
                                                    value_303 = (value_302._fields[3].get() if value_302._addressed & (1 << 3) else value_302._fields[3])
                                                    value_304 = _Cell(value_303)
                                                    _roots.operands[-1].append(value_304)
                                                    value_305 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_287, value_289, value_292, value_296, value_300, value_304)
                                        value_268()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_306 = local_t2p_l11897_6ffae17f7b_194
                                value_307 = value_306 + 1.0
                                local_t2p_l11897_6ffae17f7b_194 = value_307
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_308 = local_t2p_l11891_2078342b98_80.get()
                _roots.operands[0].append(value_308)
                return value_308
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6(state, local_t2p_l11902_0e031a991d_0, local_t2p_l11903_3bb7be77a5_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6"
    with state._heap.frame(state, (local_t2p_l11902_0e031a991d_0, local_t2p_l11903_3bb7be77a5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11902_0e031a991d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l11902_0e031a991d_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l11903_3bb7be77a5_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(6).value = value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c(state, local_t2p_l11904_d8373e2c78_0, local_t2p_l11905_dee1bda00a_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c"
    with state._heap.frame(state, (local_t2p_l11904_d8373e2c78_0, local_t2p_l11905_dee1bda00a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11904_d8373e2c78_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l11904_d8373e2c78_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l11905_dee1bda00a_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(7).value = value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217(state, local_t2p_l11906_1b7c702f10_0, local_t2p_l11907_fd28dd95db_1, local_t2p_l11908_3b9fda02fa_2, local_t2p_l11909_610b3e1425_3, local_t2p_l11910_dcca7aed71_4):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217"
    with state._heap.frame(state, (local_t2p_l11906_1b7c702f10_0, local_t2p_l11907_fd28dd95db_1, local_t2p_l11908_3b9fda02fa_2, local_t2p_l11909_610b3e1425_3, local_t2p_l11910_dcca7aed71_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11906_1b7c702f10_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11906_1b7c702f10_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l11907_fd28dd95db_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l11908_3b9fda02fa_2.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l11909_610b3e1425_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l11910_dcca7aed71_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, value_7, value_12, value_14, value_16, value_19, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, local_t2p_l11911_e7ab8f434a_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = True
    with state._heap.frame(state, (local_t2p_l11911_e7ab8f434a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11911_e7ab8f434a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11911_e7ab8f434a_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_9, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l11912_a7e10c5078_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l11912_a7e10c5078_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 6
                if value_18:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l11912_a7e10c5078_14.get()
                            if value_21.tag != 6:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_20 = value_23
                        except PortableFault as value_24:
                            value_19 = value_24
                            value_20 = None
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11911_e7ab8f434a_0.get()
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[9].get() if value_26._addressed & (1 << 9) else value_26._fields[9])
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l11912_a7e10c5078_14.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l11913_fdc5e1257a_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l11913_fdc5e1257a_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_30, value_34))
                        local_t2p_l11914_5164be2236_35 = _roots.bind(_Cell(value_35))
                    value_37 = _roots.keep(local_t2p_l11914_5164be2236_35)
                    value_38 = _roots.keep(value_37)
                value_39 = _roots.keep(value_28.capacity)
                try:
                    value_28.cells.append(_Cell(value_38))
                    value_40 = _roots.keep(len(value_28.cells))
                    value_28.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_28.capacity != value_39:
                        value_28.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_41 = local_t2p_l11912_a7e10c5078_14.get()
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, local_t2p_l11915_7d10cdb172_0, local_t2p_l11916_850623d321_1, local_t2p_l11917_ed0717a085_2, local_t2p_l11918_4fa955f2ea_3, local_t2p_l11919_0da79ae2e4_4, local_t2p_l11920_4bf224d202_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = True
    with state._heap.frame(state, (local_t2p_l11915_7d10cdb172_0, local_t2p_l11916_850623d321_1, local_t2p_l11917_ed0717a085_2, local_t2p_l11918_4fa955f2ea_3, local_t2p_l11919_0da79ae2e4_4, local_t2p_l11920_4bf224d202_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11915_7d10cdb172_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l11916_850623d321_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_8, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l11921_10174427df_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l11921_10174427df_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l11917_ed0717a085_2.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l11918_4fa955f2ea_3.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_15, value_17, value_19)
                local_t2p_l11922_4164f6fa6e_20 = value_20
            with _roots.heap.statement_context:
                value_22 = local_t2p_l11922_4164f6fa6e_20
                value_23 = value_22 < 0.0
                if value_23:
                    with _roots.heap.statement_context:
                        value_24 = _Cell("t2p: native protocol request has no selected handler")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            try:
                value_26 = local_t2p_l11921_10174427df_12.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = local_t2p_l11922_4164f6fa6e_20
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32].get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                local_t2p_l11923_e029c953b3_36 = _roots.bind(_Cell(value_36))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_38 = local_t2p_l11915_7d10cdb172_0.get()
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l11919_0da79ae2e4_4.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l11920_4bf224d202_5.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l11923_e029c953b3_36.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, capture0, capture1, capture2)
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_37f69ecb266d05(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _storage._copy_37f69ecb266d05(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _storage._copy_37f69ecb266d05(value_59, True)
                        value_61 = _Cell(value_60)
                        return value_52(value_55, value_58, value_61)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_52(value_45, value_48, value_51))
                if value_42 is None:
                    raise PortableFault(1, None)
                value_63 = value_42.invoke(value_62)
                _roots.operands[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, local_t2p_l11924_be01e00bdf_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0, unit_d0555a11aee2
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = True
    with state._heap.frame(state, (local_t2p_l11924_be01e00bdf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11924_be01e00bdf_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l11924_be01e00bdf_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(11).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l11924_be01e00bdf_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l11925_84f575e9ae_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l11925_84f575e9ae_18)
                    value_21 = _roots.keep(value_20)
                if value_13 is not None:
                    raise value_13
                value_14._cell(9).value = value_21
            with _roots.heap.statement_context:
                value_22 = _roots.keep(None)
                try:
                    value_24 = local_t2p_l11924_be01e00bdf_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                def value_27():
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1(state)
                    def clone():
                        return value_27()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1), (state, ))
                value_28 = _roots.keep(value_27())
                if value_22 is not None:
                    raise value_22
                value_23._cell(10).value = value_28
            try:
                value_29 = local_t2p_l11924_be01e00bdf_0.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                local_t2p_l11926_c3bb119db6_31 = _roots.bind(_Cell(value_31))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_33 = _roots.keep(None)
                try:
                    value_35 = local_t2p_l11924_be01e00bdf_0.get()
                    _roots.operands[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _roots.operands[-1].append(value_36)
                    value_34 = value_36
                except PortableFault as value_37:
                    value_33 = value_37
                    value_34 = None
                value_38 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
                _roots.operands[-1].append(value_38)
                if value_33 is not None:
                    raise value_33
                value_34._cell(6).value = value_38
            with _roots.heap.statement_context:
                value_39 = _roots.keep(None)
                try:
                    value_41 = local_t2p_l11924_be01e00bdf_0.get()
                    _roots.operands[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _roots.operands[-1].append(value_42)
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                value_44 = local_t2p_l11924_be01e00bdf_0.get()
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_48)
                _roots.operands[-1].append(value_49)
                if value_39 is not None:
                    raise value_39
                value_40._cell(7).value = value_49
            with _roots.heap.statement_context:
                value_50 = local_t2p_l11926_c3bb119db6_31.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, capture0)
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        return value_52(value_54)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6), (state, capture0,))
                value_55 = _roots.keep(value_52(value_51))
                _roots.operands[0].append(value_55)
                return value_55
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
                _roots.operands[-1].append(value_1)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, local_t2p_l11927_d97b58a674_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6"
    with state._heap.frame(state, (local_t2p_l11927_d97b58a674_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
                _roots.operands[-1].append(value_2)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, local_t2p_l11928_442f022170_0, local_t2p_l11929_d5b84faf25_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = True
    with state._heap.frame(state, (local_t2p_l11928_442f022170_0, local_t2p_l11929_d5b84faf25_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11928_442f022170_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l11929_d5b84faf25_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l11930_1c2b9a4969_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l11930_1c2b9a4969_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, local_t2p_l11931_a1a0b0769e_0, local_t2p_l11932_bfb89b91fe_1, local_t2p_l11933_54ee6f5453_2, local_t2p_l11934_9c529769cd_3, local_t2p_l11935_2123656f5a_4) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = True
    with state._heap.frame(state, (local_t2p_l11931_a1a0b0769e_0, local_t2p_l11932_bfb89b91fe_1, local_t2p_l11933_54ee6f5453_2, local_t2p_l11934_9c529769cd_3, local_t2p_l11935_2123656f5a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11931_a1a0b0769e_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[11].get() if value_7._addressed & (1 << 11) else value_7._fields[11])
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l11934_9c529769cd_3.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_11)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_12 = value_10.invoke(value_11)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_15 = local_t2p_l11931_a1a0b0769e_0.get()
                            _roots.operands[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
                            _roots.operands[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                            _roots.operands[-1].append(value_19)
                            value_20 = local_t2p_l11935_2123656f5a_4.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_22 = value_19.invoke(value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l11931_a1a0b0769e_0.get()
                            _roots.operands[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = (value_24._fields[11].get() if value_24._addressed & (1 << 11) else value_24._fields[11])
                            if value_25:
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l11933_54ee6f5453_2.get()
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _roots.operands[-1].append(value_30)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_31 = _roots.keep(-(9.0))
                                            value_32 = _Cell(value_31)
                                            _roots.operands[-1].append(value_32)
                                            value_33 = fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, value_32)
                                            _roots.operands[-1].append(value_33)
                                            value_34 = _Cell(value_33)
                                            _roots.operands[-1].append(value_34)
                                            value_35 = _roots.keep(_Vector([value_34], 1))
                                            local_t2p_l11936_619c072357_35 = _roots.bind(_Cell(value_35))
                                        value_37 = _roots.keep(local_t2p_l11936_619c072357_35)
                                        value_38 = _roots.keep(value_37)
                                    value_39 = _Cell(value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_28, value_30, value_39)
                                    _roots.operands[-1].append(value_40)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_41 = local_t2p_l11934_9c529769cd_3.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_42)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_43 = value_41.invoke(value_42)
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l11937_afa84865d3_43 = _roots.bind(_Cell(value_14.value))
                                with _roots.heap.statement_context:
                                    value_45 = local_t2p_l11932_bfb89b91fe_1.get()
                                    _roots.operands[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_52 = local_t2p_l11937_afa84865d3_43.get()
                                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                            value_54 = _Cell(value_53)
                                            value_55 = _Vector([value_54], 1)
                                            local_t2p_l11938_558ca85d00_55 = _roots.bind(_Cell(value_55))
                                        finally:
                                            _roots.heap.poll()
                                        value_57 = _roots.keep(local_t2p_l11938_558ca85d00_55)
                                        value_58 = _roots.keep(value_57)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_49, value_51, value_59)
                                    _roots.operands[-1].append(value_60)
                        else:
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, local_t2p_l11939_bd085f23ba_0, local_t2p_l11940_52dcc61a8e_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330"
    with state._heap.frame(state, (local_t2p_l11939_bd085f23ba_0, local_t2p_l11940_52dcc61a8e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11939_bd085f23ba_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                if value_5:
                    value_7 = local_t2p_l11939_bd085f23ba_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    _roots.operands[-1].append(value_11)
                    value_12 = local_t2p_l11940_52dcc61a8e_1.get()
                    _roots.operands[-1].append(value_12)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_13 = value_11.invoke(value_12)
                    _roots.operands[-1].append(value_13)
                    value_6 = value_13
                else:
                    value_14 = local_t2p_l11940_52dcc61a8e_1.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.invoke()
                    _roots.operands[-1].append(value_15)
                    value_6 = value_15
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, local_t2p_l11941_6c10e8cf8e_0, local_t2p_l11942_dd74b279a7_1, local_t2p_l11943_38a44db718_2, local_t2p_l11944_6de203a1eb_3, local_t2p_l11945_c17d9dff80_4, local_t2p_l11946_74989e31a2_5, local_t2p_l11947_dd18233a6a_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = True
    with state._heap.frame(state, (local_t2p_l11941_6c10e8cf8e_0, local_t2p_l11942_dd74b279a7_1, local_t2p_l11943_38a44db718_2, local_t2p_l11944_6de203a1eb_3, local_t2p_l11945_c17d9dff80_4, local_t2p_l11946_74989e31a2_5, local_t2p_l11947_dd18233a6a_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l11941_6c10e8cf8e_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l11943_38a44db718_2.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_14 = value_12.invoke(value_13)
                    with _roots.heap.statement_context:
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        raise _Return(value_15)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l11941_6c10e8cf8e_0.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l11945_c17d9dff80_4.get()
                                _roots.operands[-1].append(value_23)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_22.invoke(value_23)
                                _roots.operands[-1].append(value_24)
                                local_t2p_l11948_4ee867f7c3_24 = _roots.bind(_Cell(value_24))
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l11941_6c10e8cf8e_0.get()
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[11].get() if value_27._addressed & (1 << 11) else value_27._fields[11])
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_29 = local_t2p_l11942_dd74b279a7_1.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _roots.operands[-1].append(value_33)
                                        def value_34():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_35 = local_t2p_l11948_4ee867f7c3_24.get()
                                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                                    value_37 = _Cell(value_36)
                                                    value_38 = _Vector([value_37], 1)
                                                    local_t2p_l11949_0cd269c78a_38 = _roots.bind(_Cell(value_38))
                                                finally:
                                                    _roots.heap.poll()
                                                value_40 = _roots.keep(local_t2p_l11949_0cd269c78a_38)
                                                value_41 = _roots.keep(value_40)
                                            return value_41
                                        value_42 = _roots.keep(value_34())
                                        value_43 = _Cell(value_42)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_31, value_33, value_43)
                                        _roots.operands[-1].append(value_44)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l11943_38a44db718_2.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_46)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_45.invoke(value_46)
                    except _Thrown as value_17:
                        if value_17.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l11950_01078d5a9d_47 = _roots.bind(_Cell(value_17.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l11944_6de203a1eb_3.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = local_t2p_l11950_01078d5a9d_47.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                    _roots.operands[-1].append(value_51)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_49.invoke(value_51)
                        else:
                            raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            pass
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            with _roots.heap.statement_context:
                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_53)
                raise _Return(value_53)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, local_t2p_l11951_8849fbbbe9_0, local_t2p_l11952_5b78302819_1, local_t2p_l11953_f4350f8094_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = True
    with state._heap.frame(state, (local_t2p_l11951_8849fbbbe9_0, local_t2p_l11952_5b78302819_1, local_t2p_l11953_f4350f8094_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11951_8849fbbbe9_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l11953_f4350f8094_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
            with _roots.heap.statement_context:
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, local_t2p_l11954_4e5e8f0d5c_0, local_t2p_l11955_fcda6f158e_1, local_t2p_l11956_81de7b7498_2, local_t2p_l11957_d87472e3bb_3, local_t2p_l11958_e2bf4d8589_4, local_t2p_l11959_c5aa5c38fd_5, local_t2p_l11960_5120bebcc7_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = True
    with state._heap.frame(state, (local_t2p_l11954_4e5e8f0d5c_0, local_t2p_l11955_fcda6f158e_1, local_t2p_l11956_81de7b7498_2, local_t2p_l11957_d87472e3bb_3, local_t2p_l11958_e2bf4d8589_4, local_t2p_l11959_c5aa5c38fd_5, local_t2p_l11960_5120bebcc7_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l11954_4e5e8f0d5c_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l11956_81de7b7498_2.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_13)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_14 = value_12.invoke(value_13)
                    with _roots.heap.statement_context:
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        raise _Return(value_15)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l11954_4e5e8f0d5c_0.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l11960_5120bebcc7_6.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(0.0)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                                _roots.operands[-1].append(value_26)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_22.invoke(value_26)
                                _roots.operands[-1].append(value_27)
                                local_t2p_l11961_297751056e_27 = _roots.bind(_Cell(value_27))
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l11954_4e5e8f0d5c_0.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = (value_30._fields[11].get() if value_30._addressed & (1 << 11) else value_30._fields[11])
                                value_32 = _roots.keep(not (value_31))
                                if value_32:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l11956_81de7b7498_2.get()
                                        _roots.operands[-1].append(value_33)
                                        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_34)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_33.invoke(value_34)
                                    with _roots.heap.statement_context:
                                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_36)
                                        raise _Return(value_36)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l11961_297751056e_27.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                value_40 = value_39 == 0.0
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l11956_81de7b7498_2.get()
                                        _roots.operands[-1].append(value_41)
                                        value_42 = local_t2p_l11955_fcda6f158e_1.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _roots.operands[-1].append(value_46)
                                        def value_47():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_48 = local_t2p_l11961_297751056e_27.get()
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                                    value_52 = _Cell(value_51)
                                                    value_53 = _Vector([value_52], 1)
                                                    local_t2p_l11962_435540cd67_53 = _roots.bind(_Cell(value_53))
                                                finally:
                                                    _roots.heap.poll()
                                                value_55 = _roots.keep(local_t2p_l11962_435540cd67_53)
                                                value_56 = _roots.keep(value_55)
                                            return value_56
                                        value_57 = _roots.keep(value_47())
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_46, value_58)
                                        _roots.operands[-1].append(value_59)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_41.invoke(value_59)
                                    with _roots.heap.statement_context:
                                        value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_61)
                                        raise _Return(value_61)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l11961_297751056e_27.get()
                                _roots.operands[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                                value_65 = value_64 == 1.0
                                if value_65:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l11955_fcda6f158e_1.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _roots.operands[-1].append(value_70)
                                        def value_71():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_72 = local_t2p_l11961_297751056e_27.get()
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                    value_76 = _Cell(value_75)
                                                    value_77 = _Vector([value_76], 1)
                                                    local_t2p_l11963_5330601617_77 = _roots.bind(_Cell(value_77))
                                                finally:
                                                    _roots.heap.poll()
                                                value_79 = _roots.keep(local_t2p_l11963_5330601617_77)
                                                value_80 = _roots.keep(value_79)
                                            return value_80
                                        value_81 = _roots.keep(value_71())
                                        value_82 = _Cell(value_81)
                                        _roots.operands[-1].append(value_82)
                                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_68, value_70, value_82)
                                        _roots.operands[-1].append(value_83)
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l11956_81de7b7498_2.get()
                                        _roots.operands[-1].append(value_84)
                                        value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_85)
                                        if value_84 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_84.invoke(value_85)
                                    with _roots.heap.statement_context:
                                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_87)
                                        raise _Return(value_87)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_88 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_88)
                                local_t2p_l11964_72e893ee5a_88 = _roots.bind(_Cell(value_88))
                            with _roots.heap.statement_context:
                                value_90 = _roots.keep(None)
                                try:
                                    try:
                                        def value_92():
                                            with _roots.heap.statement_context:
                                                value_93 = local_t2p_l11964_72e893ee5a_88.get()
                                                _roots.operands[-1].append(value_93)
                                                if value_93 is None:
                                                    raise PortableFault(1, None)
                                                value_94 = value_93.get()
                                                _roots.operands[-1].append(value_94)
                                                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                _roots.operands[-1].append(value_95)
                                                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                                _roots.operands[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _roots.operands[-1].append(value_97)
                                                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                _roots.operands[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _roots.operands[-1].append(value_99)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l11954_4e5e8f0d5c_0.get()
                                                        _roots.operands[-1].append(value_100)
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        _roots.operands[-1].append(value_101)
                                                        value_102 = (value_101._fields[7].get() if value_101._addressed & (1 << 7) else value_101._fields[7])
                                                        _roots.operands[-1].append(value_102)
                                                        if value_102 is None:
                                                            raise PortableFault(1, None)
                                                        value_103 = value_102.get()
                                                        _roots.operands[-1].append(value_103)
                                                        value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                                        _roots.operands[-1].append(value_104)
                                                        value_105 = local_t2p_l11961_297751056e_27.get()
                                                        _roots.operands[-1].append(value_105)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_106 = value_104.invoke(value_105)
                                                        _roots.operands[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _roots.operands[-1].append(value_107)
                                                        value_108 = _roots.keep(_Vector([value_107], 1))
                                                        local_t2p_l11965_e094e10b98_108 = _roots.bind(_Cell(value_108))
                                                    value_110 = _roots.keep(local_t2p_l11965_e094e10b98_108)
                                                    value_111 = _roots.keep(value_110)
                                                value_112 = _Cell(value_111)
                                                _roots.operands[-1].append(value_112)
                                                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_97, value_99, value_112)
                                                _roots.operands[-1].append(value_113)
                                        value_92()
                                    except _Thrown as value_91:
                                        if value_91.type_key == "_exception_37f69ecb266d05":
                                            with _roots.heap.scope_context:
                                                local_t2p_l11966_a21bdec6ec_113 = _roots.bind(_Cell(value_91.value))
                                                with _roots.heap.statement_context:
                                                    value_115 = local_t2p_l11964_72e893ee5a_88.get()
                                                    _roots.operands[-1].append(value_115)
                                                    if value_115 is None:
                                                        raise PortableFault(1, None)
                                                    value_116 = value_115.get()
                                                    _roots.operands[-1].append(value_116)
                                                    value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                                                    _roots.operands[-1].append(value_117)
                                                    value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                    _roots.operands[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _roots.operands[-1].append(value_119)
                                                    value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                    _roots.operands[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _roots.operands[-1].append(value_121)
                                                    def value_122():
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_123 = local_t2p_l11966_a21bdec6ec_113.get()
                                                                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                                                value_125 = _Cell(value_124)
                                                                value_126 = _Vector([value_125], 1)
                                                                local_t2p_l11967_8a07314153_126 = _roots.bind(_Cell(value_126))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_128 = _roots.keep(local_t2p_l11967_8a07314153_126)
                                                            value_129 = _roots.keep(value_128)
                                                        return value_129
                                                    value_130 = _roots.keep(value_122())
                                                    value_131 = _Cell(value_130)
                                                    _roots.operands[-1].append(value_131)
                                                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_119, value_121, value_131)
                                                    _roots.operands[-1].append(value_132)
                                        else:
                                            raise
                                except BaseException as value_91:
                                    value_90 = value_91
                                if not isinstance(value_90, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_90):
                                            pass
                                    except BaseException as value_91:
                                        value_90 = value_91
                                if value_90 is not None:
                                    raise value_90
                            with _roots.heap.statement_context:
                                value_133 = local_t2p_l11964_72e893ee5a_88.get()
                                _roots.operands[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _roots.operands[-1].append(value_134)
                                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                                _roots.operands[-1].append(value_135)
                                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                _roots.operands[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _roots.operands[-1].append(value_137)
                                value_138 = _Cell("")
                                _roots.operands[-1].append(value_138)
                                value_139 = _Cell(1.0)
                                _roots.operands[-1].append(value_139)
                                value_140 = local_t2p_l11954_4e5e8f0d5c_0.get()
                                _roots.operands[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = local_t2p_l11955_fcda6f158e_1.get()
                                _roots.operands[-1].append(value_142)
                                value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                _roots.operands[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _roots.operands[-1].append(value_144)
                                value_145 = local_t2p_l11956_81de7b7498_2.get()
                                _roots.operands[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _roots.operands[-1].append(value_146)
                                value_147 = local_t2p_l11957_d87472e3bb_3.get()
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = local_t2p_l11961_297751056e_27.get()
                                _roots.operands[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _roots.operands[-1].append(value_150)
                                def value_151(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_152 = capture0.get()
                                        value_153 = _Cell(value_152)
                                        value_154 = capture1.get()
                                        value_155 = _storage._copy_37f69ecb266d05(value_154, True)
                                        value_156 = _Cell(value_155)
                                        value_157 = capture2.get()
                                        value_158 = value_157.clone() if value_157 is not None else None
                                        value_159 = _Cell(value_158)
                                        value_160 = capture3.get()
                                        value_161 = value_160.clone() if value_160 is not None else None
                                        value_162 = _Cell(value_161)
                                        value_163 = capture4.get()
                                        value_164 = _Cell(value_163)
                                        return value_151(value_153, value_156, value_159, value_162, value_164)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_165 = _roots.keep(value_151(value_141, value_144, value_146, value_148, value_150))
                                value_166 = _Cell(value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_138, value_139, value_166)
                                _roots.operands[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _roots.operands[-1].append(value_168)
                                value_169 = _Cell("")
                                _roots.operands[-1].append(value_169)
                                value_170 = _Cell(1.0)
                                _roots.operands[-1].append(value_170)
                                value_171 = local_t2p_l11957_d87472e3bb_3.get()
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _roots.operands[-1].append(value_172)
                                def value_173(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_174 = capture0.get()
                                        value_175 = value_174.clone() if value_174 is not None else None
                                        value_176 = _Cell(value_175)
                                        return value_173(value_176)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e), (state, capture0,))
                                value_177 = _roots.keep(value_173(value_172))
                                value_178 = _Cell(value_177)
                                _roots.operands[-1].append(value_178)
                                value_179 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_169, value_170, value_178)
                                _roots.operands[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _roots.operands[-1].append(value_180)
                                value_181 = local_t2p_l11958_e2bf4d8589_4.get()
                                _roots.operands[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _roots.operands[-1].append(value_182)
                                value_183 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3(state, value_137, value_168, value_180, value_182)
                    except _Thrown as value_17:
                        if value_17.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l11968_b6b440bf93_183 = _roots.bind(_Cell(value_17.value))
                                with _roots.heap.statement_context:
                                    value_185 = local_t2p_l11957_d87472e3bb_3.get()
                                    _roots.operands[-1].append(value_185)
                                    value_186 = local_t2p_l11968_b6b440bf93_183.get()
                                    _roots.operands[-1].append(value_186)
                                    value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                    _roots.operands[-1].append(value_187)
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_185.invoke(value_187)
                        else:
                            raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            pass
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            with _roots.heap.statement_context:
                value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_189)
                raise _Return(value_189)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, local_t2p_l11969_98c0aec36c_0, local_t2p_l11970_e8a252193d_1, local_t2p_l11971_034900ad9d_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = True
    with state._heap.frame(state, (local_t2p_l11969_98c0aec36c_0, local_t2p_l11970_e8a252193d_1, local_t2p_l11971_034900ad9d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11969_98c0aec36c_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l11971_034900ad9d_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
            with _roots.heap.statement_context:
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, local_t2p_l11972_bbffe97b9e_0, local_t2p_l11973_84bb04140d_1, local_t2p_l11974_b9a5466cdd_2, local_t2p_l11975_b37888a74a_3, local_t2p_l11976_8226e8ae8e_4, local_t2p_l11977_4f72c246d4_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = True
    with state._heap.frame(state, (local_t2p_l11972_bbffe97b9e_0, local_t2p_l11973_84bb04140d_1, local_t2p_l11974_b9a5466cdd_2, local_t2p_l11975_b37888a74a_3, local_t2p_l11976_8226e8ae8e_4, local_t2p_l11977_4f72c246d4_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_7)
                local_t2p_l11978_b41a500eb2_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l11977_4f72c246d4_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l11979_a1d52fb37b_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l11977_4f72c246d4_5.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(1.0)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l11980_3cd9fd8028_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11978_b41a500eb2_7.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        return value_21(value_23)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43), (state, capture0,))
                value_24 = _roots.keep(value_21(value_20))
                local_t2p_l11981_9f2023f6c3_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l11972_bbffe97b9e_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l11978_b41a500eb2_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l11980_3cd9fd8028_17.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l11981_9f2023f6c3_24.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_37f69ecb266d05(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = value_43.clone() if value_43 is not None else None
                        value_45 = _Cell(value_44)
                        return value_35(value_37, value_39, value_42, value_45)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9), (state, capture0, capture1, capture2, capture3,))
                value_46 = _roots.keep(value_35(value_27, value_29, value_32, value_34))
                local_t2p_l11982_77dad18a91_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l11972_bbffe97b9e_0.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        def value_50(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, capture0, _Cell(argument1))
                            def clone():
                                value_51 = capture0.get()
                                value_52 = _Cell(value_51)
                                return value_50(value_52)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330), (state, capture0,))
                        value_53 = _roots.keep(value_50(value_49))
                        value_54 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_53))
                        local_t2p_l11983_2e298fb5b6_54 = _roots.bind(_Cell(value_54))
                    value_56 = _roots.keep(local_t2p_l11983_2e298fb5b6_54)
                    value_57 = _roots.keep(value_56)
                local_t2p_l11984_4d5f05fa66_57 = _roots.bind(_Cell(value_57))
            with _roots.heap.statement_context:
                value_59 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_61 = local_t2p_l11972_bbffe97b9e_0.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_62)
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l11972_bbffe97b9e_0.get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = (value_65._fields[7].get() if value_65._addressed & (1 << 7) else value_65._fields[7])
                                _roots.operands[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _roots.operands[-1].append(value_67)
                                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                _roots.operands[-1].append(value_68)
                                value_69 = local_t2p_l11979_a1d52fb37b_12.get()
                                _roots.operands[-1].append(value_69)
                                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                _roots.operands[-1].append(value_70)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_68.invoke(value_70)
                                _roots.operands[-1].append(value_71)
                                local_t2p_l11985_369e22cd37_71 = _roots.bind(_Cell(value_71))
                            with _roots.heap.statement_context:
                                value_73 = local_t2p_l11972_bbffe97b9e_0.get()
                                _roots.operands[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = (value_74._fields[11].get() if value_74._addressed & (1 << 11) else value_74._fields[11])
                                value_76 = _roots.keep(not (value_75))
                                if value_76:
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l11981_9f2023f6c3_24.get()
                                        _roots.operands[-1].append(value_77)
                                        value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _roots.operands[-1].append(value_78)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_77.invoke(value_78)
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l11978_b41a500eb2_7.get()
                                        _roots.operands[-1].append(value_80)
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_81 = value_80.get()
                                        _roots.operands[-1].append(value_81)
                                        value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                        _roots.operands[-1].append(value_82)
                                        value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                        _roots.operands[-1].append(value_83)
                                        raise _Return(value_83)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_84 = local_t2p_l11973_84bb04140d_1.get()
                                _roots.operands[-1].append(value_84)
                                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _roots.operands[-1].append(value_86)
                                value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _roots.operands[-1].append(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_89 = local_t2p_l11985_369e22cd37_71.get()
                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                        value_91 = _Cell(value_90)
                                        value_92 = _Vector([value_91], 1)
                                        local_t2p_l11986_b523d9cc11_92 = _roots.bind(_Cell(value_92))
                                    finally:
                                        _roots.heap.poll()
                                    value_94 = _roots.keep(local_t2p_l11986_b523d9cc11_92)
                                    value_95 = _roots.keep(value_94)
                                value_96 = _Cell(value_95)
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell("t")
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(True)
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_86, value_88, value_96, value_97, value_98)
                                _roots.operands[-1].append(value_99)
                                local_t2p_l11987_8a7910c054_99 = _roots.bind(_Cell(value_99))
                            with _roots.heap.statement_context:
                                value_101 = local_t2p_l11987_8a7910c054_99.get()
                                _roots.operands[-1].append(value_101)
                                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _roots.operands[-1].append(value_103)
                                value_104 = _Cell("")
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell(1.0)
                                _roots.operands[-1].append(value_105)
                                value_106 = local_t2p_l11972_bbffe97b9e_0.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _roots.operands[-1].append(value_107)
                                value_108 = local_t2p_l11980_3cd9fd8028_17.get()
                                _roots.operands[-1].append(value_108)
                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                _roots.operands[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = local_t2p_l11981_9f2023f6c3_24.get()
                                _roots.operands[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = local_t2p_l11982_77dad18a91_46.get()
                                _roots.operands[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = local_t2p_l11984_4d5f05fa66_57.get()
                                _roots.operands[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _roots.operands[-1].append(value_116)
                                def value_117(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_118 = capture0.get()
                                        value_119 = _Cell(value_118)
                                        value_120 = capture1.get()
                                        value_121 = _storage._copy_37f69ecb266d05(value_120, True)
                                        value_122 = _Cell(value_121)
                                        value_123 = capture2.get()
                                        value_124 = value_123.clone() if value_123 is not None else None
                                        value_125 = _Cell(value_124)
                                        value_126 = capture3.get()
                                        value_127 = value_126.clone() if value_126 is not None else None
                                        value_128 = _Cell(value_127)
                                        value_129 = capture4.get()
                                        value_130 = _Cell(value_129)
                                        return value_117(value_119, value_122, value_125, value_128, value_130)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_131 = _roots.keep(value_117(value_107, value_110, value_112, value_114, value_116))
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_104, value_105, value_132)
                                _roots.operands[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _roots.operands[-1].append(value_134)
                                value_135 = _Cell("")
                                _roots.operands[-1].append(value_135)
                                value_136 = _Cell(1.0)
                                _roots.operands[-1].append(value_136)
                                value_137 = local_t2p_l11982_77dad18a91_46.get()
                                _roots.operands[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _roots.operands[-1].append(value_138)
                                def value_139(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_140 = capture0.get()
                                        value_141 = value_140.clone() if value_140 is not None else None
                                        value_142 = _Cell(value_141)
                                        return value_139(value_142)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5), (state, capture0,))
                                value_143 = _roots.keep(value_139(value_138))
                                value_144 = _Cell(value_143)
                                _roots.operands[-1].append(value_144)
                                value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_135, value_136, value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _roots.operands[-1].append(value_146)
                                value_147 = local_t2p_l11984_4d5f05fa66_57.get()
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3(state, value_103, value_134, value_146, value_148)
                    except _Thrown as value_60:
                        if value_60.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l11988_4ce48ed7b2_149 = _roots.bind(_Cell(value_60.value))
                                with _roots.heap.statement_context:
                                    value_151 = local_t2p_l11982_77dad18a91_46.get()
                                    _roots.operands[-1].append(value_151)
                                    value_152 = local_t2p_l11988_4ce48ed7b2_149.get()
                                    _roots.operands[-1].append(value_152)
                                    value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                    _roots.operands[-1].append(value_153)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_151.invoke(value_153)
                        else:
                            raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            pass
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            with _roots.heap.statement_context:
                value_155 = local_t2p_l11978_b41a500eb2_7.get()
                _roots.operands[-1].append(value_155)
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _roots.operands[-1].append(value_156)
                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                _roots.operands[-1].append(value_157)
                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                _roots.operands[-1].append(value_158)
                raise _Return(value_158)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, local_t2p_l11989_e8102bcca0_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l11989_e8102bcca0_0.get()
            value_3 = _storage._copy_37f69ecb266d05(value_2, False)
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11989_e8102bcca0_0, _leaf_result))

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, local_t2p_l11990_ceef12d4c8_0, local_t2p_l11991_0f0dd088f7_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = True
    with state._heap.frame(state, (local_t2p_l11990_ceef12d4c8_0, local_t2p_l11991_0f0dd088f7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11991_0f0dd088f7_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.invoke()
                if value_8:
                    value_10 = local_t2p_l11990_ceef12d4c8_0.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_9 = value_11
                else:
                    value_12 = _Cell("Session can only be received when app is ready")
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                    _roots.operands[-1].append(value_13)
                    value_9 = value_13
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, local_t2p_l11992_7ec9dab24d_0, local_t2p_l11993_466a8c98df_1, local_t2p_l11994_63c1cab856_2, local_t2p_l11995_4b6289910a_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = True
    with state._heap.frame(state, (local_t2p_l11992_7ec9dab24d_0, local_t2p_l11993_466a8c98df_1, local_t2p_l11994_63c1cab856_2, local_t2p_l11995_4b6289910a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p: native Protocol ancestor construction needs its template protocol")
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, local_t2p_l11996_4aa5023a93_0, local_t2p_l11997_8b1fce64d0_1, local_t2p_l11998_6df7190591_2, local_t2p_l11999_0ccb4b19c9_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = True
    with state._heap.frame(state, (local_t2p_l11996_4aa5023a93_0, local_t2p_l11997_8b1fce64d0_1, local_t2p_l11998_6df7190591_2, local_t2p_l11999_0ccb4b19c9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p: native Protocol construction needs its session template protocol")
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, local_t2p_l12000_52132e6535_0, local_t2p_l12001_2d72188894_1, local_t2p_l12002_0b24c018fd_2, local_t2p_l12003_c48a100425_3, local_t2p_l12004_48d9038cf6_4, local_t2p_l12005_1d8cd35596_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a"
    with state._heap.frame(state, (local_t2p_l12000_52132e6535_0, local_t2p_l12001_2d72188894_1, local_t2p_l12002_0b24c018fd_2, local_t2p_l12003_c48a100425_3, local_t2p_l12004_48d9038cf6_4, local_t2p_l12005_1d8cd35596_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12001_2d72188894_1.get()
                value_8 = value_7 == "handle"
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l12001_2d72188894_1.get()
                    value_11 = value_10 == "unhandle"
                    value_9 = value_11
                value_12 = value_9
                if not value_9:
                    value_13 = local_t2p_l12001_2d72188894_1.get()
                    value_14 = value_13 == "isProtocolHandled"
                    value_12 = value_14
                if value_12:
                    value_16 = local_t2p_l12000_52132e6535_0.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l12001_2d72188894_1.get()
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = local_t2p_l12004_48d9038cf6_4.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l12005_1d8cd35596_5.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, value_17, value_19, value_22, value_24)
                    _roots.operands[-1].append(value_25)
                    value_15 = value_25
                else:
                    value_26 = local_t2p_l12000_52132e6535_0.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l12001_2d72188894_1.get()
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l12004_48d9038cf6_4.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = local_t2p_l12005_1d8cd35596_5.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, value_27, value_29, value_32, value_34)
                    _roots.operands[-1].append(value_35)
                    value_15 = value_35
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, local_t2p_l12006_2377b24406_0, local_t2p_l12007_ebb30b2102_1, local_t2p_l12008_e0b74f9a61_2, local_t2p_l12009_ef2176f9bf_3, local_t2p_l12010_201c8d08e1_4, local_t2p_l12011_a4d3669277_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = True
    with state._heap.frame(state, (local_t2p_l12006_2377b24406_0, local_t2p_l12007_ebb30b2102_1, local_t2p_l12008_e0b74f9a61_2, local_t2p_l12009_ef2176f9bf_3, local_t2p_l12010_201c8d08e1_4, local_t2p_l12011_a4d3669277_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12006_2377b24406_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l12007_ebb30b2102_1.get()
                value_11 = value_10 == "registerSchemesAsPrivileged"
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l12006_2377b24406_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l12011_a4d3669277_5.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, value_13, value_15)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l12007_ebb30b2102_1.get()
                value_18 = value_17 == "getStandardSchemes"
                if value_18:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = _Vector([], 0)
                                    local_t2p_l12012_804da91e3c_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    _roots.heap.poll()
                                value_21 = _roots.keep(local_t2p_l12012_804da91e3c_19)
                                value_22 = _roots.keep(value_21)
                            local_t2p_l12013_3e54f0f6cc_22 = _roots.bind(_Cell(value_22))
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l12014_d5ce979cf8_23 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l12014_d5ce979cf8_23
                                        value_26 = local_t2p_l12006_2377b24406_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = len(value_29.cells)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        value_32 = float(value_31)
                                        value_33 = value_25 < value_32
                                        value_34 = value_33
                                    finally:
                                        _roots.heap.poll()
                                    if not value_34:
                                        break
                                    try:
                                        def value_35():
                                            nonlocal local_t2p_l12014_d5ce979cf8_23
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l12013_3e54f0f6cc_22.get()
                                                _roots.operands[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _roots.operands[-1].append(value_37)
                                                value_38 = local_t2p_l12006_2377b24406_0.get()
                                                _roots.operands[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _roots.operands[-1].append(value_39)
                                                value_40 = (value_39._fields[8].get() if value_39._addressed & (1 << 8) else value_39._fields[8])
                                                _roots.operands[-1].append(value_40)
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                _roots.operands[-1].append(value_41)
                                                value_42 = local_t2p_l12014_d5ce979cf8_23
                                                value_43 = _roots.keep(value_42)
                                                if math.isnan(value_43):
                                                    value_43 = 0
                                                elif math.isinf(value_43):
                                                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                else:
                                                    value_43 = int(value_43)
                                                value_44 = int(value_43) & ((1 << 64) - 1)
                                                if value_44 < 0 or value_44 >= len(value_41.cells):
                                                    raise PortableFault(1, None)
                                                value_45 = value_41.cells[value_44].get()
                                                value_46 = _Cell(value_45)
                                                _roots.operands[-1].append(value_46)
                                                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_46)
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _roots.keep(value_37.capacity)
                                                try:
                                                    value_37.cells.append(_Cell(value_47))
                                                    value_49 = _roots.keep(len(value_37.cells))
                                                    value_37.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                                    if value_37.capacity != value_48:
                                                        value_37.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_35()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_50():
                                            nonlocal local_t2p_l12014_d5ce979cf8_23
                                            try:
                                                value_51 = local_t2p_l12014_d5ce979cf8_23
                                                value_52 = value_51 + 1.0
                                                local_t2p_l12014_d5ce979cf8_23 = value_52
                                            finally:
                                                _roots.heap.poll()
                                        value_50()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            value_53 = local_t2p_l12013_3e54f0f6cc_22.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_54)
                            _roots.operands[-1].append(value_55)
                            _roots.operands[0].append(value_55)
                            return value_55
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l12011_a4d3669277_5.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_57)
                _roots.operands[-1].append(value_58)
                local_t2p_l12015_892033a4ac_58 = _roots.bind(_Cell(value_58))
            with _roots.heap.statement_context:
                value_60 = local_t2p_l12006_2377b24406_0.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[10].get() if value_61._addressed & (1 << 10) else value_61._fields[10])
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.invoke()
                _roots.operands[-1].append(value_63)
                local_t2p_l12016_42f06e394f_63 = _roots.bind(_Cell(value_63))
            with _roots.heap.statement_context:
                value_65 = local_t2p_l12016_42f06e394f_63.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l12007_ebb30b2102_1.get()
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_67, value_69)
                _roots.operands[-1].append(value_70)
                local_t2p_l12017_25d0ca82fe_70 = _roots.bind(_Cell(value_70))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_72 = _Vector([], 0)
                        local_t2p_l12018_993d675970_72 = _roots.bind(_Cell(value_72))
                    finally:
                        _roots.heap.poll()
                    value_74 = _roots.keep(local_t2p_l12018_993d675970_72)
                    value_75 = _roots.keep(value_74)
                local_t2p_l12019_7cd9dceecd_75 = _roots.bind(_Cell(value_75))
            with _roots.heap.statement_context:
                value_77 = local_t2p_l12019_7cd9dceecd_75.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l12015_892033a4ac_58.get()
                _roots.operands[-1].append(value_79)
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_201818____4cf61ad7ee(state, value_78, value_81)
            with _roots.heap.statement_context:
                value_83 = local_t2p_l12017_25d0ca82fe_70.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l12016_42f06e394f_63.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l12019_7cd9dceecd_75.get()
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = local_t2p_l12007_ebb30b2102_1.get()
                value_92 = "s.session.defaultSession.protocol." + value_91
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(True)
                _roots.operands[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_85, value_88, value_90, value_93, value_94)
                _roots.operands[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, local_t2p_l12020_2b27137d5c_0, local_t2p_l12021_e17bb32bd3_1, local_t2p_l12022_ecc657a705_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = True
    with state._heap.frame(state, (local_t2p_l12020_2b27137d5c_0, local_t2p_l12021_e17bb32bd3_1, local_t2p_l12022_ecc657a705_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12022_ecc657a705_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l12020_2b27137d5c_0.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        value_11 = _Cell(value_10)
                        value_12 = local_t2p_l12021_e17bb32bd3_1.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_11, value_14], 2)
                        local_t2p_l12023_e8ca29bb38_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l12023_e8ca29bb38_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_6, value_8, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron protocol owner is retired")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, local_t2p_l12024_b94bc71107_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6"
    with state._heap.frame(state, (local_t2p_l12024_b94bc71107_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12024_b94bc71107_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            return None
        except _Return as returned:
            return returned.value
