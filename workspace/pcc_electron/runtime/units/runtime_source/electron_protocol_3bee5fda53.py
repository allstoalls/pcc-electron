# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a7350726f746f636f6c536368656d655f393338"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a7350726f746f636f6c486f73745f31313433"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s48616e646c65725f31323436"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s50726f746f636f6c52656769737472795f31333135"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a73456c656374726f6e50726f746f636f6c5f31333834"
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
    global _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol requires its native document host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54"
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_protocol_ts_JsProtocolHo_fb2641deab(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = False
def fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol owner is retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = False
def fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = True
    try:
        value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_3 = local_t2p_l2_2f5406a576_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    _leaf_result = None
    value_2 = local_t2p_l3_4724bf89c3_0
    value_3 = value_2.tag
    value_4 = value_3 == 7
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l3_4724bf89c3_0
        if value_6.tag != 7:
            raise PortableFault(1, None)
        value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
        value_11 = value_10 == 3
        value_5 = value_11
    _leaf_result = value_5
    return _leaf_result

def fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f"
    try:
        value_1 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, "Argument must be an array of custom schemes.", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, local_t2p_l4_683efe3e44_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    try:
        value_2 = local_t2p_l4_683efe3e44_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l5_b0cb50bf84_5 = _Cell(value_5)
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = value_7
        local_t2p_l6_67104717c4_8 = value_8
        value_10 = local_t2p_l6_67104717c4_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            return False
        else:
            pass
        local_t2p_l7_cf2c831fd4_15 = 0.0
        while True:
            value_17 = local_t2p_l7_cf2c831fd4_15
            value_18 = local_t2p_l6_67104717c4_8
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l6_67104717c4_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l7_cf2c831fd4_15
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
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                local_t2p_l8_73d7c64049_30 = value_30
                value_32 = local_t2p_l8_73d7c64049_30
                value_33 = value_32 >= 65.0
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l8_73d7c64049_30
                    value_36 = value_35 <= 90.0
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l8_73d7c64049_30
                    value_39 = value_38 >= 97.0
                    value_40 = value_39
                    if value_39:
                        value_41 = local_t2p_l8_73d7c64049_30
                        value_42 = value_41 <= 122.0
                        value_40 = value_42
                    value_37 = value_40
                local_t2p_l9_48b1474cb7_42 = value_37
                value_44 = local_t2p_l9_48b1474cb7_42
                value_45 = not (value_44)
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l7_cf2c831fd4_15
                    value_48 = value_47 == 0.0
                    value_49 = value_48
                    if not value_48:
                        value_50 = local_t2p_l8_73d7c64049_30
                        value_51 = value_50 >= 48.0
                        value_52 = value_51
                        if value_51:
                            value_53 = local_t2p_l8_73d7c64049_30
                            value_54 = value_53 <= 57.0
                            value_52 = value_54
                        value_55 = value_52
                        if not value_52:
                            value_56 = local_t2p_l8_73d7c64049_30
                            value_57 = value_56 == 43.0
                            value_55 = value_57
                        value_58 = value_55
                        if not value_55:
                            value_59 = local_t2p_l8_73d7c64049_30
                            value_60 = value_59 == 45.0
                            value_58 = value_60
                        value_61 = value_58
                        if not value_58:
                            value_62 = local_t2p_l8_73d7c64049_30
                            value_63 = value_62 == 46.0
                            value_61 = value_63
                        value_64 = not (value_61)
                        value_49 = value_64
                    value_46 = value_49
                if value_46:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l7_cf2c831fd4_15
                value_66 = value_65 + 1.0
                local_t2p_l7_cf2c831fd4_15 = value_66
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = False
def fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            raise _Return(False)
        else:
            pass
        value_6 = None
        try:
            try:
                value_8 = local_t2p_l10_bfb1783f2d_0
                value_9 = local_t2p_l11_3de17e38ad_1
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9, True)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
                raise _Return(value_11)
            except _Thrown as value_7:
                if value_7.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l12_ce5cecb714_11 = _Cell(value_7.value)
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = False
def fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = True
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_0
        value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3, True)
        value_5 = local_t2p_l14_1e0578a88a_1
        value_6 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_5, 0.0, True)
        local_t2p_l15_c11a0aeb31_6 = value_6
        value_8 = local_t2p_l13_7c5e0b83ce_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12.invoke()
        if value_13:
            value_14 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, "protocol.registerSchemesAsPrivileged should be called before app is ready", True)
            raise _Return(value_14)
        else:
            pass
        value_15 = local_t2p_l15_c11a0aeb31_6
        value_16 = fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, value_15, True)
        value_17 = not (value_16)
        if value_17:
            value_18 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
            raise _Return(value_18)
        else:
            pass
        value_19 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_19 = _Cell(value_19)
        value_21 = local_t2p_l16_0ee134e0ea_19
        value_22 = value_21
        local_t2p_l17_abcbcd630c_22 = value_22
        value_24 = local_t2p_l15_c11a0aeb31_6
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_24, True)
        local_t2p_l18_8601e4b9fd_25 = value_25
        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l19_4c1a73dcb3_27 = _Cell(value_27)
        local_t2p_l20_414de710bd_28 = False
        local_t2p_l21_5df930dc86_29 = 0.0
        while True:
            value_31 = local_t2p_l21_5df930dc86_29
            value_32 = local_t2p_l18_8601e4b9fd_25
            value_33 = value_31 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                local_t2p_l20_414de710bd_28 = False
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                local_t2p_l22_ac72df1520_35 = _Cell(value_35)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                local_t2p_l23_70c7383ef8_37 = _Cell(value_37)
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                local_t2p_l24_80c640f929_39 = _Cell(value_39)
                value_41 = None
                try:
                    try:
                        def value_43():
                            nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l18_8601e4b9fd_25, local_t2p_l20_414de710bd_28, local_t2p_l21_5df930dc86_29
                            value_44 = local_t2p_l15_c11a0aeb31_6
                            value_45 = local_t2p_l21_5df930dc86_29
                            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_44, value_45, True)
                            local_t2p_l22_ac72df1520_35._value = value_46
                            local_t2p_l22_ac72df1520_35._state = 0
                            value_47 = local_t2p_l22_ac72df1520_35._value if not local_t2p_l22_ac72df1520_35._state else local_t2p_l22_ac72df1520_35.get()
                            value_48 = value_47.tag
                            value_49 = value_48 != 7
                            if value_49:
                                value_50 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                raise _Return(value_50)
                            else:
                                pass
                            value_51 = local_t2p_l22_ac72df1520_35._value if not local_t2p_l22_ac72df1520_35._state else local_t2p_l22_ac72df1520_35.get()
                            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "scheme", True)
                            local_t2p_l23_70c7383ef8_37._value = value_52
                            local_t2p_l23_70c7383ef8_37._state = 0
                        value_43()
                    except _Thrown as value_42:
                        if value_42.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l25_e68f9c066f_52 = _Cell(value_42.value)
                            value_54 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                            raise _Return(value_54)
                        else:
                            raise
                except BaseException as value_42:
                    value_41 = value_42
                if not isinstance(value_41, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_41):
                            pass
                    except BaseException as value_42:
                        value_41 = value_42
                if value_41 is not None:
                    raise value_41
                value_55 = local_t2p_l23_70c7383ef8_37._value if not local_t2p_l23_70c7383ef8_37._state else local_t2p_l23_70c7383ef8_37.get()
                value_56 = value_55.tag
                value_57 = value_56 != 4
                if value_57:
                    def value_58():
                        nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l18_8601e4b9fd_25, local_t2p_l20_414de710bd_28, local_t2p_l21_5df930dc86_29
                        value_59 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                        raise _Return(value_59)
                    value_58()
                else:
                    pass
                value_60 = None
                try:
                    try:
                        def value_62():
                            nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l18_8601e4b9fd_25, local_t2p_l20_414de710bd_28, local_t2p_l21_5df930dc86_29
                            value_63 = local_t2p_l22_ac72df1520_35._value if not local_t2p_l22_ac72df1520_35._state else local_t2p_l22_ac72df1520_35.get()
                            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "privileges", True)
                            local_t2p_l24_80c640f929_39._value = value_64
                            local_t2p_l24_80c640f929_39._state = 0
                        value_62()
                    except _Thrown as value_61:
                        if value_61.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l26_3953cfda15_64 = _Cell(value_61.value)
                            value_66 = local_t2p_l26_3953cfda15_64._value if not local_t2p_l26_3953cfda15_64._state else local_t2p_l26_3953cfda15_64.get()
                            local_t2p_l19_4c1a73dcb3_27._value = value_66
                            local_t2p_l19_4c1a73dcb3_27._state = 0
                            local_t2p_l20_414de710bd_28 = True
                        else:
                            raise
                except BaseException as value_61:
                    value_60 = value_61
                if not isinstance(value_60, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_60):
                            pass
                    except BaseException as value_61:
                        value_60 = value_61
                if value_60 is not None:
                    raise value_60
                value_67 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_68 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_67, "standard", True)
                local_t2p_l27_bbe1d21ecf_68 = value_68
                value_70 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_71 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_70, "secure", True)
                local_t2p_l28_fa5f01525c_71 = value_71
                value_73 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_74 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_73, "bypassCSP", True)
                local_t2p_l29_4c5d1997b2_74 = value_74
                value_76 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_77 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_76, "allowServiceWorkers", True)
                local_t2p_l30_f4b3324412_77 = value_77
                value_79 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_80 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_79, "supportFetchAPI", True)
                local_t2p_l31_c45a39a612_80 = value_80
                value_82 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_83 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_82, "corsEnabled", True)
                local_t2p_l32_adacdc6612_83 = value_83
                value_85 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_86 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_85, "stream", True)
                local_t2p_l33_2273933e52_86 = value_86
                value_88 = local_t2p_l24_80c640f929_39._value if not local_t2p_l24_80c640f929_39._state else local_t2p_l24_80c640f929_39.get()
                value_89 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_88, "codeCache", True)
                local_t2p_l34_ff37ecc8ca_89 = value_89
                value_91 = local_t2p_l17_abcbcd630c_22
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = local_t2p_l23_70c7383ef8_37._value if not local_t2p_l23_70c7383ef8_37._state else local_t2p_l23_70c7383ef8_37.get()
                if value_93.tag != 4:
                    raise PortableFault(1, None)
                value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
                value_95 = local_t2p_l27_bbe1d21ecf_68
                value_96 = local_t2p_l28_fa5f01525c_71
                value_97 = local_t2p_l29_4c5d1997b2_74
                value_98 = local_t2p_l30_f4b3324412_77
                value_99 = local_t2p_l31_c45a39a612_80
                value_100 = local_t2p_l32_adacdc6612_83
                value_101 = local_t2p_l33_2273933e52_86
                value_102 = local_t2p_l34_ff37ecc8ca_89
                value_103 = Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(value_94, value_95, value_96, value_97, value_98, value_99, value_100, value_101, value_102)
                local_t2p_l35_b2aa569bbd_103 = _Cell(value_103)
                value_105 = local_t2p_l35_b2aa569bbd_103
                value_106 = value_105
                value_107 = value_92.capacity
                try:
                    value_92.cells.append(_Cell(value_106))
                    value_108 = len(value_92.cells)
                    value_92.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                    if value_92.capacity != value_107:
                        value_92.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l21_5df930dc86_29
                value_110 = value_109 + 1.0
                local_t2p_l21_5df930dc86_29 = value_110
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l36_817f2a98e4_110 = 0.0
        while True:
            value_112 = local_t2p_l36_817f2a98e4_110
            value_113 = local_t2p_l17_abcbcd630c_22
            if value_113 is None:
                raise PortableFault(1, None)
            value_114 = value_113._value if not value_113._state else value_113.get()
            value_115 = len(value_114.cells)
            value_116 = int(value_115) & ((1 << 64) - 1)
            value_117 = float(value_116)
            value_118 = value_112 < value_117
            value_119 = value_118
            if not value_119:
                break
            try:
                value_120 = local_t2p_l17_abcbcd630c_22
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = local_t2p_l36_817f2a98e4_110
                value_123 = value_122
                if math.isnan(value_123):
                    value_123 = 0
                elif math.isinf(value_123):
                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                else:
                    value_123 = int(value_123)
                value_124 = int(value_123) & ((1 << 64) - 1)
                if value_124 < 0 or value_124 >= len(value_121.cells):
                    raise PortableFault(1, None)
                value_125 = value_121.cells[value_124]
                value_125 = value_125._value if not value_125._state else value_125.get()
                local_t2p_l37_91a9f6584d_125 = value_125
                value_127 = local_t2p_l37_91a9f6584d_125
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127._value if not value_127._state else value_127.get()
                value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                value_130 = fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, value_129, True)
                value_131 = not (value_130)
                if value_131:
                    def value_132():
                        nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l18_8601e4b9fd_25, local_t2p_l20_414de710bd_28, local_t2p_l36_817f2a98e4_110
                        value_133 = local_t2p_l37_91a9f6584d_125
                        if value_133 is None:
                            raise PortableFault(1, None)
                        value_134 = value_133._value if not value_133._state else value_133.get()
                        value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                        value_136 = "Invalid scheme name '" + value_135
                        value_137 = value_136 + "'. Scheme names must start with an ASCII letter and contain only ASCII letters, digits, '+', '-', or '.'."
                        value_138 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_137, True)
                        raise _Return(value_138)
                    value_132()
                else:
                    pass
                value_139 = local_t2p_l37_91a9f6584d_125
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139._value if not value_139._state else value_139.get()
                value_141 = (value_140._fields[8].get() if value_140._addressed & (1 << 8) else value_140._fields[8])
                value_142 = value_141
                if value_141:
                    value_143 = local_t2p_l37_91a9f6584d_125
                    if value_143 is None:
                        raise PortableFault(1, None)
                    value_144 = value_143._value if not value_143._state else value_143.get()
                    value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                    value_146 = not (value_145)
                    value_142 = value_146
                if value_142:
                    def value_147():
                        nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l18_8601e4b9fd_25, local_t2p_l20_414de710bd_28, local_t2p_l36_817f2a98e4_110
                        value_148 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, "Code cache can only be enabled when the custom scheme is registered as standard scheme.", True)
                        raise _Return(value_148)
                    value_147()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_149 = local_t2p_l36_817f2a98e4_110
                value_150 = value_149 + 1.0
                local_t2p_l36_817f2a98e4_110 = value_150
            except _Continue:
                continue
            except _Break:
                break
        value_151 = _Vector([], 0)
        local_t2p_l38_1ba6fabe56_151 = _Cell(value_151)
        value_153 = local_t2p_l38_1ba6fabe56_151
        value_154 = value_153
        local_t2p_l39_f5e4bdac94_154 = value_154
        local_t2p_l40_8779ef86a9_155 = 0.0
        while True:
            value_157 = local_t2p_l40_8779ef86a9_155
            value_158 = local_t2p_l17_abcbcd630c_22
            if value_158 is None:
                raise PortableFault(1, None)
            value_159 = value_158._value if not value_158._state else value_158.get()
            value_160 = len(value_159.cells)
            value_161 = int(value_160) & ((1 << 64) - 1)
            value_162 = float(value_161)
            value_163 = value_157 < value_162
            value_164 = value_163
            if not value_164:
                break
            try:
                value_165 = local_t2p_l17_abcbcd630c_22
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165._value if not value_165._state else value_165.get()
                value_167 = local_t2p_l40_8779ef86a9_155
                value_168 = value_167
                if math.isnan(value_168):
                    value_168 = 0
                elif math.isinf(value_168):
                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                else:
                    value_168 = int(value_168)
                value_169 = int(value_168) & ((1 << 64) - 1)
                if value_169 < 0 or value_169 >= len(value_166.cells):
                    raise PortableFault(1, None)
                value_170 = value_166.cells[value_169]
                value_170 = value_170._value if not value_170._state else value_170.get()
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170._value if not value_170._state else value_170.get()
                value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                if value_172:
                    value_173 = local_t2p_l39_f5e4bdac94_154
                    if value_173 is None:
                        raise PortableFault(1, None)
                    value_174 = value_173._value if not value_173._state else value_173.get()
                    value_175 = local_t2p_l17_abcbcd630c_22
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175._value if not value_175._state else value_175.get()
                    value_177 = local_t2p_l40_8779ef86a9_155
                    value_178 = value_177
                    if math.isnan(value_178):
                        value_178 = 0
                    elif math.isinf(value_178):
                        value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                    else:
                        value_178 = int(value_178)
                    value_179 = int(value_178) & ((1 << 64) - 1)
                    if value_179 < 0 or value_179 >= len(value_176.cells):
                        raise PortableFault(1, None)
                    value_180 = value_176.cells[value_179]
                    value_180 = value_180._value if not value_180._state else value_180.get()
                    if value_180 is None:
                        raise PortableFault(1, None)
                    value_181 = value_180._value if not value_180._state else value_180.get()
                    value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                    value_183 = value_174.capacity
                    try:
                        value_174.cells.append(_Cell(value_182))
                        value_184 = len(value_174.cells)
                        value_174.capacity = value_183 if value_184 <= value_183 else max(value_184, max(1, value_183 * 2))
                        if value_174.capacity != value_183:
                            value_174.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_185 = local_t2p_l40_8779ef86a9_155
                value_186 = value_185 + 1.0
                local_t2p_l40_8779ef86a9_155 = value_186
            except _Continue:
                continue
            except _Break:
                break
        value_187 = local_t2p_l13_7c5e0b83ce_0
        value_188 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_187, True)
        value_189 = local_t2p_l13_7c5e0b83ce_0
        if value_189 is None:
            raise PortableFault(1, None)
        value_190 = value_189._value if not value_189._state else value_189.get()
        value_191 = (value_190._fields[6].get() if value_190._addressed & (1 << 6) else value_190._fields[6])
        if value_191 is None:
            raise PortableFault(1, None)
        value_192 = value_191._value if not value_191._state else value_191.get()
        value_193 = (value_192._fields[1].get() if value_192._addressed & (1 << 1) else value_192._fields[1])
        value_194 = local_t2p_l17_abcbcd630c_22
        if value_193 is None:
            raise PortableFault(1, None)
        value_195 = value_193.invoke(value_194)
        value_196 = local_t2p_l13_7c5e0b83ce_0
        value_197 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_196, True)
        local_t2p_l41_2e65edf862_197 = 0.0
        while True:
            value_199 = local_t2p_l41_2e65edf862_197
            value_200 = local_t2p_l39_f5e4bdac94_154
            if value_200 is None:
                raise PortableFault(1, None)
            value_201 = value_200._value if not value_200._state else value_200.get()
            value_202 = len(value_201.cells)
            value_203 = int(value_202) & ((1 << 64) - 1)
            value_204 = float(value_203)
            value_205 = value_199 < value_204
            value_206 = value_205
            if not value_206:
                break
            try:
                value_207 = local_t2p_l13_7c5e0b83ce_0
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207._value if not value_207._state else value_207.get()
                value_209 = (value_208._fields[8].get() if value_208._addressed & (1 << 8) else value_208._fields[8])
                if value_209 is None:
                    raise PortableFault(1, None)
                value_210 = value_209._value if not value_209._state else value_209.get()
                value_211 = local_t2p_l39_f5e4bdac94_154
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211._value if not value_211._state else value_211.get()
                value_213 = local_t2p_l41_2e65edf862_197
                value_214 = value_213
                if math.isnan(value_214):
                    value_214 = 0
                elif math.isinf(value_214):
                    value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                else:
                    value_214 = int(value_214)
                value_215 = int(value_214) & ((1 << 64) - 1)
                if value_215 < 0 or value_215 >= len(value_212.cells):
                    raise PortableFault(1, None)
                value_216 = value_212.cells[value_215]
                value_216 = value_216._value if not value_216._state else value_216.get()
                value_217 = value_210.capacity
                try:
                    value_210.cells.append(_Cell(value_216))
                    value_218 = len(value_210.cells)
                    value_210.capacity = value_217 if value_218 <= value_217 else max(value_218, max(1, value_217 * 2))
                    if value_210.capacity != value_217:
                        value_210.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_219 = local_t2p_l41_2e65edf862_197
                value_220 = value_219 + 1.0
                local_t2p_l41_2e65edf862_197 = value_220
            except _Continue:
                continue
            except _Break:
                break
        value_221 = local_t2p_l20_414de710bd_28
        if value_221:
            value_222 = local_t2p_l19_4c1a73dcb3_27._value if not local_t2p_l19_4c1a73dcb3_27._state else local_t2p_l19_4c1a73dcb3_27.get()
            value_223 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_222, True)
            raise _Return(value_223)
        else:
            pass
        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_224)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = False
def fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, local_t2p_l42_cf6373f4d7_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = True
    try:
        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "http", True)
        value_3 = _Cell(value_2)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "https", True)
        value_5 = _Cell(value_4)
        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "file", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_3, value_5, value_7], 3)
        local_t2p_l43_afdf41e8b9_8 = _Cell(value_8)
        value_10 = local_t2p_l43_afdf41e8b9_8
        value_11 = value_10
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_11, True)
        local_t2p_l44_98e87f3811_12 = value_12
        value_14 = local_t2p_l44_98e87f3811_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "includes", True)
        value_16 = local_t2p_l44_98e87f3811_12
        value_17 = local_t2p_l42_cf6373f4d7_0
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l45_43479e4ff3_19 = _Cell(value_19)
        value_21 = local_t2p_l45_43479e4ff3_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "[\"http\",\"https\",\"file\"].includes", True, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = False
def fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = True
    try:
        value_3 = local_t2p_l46_1d7e83e9bb_0
        value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3, True)
        local_t2p_l48_6e13c3f6c3_4 = 0.0
        while True:
            value_6 = local_t2p_l48_6e13c3f6c3_4
            value_7 = local_t2p_l46_1d7e83e9bb_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_6 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l46_1d7e83e9bb_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[9].get() if value_17._addressed & (1 << 9) else value_17._fields[9])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l48_6e13c3f6c3_4
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = local_t2p_l47_e24738c294_1
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_25, value_26, True)
                if value_27:
                    value_28 = local_t2p_l46_1d7e83e9bb_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[9].get() if value_29._addressed & (1 << 9) else value_29._fields[9])
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l48_6e13c3f6c3_4
                    value_33 = value_32
                    if math.isnan(value_33):
                        value_33 = 0
                    elif math.isinf(value_33):
                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                    else:
                        value_33 = int(value_33)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    if value_34 < 0 or value_34 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_35 = value_31.cells[value_34]
                    value_35 = value_35._value if not value_35._state else value_35.get()
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l48_6e13c3f6c3_4
                value_37 = value_36 + 1.0
                local_t2p_l48_6e13c3f6c3_4 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type Protocol", True)
        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_40 = _Vector([], 0)
        local_t2p_l49_dfa465f779_40 = _Cell(value_40)
        value_42 = local_t2p_l49_dfa465f779_40
        value_43 = value_42
        value_44 = Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_39, value_43)
        local_t2p_l50_a93244f920_44 = _Cell(value_44)
        value_46 = local_t2p_l50_a93244f920_44
        value_47 = value_46
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
    try:
        local_t2p_l54_0591951947_3 = 0.0
        while True:
            value_5 = local_t2p_l54_0591951947_3
            value_6 = local_t2p_l51_495981ac44_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_5 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l51_495981ac44_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l54_0591951947_3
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
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                local_t2p_l55_88de113ff7_22 = value_22
                value_24 = local_t2p_l55_88de113ff7_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l52_4223434bf1_1
                value_28 = value_26 == value_27
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l55_88de113ff7_22
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                    value_33 = local_t2p_l53_5fc9cb59f5_2
                    value_34 = value_32 == value_33
                    value_29 = value_34
                if value_29:
                    value_35 = local_t2p_l54_0591951947_3
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l54_0591951947_3
                value_37 = value_36 + 1.0
                local_t2p_l54_0591951947_3 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = -(1.0)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = False
def fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = True
    try:
        value_5 = local_t2p_l57_b6d032597d_1
        value_6 = value_5 == "registerProtocol"
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l57_b6d032597d_1
            value_9 = value_8 == "interceptProtocol"
            value_7 = value_9
        local_t2p_l60_9f8a8b22eb_9 = value_7
        value_11 = local_t2p_l57_b6d032597d_1
        value_12 = value_11 == "unregisterProtocol"
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l57_b6d032597d_1
            value_15 = value_14 == "uninterceptProtocol"
            value_13 = value_15
        local_t2p_l61_2f58a2b6a6_15 = value_13
        value_17 = local_t2p_l57_b6d032597d_1
        value_18 = value_17 == "isProtocolRegistered"
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l57_b6d032597d_1
            value_21 = value_20 == "isProtocolIntercepted"
            value_19 = value_21
        local_t2p_l62_b3013a9588_21 = value_19
        value_23 = local_t2p_l60_9f8a8b22eb_9
        value_24 = not (value_23)
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l61_2f58a2b6a6_15
            value_27 = not (value_26)
            value_25 = value_27
        value_28 = value_25
        if value_25:
            value_29 = local_t2p_l62_b3013a9588_21
            value_30 = not (value_29)
            value_28 = value_30
        value_31 = value_28
        if value_28:
            value_32 = local_t2p_l57_b6d032597d_1
            value_33 = value_32 != "getSource"
            value_31 = value_33
        value_34 = value_31
        if value_31:
            value_35 = local_t2p_l57_b6d032597d_1
            value_36 = value_35 != "unregisterSource"
            value_34 = value_36
        if value_34:
            value_37 = local_t2p_l57_b6d032597d_1
            value_38 = "t2p: Electron protocol." + value_37
            value_39 = value_38 + " needs its source/native protocol"
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39, True)
            return value_40
        else:
            pass
        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l63_db453540ac_41 = _Cell(value_41)
        value_43 = local_t2p_l60_9f8a8b22eb_9
        if value_43:
            value_44 = local_t2p_l59_1390630493_3
            value_45 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_44, 1.0, True)
            local_t2p_l63_db453540ac_41._value = value_45
            local_t2p_l63_db453540ac_41._state = 0
            value_46 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
            value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_46, True)
            value_48 = not (value_47)
            if value_48:
                value_49 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
                value_50 = value_49.tag
                value_51 = value_50 == 4
                if value_51:
                    value_53 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
                    if value_53.tag != 4:
                        raise PortableFault(1, None)
                    value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                    value_52 = value_54
                else:
                    value_55 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    if value_57:
                        value_58 = "undefined"
                    else:
                        value_59 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        if value_61:
                            value_62 = "null"
                        else:
                            value_62 = ""
                        value_58 = value_62
                    value_52 = value_58
                value_63 = "Error processing argument at index 1, conversion failure from " + value_52
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_63, True)
                return value_64
            else:
                pass
        else:
            pass
        value_65 = local_t2p_l59_1390630493_3
        value_66 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_65, 0.0, True)
        value_67 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_66, False, True)
        local_t2p_l64_adcd6ff785_67 = value_67
        value_69 = local_t2p_l56_3eec12e389_0
        value_70 = local_t2p_l58_6c79e4146d_2
        value_71 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_69, value_70, True)
        local_t2p_l65_f9c133897b_71 = value_71
        value_73 = local_t2p_l57_b6d032597d_1
        value_74 = value_73 == "interceptProtocol"
        value_75 = value_74
        if not value_74:
            value_76 = local_t2p_l57_b6d032597d_1
            value_77 = value_76 == "isProtocolIntercepted"
            value_75 = value_77
        value_78 = value_75
        if not value_75:
            value_79 = local_t2p_l57_b6d032597d_1
            value_80 = value_79 == "uninterceptProtocol"
            value_78 = value_80
        local_t2p_l66_5e235f308e_80 = value_78
        value_82 = local_t2p_l65_f9c133897b_71
        value_83 = local_t2p_l64_adcd6ff785_67
        value_84 = local_t2p_l66_5e235f308e_80
        value_85 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_82, value_83, value_84, True)
        local_t2p_l67_c324e1f797_85 = value_85
        value_87 = local_t2p_l57_b6d032597d_1
        value_88 = value_87 == "getSource"
        if value_88:
            value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_89
        else:
            pass
        value_90 = local_t2p_l57_b6d032597d_1
        value_91 = value_90 == "unregisterSource"
        if value_91:
            value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
            return value_92
        else:
            pass
        value_93 = local_t2p_l62_b3013a9588_21
        if value_93:
            value_94 = local_t2p_l67_c324e1f797_85
            value_95 = value_94 >= 0.0
            value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_95, True)
            return value_96
        else:
            pass
        value_97 = local_t2p_l60_9f8a8b22eb_9
        if value_97:
            value_98 = local_t2p_l67_c324e1f797_85
            value_99 = value_98 >= 0.0
            if value_99:
                value_100 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                return value_100
            else:
                pass
            value_101 = local_t2p_l65_f9c133897b_71
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
            if value_103 is None:
                raise PortableFault(1, None)
            value_104 = value_103._value if not value_103._state else value_103.get()
            value_105 = local_t2p_l64_adcd6ff785_67
            value_106 = local_t2p_l66_5e235f308e_80
            value_107 = local_t2p_l63_db453540ac_41._value if not local_t2p_l63_db453540ac_41._state else local_t2p_l63_db453540ac_41.get()
            value_108 = Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(value_105, value_106, value_107)
            local_t2p_l68_7c1e8a52bd_108 = _Cell(value_108)
            value_110 = local_t2p_l68_7c1e8a52bd_108
            value_111 = value_110
            value_112 = value_104.capacity
            try:
                value_104.cells.append(_Cell(value_111))
                value_113 = len(value_104.cells)
                value_104.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                if value_104.capacity != value_112:
                    value_104.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            return value_114
        else:
            pass
        value_115 = local_t2p_l67_c324e1f797_85
        value_116 = value_115 < 0.0
        if value_116:
            value_117 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
            return value_117
        else:
            pass
        value_118 = _Vector([], 0)
        local_t2p_l69_b7c6e616fa_118 = _Cell(value_118)
        value_120 = local_t2p_l69_b7c6e616fa_118
        value_121 = value_120
        local_t2p_l70_df915044d4_121 = value_121
        local_t2p_l71_410ee583b3_122 = 0.0
        while True:
            value_124 = local_t2p_l71_410ee583b3_122
            value_125 = local_t2p_l65_f9c133897b_71
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = len(value_128.cells)
            value_130 = int(value_129) & ((1 << 64) - 1)
            value_131 = float(value_130)
            value_132 = value_124 < value_131
            value_133 = value_132
            if not value_133:
                break
            try:
                value_134 = local_t2p_l71_410ee583b3_122
                value_135 = local_t2p_l67_c324e1f797_85
                value_136 = value_134 != value_135
                if value_136:
                    value_137 = local_t2p_l70_df915044d4_121
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137._value if not value_137._state else value_137.get()
                    value_139 = local_t2p_l65_f9c133897b_71
                    if value_139 is None:
                        raise PortableFault(1, None)
                    value_140 = value_139._value if not value_139._state else value_139.get()
                    value_141 = (value_140._fields[1].get() if value_140._addressed & (1 << 1) else value_140._fields[1])
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141._value if not value_141._state else value_141.get()
                    value_143 = local_t2p_l71_410ee583b3_122
                    value_144 = value_143
                    if math.isnan(value_144):
                        value_144 = 0
                    elif math.isinf(value_144):
                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                    else:
                        value_144 = int(value_144)
                    value_145 = int(value_144) & ((1 << 64) - 1)
                    if value_145 < 0 or value_145 >= len(value_142.cells):
                        raise PortableFault(1, None)
                    value_146 = value_142.cells[value_145]
                    value_146 = value_146._value if not value_146._state else value_146.get()
                    value_147 = value_138.capacity
                    try:
                        value_138.cells.append(_Cell(value_146))
                        value_148 = len(value_138.cells)
                        value_138.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                        if value_138.capacity != value_147:
                            value_138.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_149 = local_t2p_l71_410ee583b3_122
                value_150 = value_149 + 1.0
                local_t2p_l71_410ee583b3_122 = value_150
            except _Continue:
                continue
            except _Break:
                break
        value_151 = None
        try:
            value_153 = local_t2p_l65_f9c133897b_71
            if value_153 is None:
                raise PortableFault(1, None)
            value_154 = value_153._value if not value_153._state else value_153.get()
            value_152 = value_154
        except PortableFault as value_155:
            value_151 = value_155
            value_152 = None
        value_156 = local_t2p_l70_df915044d4_121
        if value_151 is not None:
            raise value_151
        value_152._cell(1).value = value_156
        value_157 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        return value_157
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = False
def fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
        local_t2p_l75_8904cfc5f1_3 = local_t2p_l75_8904cfc5f1_3._value if not local_t2p_l75_8904cfc5f1_3._state else local_t2p_l75_8904cfc5f1_3.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = True
    try:
        value_5 = local_t2p_l72_8a8b358134_0
        value_6 = local_t2p_l73_0c46b7f83c_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6, True)
        local_t2p_l76_7abea40ec6_7 = value_7
        value_9 = local_t2p_l76_7abea40ec6_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "call", True)
        local_t2p_l77_93acd82ba8_10 = value_10
        value_12 = local_t2p_l77_93acd82ba8_10
        value_13 = local_t2p_l76_7abea40ec6_7
        value_14 = local_t2p_l72_8a8b358134_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l74_dfd2936577_2
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_15, value_17], 2)
        local_t2p_l78_74f2c69a00_18 = _Cell(value_18)
        value_20 = local_t2p_l78_74f2c69a00_18
        value_21 = value_20
        value_22 = local_t2p_l75_8904cfc5f1_3
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_21, value_22, True, True)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = False
def fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, local_t2p_l79_e582939d8a_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_resultError__66579973cf"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = True
    try:
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l80_57d75c6e32_2 = value_2
        value_4 = local_t2p_l80_57d75c6e32_2
        value_5 = local_t2p_l79_e582939d8a_0
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_5, True)
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "error", value_6, True)
        value_8 = local_t2p_l80_57d75c6e32_2
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = False
def fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = True
    try:
        value_3 = local_t2p_l81_ac80d6242e_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l82_620cd159b2_1
        value_6 = _Cell(value_5)
        def value_7(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                value_10 = capture1._value if not capture1._state else capture1.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                return value_7(value_9, value_12)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222), (state, capture0, capture1,))
        value_13 = value_7(value_4, value_6)
        value_14 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, "Protocol.handler", value_13, True)
        local_t2p_l83_8862fa430a_14 = value_14
        value_16 = local_t2p_l83_8862fa430a_14
        value_17 = value_16.tag
        value_18 = value_17 == 7
        if value_18:
            value_19 = None
            try:
                value_21 = local_t2p_l83_8862fa430a_14
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_20 = value_23
            except PortableFault as value_24:
                value_19 = value_24
                value_20 = None
            value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "prototype", True)
            if value_19 is not None:
                raise value_19
            value_20._cell(0).value = value_26
        else:
            pass
        value_27 = local_t2p_l83_8862fa430a_14
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = False
def fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
        local_t2p_l87_b8501ed3b0_3 = local_t2p_l87_b8501ed3b0_3._value if not local_t2p_l87_b8501ed3b0_3._state else local_t2p_l87_b8501ed3b0_3.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = True
    try:
        value_5 = local_t2p_l84_b80febd6a6_0
        value_6 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_5, True)
        value_7 = local_t2p_l87_b8501ed3b0_3
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        local_t2p_l88_53a4f681e3_8 = value_8
        value_10 = local_t2p_l88_53a4f681e3_8
        value_11 = fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, value_10, True)
        local_t2p_l89_8ab40717a2_11 = value_11
        value_13 = local_t2p_l85_d19e62c43f_1
        value_14 = value_13 == "handle"
        if value_14:
            value_15 = local_t2p_l86_e42fdd540d_2
            value_16 = local_t2p_l89_8ab40717a2_11
            if value_16:
                value_17 = "interceptProtocol"
            else:
                value_17 = "registerProtocol"
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_17, True)
            local_t2p_l90_7eadb0def4_18 = value_18
            value_20 = local_t2p_l90_7eadb0def4_18
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "call", True)
            local_t2p_l91_73f9084c56_21 = value_21
            value_23 = local_t2p_l84_b80febd6a6_0
            value_24 = local_t2p_l87_b8501ed3b0_3
            value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 1.0, True)
            value_26 = fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, value_23, value_25, True)
            local_t2p_l92_887e886a3b_26 = value_26
            value_28 = local_t2p_l91_73f9084c56_21
            value_29 = local_t2p_l90_7eadb0def4_18
            value_30 = local_t2p_l86_e42fdd540d_2
            value_31 = _Cell(value_30)
            value_32 = local_t2p_l88_53a4f681e3_8
            value_33 = _Cell(value_32)
            value_34 = local_t2p_l92_887e886a3b_26
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_31, value_33, value_35], 3)
            local_t2p_l93_bae8f70828_36 = _Cell(value_36)
            value_38 = local_t2p_l93_bae8f70828_36
            value_39 = value_38
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_39, "(intermediate value)(intermediate value)(intermediate value).call", True, True)
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
            value_42 = not (value_41)
            if value_42:
                value_43 = local_t2p_l88_53a4f681e3_8
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43, True)
                value_45 = "Failed to register protocol: " + value_44
                value_46 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_45, True)
                return value_46
            else:
                pass
            value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_47
        else:
            pass
        value_48 = local_t2p_l85_d19e62c43f_1
        value_49 = value_48 == "unhandle"
        if value_49:
            value_50 = local_t2p_l86_e42fdd540d_2
            value_51 = local_t2p_l89_8ab40717a2_11
            if value_51:
                value_52 = "uninterceptProtocol"
            else:
                value_52 = "unregisterProtocol"
            value_53 = local_t2p_l88_53a4f681e3_8
            value_54 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_50, value_52, value_53, "(intermediate value)(intermediate value)(intermediate value).call", True)
            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
            value_56 = not (value_55)
            value_57 = value_56
            if value_56:
                value_58 = local_t2p_l86_e42fdd540d_2
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "unregisterSource", True)
                value_60 = local_t2p_l86_e42fdd540d_2
                value_61 = local_t2p_l88_53a4f681e3_8
                value_62 = _Cell(value_61)
                value_63 = _Vector([value_62], 1)
                local_t2p_l94_457d2acd90_63 = _Cell(value_63)
                value_65 = local_t2p_l94_457d2acd90_63
                value_66 = value_65
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_59, value_60, value_66, "this.unregisterSource", True, True)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
                value_69 = not (value_68)
                value_57 = value_69
            if value_57:
                value_70 = local_t2p_l88_53a4f681e3_8
                value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_70, True)
                value_72 = "Failed to unhandle protocol: " + value_71
                value_73 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_72, True)
                return value_73
            else:
                pass
            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_74
        else:
            pass
        value_75 = local_t2p_l86_e42fdd540d_2
        value_76 = local_t2p_l89_8ab40717a2_11
        if value_76:
            value_77 = "isProtocolIntercepted"
        else:
            value_77 = "isProtocolRegistered"
        value_78 = local_t2p_l88_53a4f681e3_8
        value_79 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_75, value_77, value_78, "(intermediate value)(intermediate value)(intermediate value).call", True)
        local_t2p_l95_83189293b8_79 = value_79
        value_81 = local_t2p_l95_83189293b8_79
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_84 = local_t2p_l95_83189293b8_79
            value_83 = value_84
        else:
            value_85 = local_t2p_l86_e42fdd540d_2
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "getSource", True)
            value_87 = local_t2p_l86_e42fdd540d_2
            value_88 = local_t2p_l88_53a4f681e3_8
            value_89 = _Cell(value_88)
            value_90 = _Vector([value_89], 1)
            local_t2p_l96_15cb31a92e_90 = _Cell(value_90)
            value_92 = local_t2p_l96_15cb31a92e_90
            value_93 = value_92
            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_87, value_93, "this.getSource", True, True)
            value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_94, value_95, True)
            value_97 = not (value_96)
            value_98 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_97, True)
            value_83 = value_98
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = False
def fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
        local_t2p_l98_fb80d8a83a_1 = local_t2p_l98_fb80d8a83a_1._value if not local_t2p_l98_fb80d8a83a_1._state else local_t2p_l98_fb80d8a83a_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a, unit_1827dcb0993c, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = True
    try:
        value_3 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state)
        local_t2p_l99_92f082e013_3 = value_3
        local_t2p_l100_b145b592de_4 = 0.0
        while True:
            value_6 = local_t2p_l100_b145b592de_4
            value_7 = local_t2p_l99_92f082e013_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l99_92f082e013_3
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l100_b145b592de_4
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l97_710aa6b62f_0
                value_23 = value_21 == value_22
                if value_23:
                    value_24 = local_t2p_l99_92f082e013_3
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l100_b145b592de_4
                    value_27 = value_26
                    if math.isnan(value_27):
                        value_27 = 0
                    elif math.isinf(value_27):
                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                    else:
                        value_27 = int(value_27)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    if value_28 < 0 or value_28 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_29 = value_25.cells[value_28]
                    value_29 = value_29._value if not value_29._state else value_29.get()
                    value_30 = local_t2p_l98_fb80d8a83a_1
                    value_31 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_29, value_30, True)
                    return value_31
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l100_b145b592de_4
                value_33 = value_32 + 1.0
                local_t2p_l100_b145b592de_4 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = local_t2p_l97_710aa6b62f_0
        value_35 = "t2p: protocol native metadata absent: " + value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b, unit_1827dcb0993c, unit_232313f05355, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d0555a11aee2, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = True
    try:
        value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_5, True)
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_6, True)
        local_t2p_l103_c6600a5705_7 = value_7
        value_9 = local_t2p_l103_c6600a5705_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_10, True)
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11, True)
        local_t2p_l104_7e36effbcb_12 = value_12
        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l105_94afa48e74_14 = value_14
        value_16 = local_t2p_l104_7e36effbcb_12
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_16, value_17, True)
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_18, True)
        local_t2p_l106_ce297db04e_19 = value_19
        value_21 = local_t2p_l105_94afa48e74_14
        value_22 = local_t2p_l106_ce297db04e_19
        value_23 = local_t2p_l104_7e36effbcb_12
        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_25 = local_t2p_l102_cfdbf1cea5_1
        value_26 = local_t2p_l101_11840e347f_0
        value_27 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
        value_28 = local_t2p_l102_cfdbf1cea5_1
        value_29 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_28, True)
        value_30 = _Vector([], 0)
        local_t2p_l107_4e12ac27c8_30 = _Cell(value_30)
        value_32 = local_t2p_l107_4e12ac27c8_30
        value_33 = value_32
        value_34 = local_t2p_l106_ce297db04e_19
        value_35 = _Vector([], 0)
        local_t2p_l108_d9cd7b3475_35 = _Cell(value_35)
        value_37 = local_t2p_l108_d9cd7b3475_35
        value_38 = value_37
        value_39 = Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_34, value_38)
        local_t2p_l109_9cb708f1bd_39 = _Cell(value_39)
        value_41 = local_t2p_l109_9cb708f1bd_39
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l110_ea352cdc7a_44 = _Cell(value_44)
        value_46 = local_t2p_l110_ea352cdc7a_44
        value_47 = value_46
        value_48 = local_t2p_l106_ce297db04e_19
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, capture0)
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _storage._copy_e18b50ad06c684(value_51, True)
                value_53 = _Cell(value_52)
                return value_50(value_53)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7), (state, capture0,))
        value_54 = value_50(value_49)
        value_55 = Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_29, value_33, value_47, value_54, True)
        local_t2p_l111_90fcc95819_55 = _Cell(value_55)
        value_57 = local_t2p_l111_90fcc95819_55
        value_58 = value_57
        local_t2p_l112_d2555c70f0_58 = value_58
        value_60 = None
        try:
            value_62 = local_t2p_l112_d2555c70f0_58
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_61 = value_63
        except PortableFault as value_64:
            value_60 = value_64
            value_61 = None
        value_65 = local_t2p_l106_ce297db04e_19
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l112_d2555c70f0_58
        value_68 = _Cell(value_67)
        def value_69(capture0, capture1):
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, capture0, capture1)
            def clone():
                value_70 = capture0._value if not capture0._state else capture0.get()
                value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                value_72 = _Cell(value_71)
                value_73 = capture1._value if not capture1._state else capture1.get()
                value_74 = _Cell(value_73)
                return value_69(value_72, value_74)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3), (state, capture0, capture1,))
        value_75 = value_69(value_66, value_68)
        if value_60 is not None:
            raise value_60
        value_61._cell(10).value = value_75
        value_76 = local_t2p_l106_ce297db04e_19
        value_77 = value_76.tag
        value_78 = value_77 == 7
        if value_78:
            value_79 = None
            try:
                value_81 = local_t2p_l106_ce297db04e_19
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_80 = value_83
            except PortableFault as value_84:
                value_79 = value_84
                value_80 = None
            if value_79 is not None:
                raise value_79
            value_80._cell(10).value = True
        else:
            pass
        def value_85():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_85()
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa), (state, ))
        value_86 = value_85()
        value_87 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, "Protocol.base.constructor", value_86, True)
        local_t2p_l113_2af19f2002_87 = value_87
        value_89 = local_t2p_l103_c6600a5705_7
        value_90 = local_t2p_l113_2af19f2002_87
        value_91 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_89, "constructor", value_90, False, True, True, True)
        value_92 = local_t2p_l113_2af19f2002_87
        value_93 = value_92.tag
        value_94 = value_93 == 7
        if value_94:
            local_t2p_l114_c1b047f1d0_94 = 0.0
            while True:
                value_96 = local_t2p_l114_c1b047f1d0_94
                value_97 = local_t2p_l113_2af19f2002_87
                if value_97.tag != 7:
                    raise PortableFault(1, None)
                value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = len(value_101.cells)
                value_103 = int(value_102) & ((1 << 64) - 1)
                value_104 = float(value_103)
                value_105 = value_96 < value_104
                value_106 = value_105
                if not value_106:
                    break
                try:
                    value_107 = local_t2p_l113_2af19f2002_87
                    if value_107.tag != 7:
                        raise PortableFault(1, None)
                    value_108 = (value_107._payload[0] if type(value_107._payload) is tuple else value_107._payload[0].get())
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108._value if not value_108._state else value_108.get()
                    value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = local_t2p_l114_c1b047f1d0_94
                    value_113 = value_112
                    if math.isnan(value_113):
                        value_113 = 0
                    elif math.isinf(value_113):
                        value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                    else:
                        value_113 = int(value_113)
                    value_114 = int(value_113) & ((1 << 64) - 1)
                    if value_114 < 0 or value_114 >= len(value_111.cells):
                        raise PortableFault(1, None)
                    value_115 = value_111.cells[value_114]
                    value_115 = value_115._value if not value_115._state else value_115.get()
                    local_t2p_l115_7d3eede67d_115 = value_115
                    value_117 = local_t2p_l115_7d3eede67d_115
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                    local_t2p_l116_1b5eaeac14_119 = value_119
                    value_121 = local_t2p_l116_1b5eaeac14_119
                    value_122 = value_121.tag
                    value_123 = value_122 == 4
                    value_124 = value_123
                    if value_123:
                        value_125 = local_t2p_l116_1b5eaeac14_119
                        if value_125.tag != 4:
                            raise PortableFault(1, None)
                        value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                        value_127 = value_126 == "prototype"
                        value_124 = value_127
                    if value_124:
                        value_128 = None
                        try:
                            value_130 = local_t2p_l115_7d3eede67d_115
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130._value if not value_130._state else value_130.get()
                            value_129 = value_131
                        except PortableFault as value_132:
                            value_128 = value_132
                            value_129 = None
                        if value_128 is not None:
                            raise value_128
                        value_129._cell(8).value = "native Protocol ancestor prototype needs its template protocol"
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_133 = local_t2p_l114_c1b047f1d0_94
                    value_134 = value_133 + 1.0
                    local_t2p_l114_c1b047f1d0_94 = value_134
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_135 = None
        try:
            value_137 = local_t2p_l112_d2555c70f0_58
            if value_137 is None:
                raise PortableFault(1, None)
            value_138 = value_137._value if not value_137._state else value_137.get()
            value_136 = value_138
        except PortableFault as value_139:
            value_135 = value_139
            value_136 = None
        def value_140():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_140()
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb), (state, ))
        value_141 = value_140()
        value_142 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, "Protocol", value_141, True)
        if value_135 is not None:
            raise value_135
        value_136._cell(3).value = value_142
        value_143 = local_t2p_l112_d2555c70f0_58
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143._value if not value_143._state else value_143.get()
        value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
        value_146 = local_t2p_l104_7e36effbcb_12
        value_147 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_145, "prototype", value_146, False, True, False, True)
        value_148 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state)
        local_t2p_l117_eddef7ff3e_148 = value_148
        local_t2p_l118_0f6ac37989_149 = 0.0
        while True:
            value_151 = local_t2p_l118_0f6ac37989_149
            value_152 = local_t2p_l117_eddef7ff3e_148
            if value_152 is None:
                raise PortableFault(1, None)
            value_153 = value_152._value if not value_152._state else value_152.get()
            value_154 = len(value_153.cells)
            value_155 = int(value_154) & ((1 << 64) - 1)
            value_156 = float(value_155)
            value_157 = value_151 < value_156
            value_158 = value_157
            if not value_158:
                break
            try:
                value_159 = local_t2p_l117_eddef7ff3e_148
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159._value if not value_159._state else value_159.get()
                value_161 = local_t2p_l118_0f6ac37989_149
                value_162 = value_161
                if math.isnan(value_162):
                    value_162 = 0
                elif math.isinf(value_162):
                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                else:
                    value_162 = int(value_162)
                value_163 = int(value_162) & ((1 << 64) - 1)
                if value_163 < 0 or value_163 >= len(value_160.cells):
                    raise PortableFault(1, None)
                value_164 = value_160.cells[value_163]
                value_164 = value_164._value if not value_164._state else value_164.get()
                local_t2p_l119_ee62bc8e3f_164 = value_164
                value_166 = local_t2p_l119_ee62bc8e3f_164
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166._value if not value_166._state else value_166.get()
                value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
                local_t2p_l120_83e9545801_168 = value_168
                value_170 = local_t2p_l119_ee62bc8e3f_164
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170._value if not value_170._state else value_170.get()
                value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                value_173 = value_172 == "Protocol.prototype"
                if value_173:
                    value_174 = local_t2p_l120_83e9545801_168
                    value_175 = value_174 == "constructor"
                    if value_175:
                        value_177 = local_t2p_l112_d2555c70f0_58
                        if value_177 is None:
                            raise PortableFault(1, None)
                        value_178 = value_177._value if not value_177._state else value_177.get()
                        value_179 = (value_178._fields[3].get() if value_178._addressed & (1 << 3) else value_178._fields[3])
                        value_176 = value_179
                    else:
                        value_180 = local_t2p_l120_83e9545801_168
                        value_181 = "Protocol.prototype." + value_180
                        value_182 = local_t2p_l112_d2555c70f0_58
                        value_183 = _Cell(value_182)
                        value_184 = local_t2p_l120_83e9545801_168
                        value_185 = _Cell(value_184)
                        def value_186(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_187 = capture0._value if not capture0._state else capture0.get()
                                value_188 = _Cell(value_187)
                                value_189 = capture1._value if not capture1._state else capture1.get()
                                value_190 = _Cell(value_189)
                                return value_186(value_188, value_190)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a), (state, capture0, capture1,))
                        value_191 = value_186(value_183, value_185)
                        value_192 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_181, value_191, True)
                        value_176 = value_192
                    local_t2p_l121_e79894b9e9_192 = value_176
                    value_194 = local_t2p_l104_7e36effbcb_12
                    value_195 = local_t2p_l120_83e9545801_168
                    value_196 = local_t2p_l121_e79894b9e9_192
                    value_197 = local_t2p_l119_ee62bc8e3f_164
                    if value_197 is None:
                        raise PortableFault(1, None)
                    value_198 = value_197._value if not value_197._state else value_197.get()
                    value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                    value_200 = local_t2p_l119_ee62bc8e3f_164
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200._value if not value_200._state else value_200.get()
                    value_202 = (value_201._fields[4].get() if value_201._addressed & (1 << 4) else value_201._fields[4])
                    value_203 = local_t2p_l119_ee62bc8e3f_164
                    if value_203 is None:
                        raise PortableFault(1, None)
                    value_204 = value_203._value if not value_203._state else value_203.get()
                    value_205 = (value_204._fields[3].get() if value_204._addressed & (1 << 3) else value_204._fields[3])
                    value_206 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_194, value_195, value_196, value_199, value_202, value_205, True)
                else:
                    pass
                value_207 = local_t2p_l119_ee62bc8e3f_164
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207._value if not value_207._state else value_207.get()
                value_209 = (value_208._fields[0].get() if value_208._addressed & (1 << 0) else value_208._fields[0])
                value_210 = value_209 == "protocol"
                if value_210:
                    value_211 = local_t2p_l120_83e9545801_168
                    value_212 = "protocol." + value_211
                    value_213 = local_t2p_l112_d2555c70f0_58
                    value_214 = _Cell(value_213)
                    value_215 = local_t2p_l120_83e9545801_168
                    value_216 = _Cell(value_215)
                    def value_217(capture0, capture1):
                        def invoke(argument2, argument3, argument4, argument5):
                            return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                        def clone():
                            value_218 = capture0._value if not capture0._state else capture0.get()
                            value_219 = _Cell(value_218)
                            value_220 = capture1._value if not capture1._state else capture1.get()
                            value_221 = _Cell(value_220)
                            return value_217(value_219, value_221)
                        return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76), (state, capture0, capture1,))
                    value_222 = value_217(value_214, value_216)
                    value_223 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_212, value_222, True)
                    local_t2p_l122_6062ad4e09_223 = value_223
                    value_225 = local_t2p_l105_94afa48e74_14
                    value_226 = local_t2p_l120_83e9545801_168
                    value_227 = local_t2p_l122_6062ad4e09_223
                    value_228 = local_t2p_l119_ee62bc8e3f_164
                    if value_228 is None:
                        raise PortableFault(1, None)
                    value_229 = value_228._value if not value_228._state else value_228.get()
                    value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                    value_231 = local_t2p_l119_ee62bc8e3f_164
                    if value_231 is None:
                        raise PortableFault(1, None)
                    value_232 = value_231._value if not value_231._state else value_231.get()
                    value_233 = (value_232._fields[4].get() if value_232._addressed & (1 << 4) else value_232._fields[4])
                    value_234 = local_t2p_l119_ee62bc8e3f_164
                    if value_234 is None:
                        raise PortableFault(1, None)
                    value_235 = value_234._value if not value_234._state else value_234.get()
                    value_236 = (value_235._fields[3].get() if value_235._addressed & (1 << 3) else value_235._fields[3])
                    value_237 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_225, value_226, value_227, value_230, value_233, value_236, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_238 = local_t2p_l118_0f6ac37989_149
                value_239 = value_238 + 1.0
                local_t2p_l118_0f6ac37989_149 = value_239
            except _Continue:
                continue
            except _Break:
                break
        value_240 = local_t2p_l112_d2555c70f0_58
        return value_240
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
        local_t2p_l124_90f030d837_1 = local_t2p_l124_90f030d837_1._value if not local_t2p_l124_90f030d837_1._state else local_t2p_l124_90f030d837_1.get()
    try:
        value_3 = local_t2p_l123_b768544202_0
        value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l123_b768544202_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l124_90f030d837_1
        if value_5 is not None:
            raise value_5
        value_6._cell(6).value = value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
        local_t2p_l126_a538c967b7_1 = local_t2p_l126_a538c967b7_1._value if not local_t2p_l126_a538c967b7_1._state else local_t2p_l126_a538c967b7_1.get()
    try:
        value_3 = local_t2p_l125_dfc203f750_0
        value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l125_dfc203f750_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l126_a538c967b7_1
        if value_5 is not None:
            raise value_5
        value_6._cell(7).value = value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
        local_t2p_l129_56603719a4_2 = local_t2p_l129_56603719a4_2._value if not local_t2p_l129_56603719a4_2._state else local_t2p_l129_56603719a4_2.get()
        local_t2p_l130_57da4bd172_3 = local_t2p_l130_57da4bd172_3._value if not local_t2p_l130_57da4bd172_3._state else local_t2p_l130_57da4bd172_3.get()
        local_t2p_l131_8161343142_4 = local_t2p_l131_8161343142_4._value if not local_t2p_l131_8161343142_4._state else local_t2p_l131_8161343142_4.get()
    try:
        value_6 = local_t2p_l127_ca7e0756c7_0
        value_7 = local_t2p_l127_ca7e0756c7_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = local_t2p_l128_3a025aedb1_1
        value_11 = local_t2p_l129_56603719a4_2
        value_12 = local_t2p_l130_57da4bd172_3
        value_13 = local_t2p_l131_8161343142_4
        value_14 = fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, value_6, value_9, value_10, value_11, value_12, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, local_t2p_l132_5f21fb8a24_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = True
    try:
        value_2 = local_t2p_l132_5f21fb8a24_0
        value_3 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_2, True)
        value_4 = local_t2p_l132_5f21fb8a24_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_7, True)
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_8, True)
        local_t2p_l133_93c8fd8dd5_9 = value_9
        value_11 = local_t2p_l133_93c8fd8dd5_9
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = None
            try:
                value_16 = local_t2p_l133_93c8fd8dd5_9
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_15 = value_18
            except PortableFault as value_19:
                value_14 = value_19
                value_15 = None
            if value_14 is not None:
                raise value_14
            value_15._cell(10).value = True
        else:
            pass
        value_20 = local_t2p_l132_5f21fb8a24_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[9].get() if value_21._addressed & (1 << 9) else value_21._fields[9])
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = local_t2p_l133_93c8fd8dd5_9
        value_25 = _Vector([], 0)
        local_t2p_l134_a802cd0be7_25 = _Cell(value_25)
        value_27 = local_t2p_l134_a802cd0be7_25
        value_28 = value_27
        value_29 = Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_24, value_28)
        local_t2p_l135_096085a258_29 = _Cell(value_29)
        value_31 = local_t2p_l135_096085a258_29
        value_32 = value_31
        value_33 = value_23.capacity
        try:
            value_23.cells.append(_Cell(value_32))
            value_34 = len(value_23.cells)
            value_23.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
            if value_23.capacity != value_33:
                value_23.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_35 = local_t2p_l133_93c8fd8dd5_9
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l138_ca7e7b6362_2 = local_t2p_l138_ca7e7b6362_2._value if not local_t2p_l138_ca7e7b6362_2._state else local_t2p_l138_ca7e7b6362_2.get()
        local_t2p_l139_5521bc3a57_3 = local_t2p_l139_5521bc3a57_3._value if not local_t2p_l139_5521bc3a57_3._state else local_t2p_l139_5521bc3a57_3.get()
        local_t2p_l140_e536a2cffc_4 = local_t2p_l140_e536a2cffc_4._value if not local_t2p_l140_e536a2cffc_4._state else local_t2p_l140_e536a2cffc_4.get()
        local_t2p_l141_870182163f_5 = local_t2p_l141_870182163f_5._value if not local_t2p_l141_870182163f_5._state else local_t2p_l141_870182163f_5.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = True
    try:
        value_7 = local_t2p_l136_ae846fa7aa_0
        value_8 = local_t2p_l137_81d478ef98_1
        value_9 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_7, value_8, True)
        local_t2p_l142_7614050236_9 = value_9
        value_11 = local_t2p_l142_7614050236_9
        value_12 = local_t2p_l138_ca7e7b6362_2
        value_13 = local_t2p_l139_5521bc3a57_3
        value_14 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_11, value_12, value_13, True)
        local_t2p_l143_6d81c35155_14 = value_14
        value_16 = local_t2p_l143_6d81c35155_14
        value_17 = value_16 < 0.0
        if value_17:
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native protocol request has no selected handler", True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l142_7614050236_9
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = local_t2p_l143_6d81c35155_14
        value_24 = value_23
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        if value_25 < 0 or value_25 >= len(value_22.cells):
            raise PortableFault(1, None)
        value_26 = value_22.cells[value_25]
        value_26 = value_26._value if not value_26._state else value_26.get()
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
        local_t2p_l144_afba9a0f90_28 = value_28
        value_30 = local_t2p_l136_ae846fa7aa_0
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
        value_35 = local_t2p_l140_e536a2cffc_4
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l141_870182163f_5
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l144_afba9a0f90_28
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, capture0, capture1, capture2)
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                return value_41(value_44, value_47, value_50)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631), (state, capture0, capture1, capture2,))
        value_51 = value_41(value_36, value_38, value_40)
        if value_34 is None:
            raise PortableFault(1, None)
        value_52 = value_34.invoke(value_51)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, local_t2p_l145_0cd52f4c23_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0, unit_d0555a11aee2
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = True
    try:
        value_2 = local_t2p_l145_0cd52f4c23_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l145_0cd52f4c23_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(11).value = False
        value_13 = None
        try:
            value_15 = local_t2p_l145_0cd52f4c23_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = _Vector([], 0)
        local_t2p_l146_e0c98ecf34_18 = _Cell(value_18)
        value_20 = local_t2p_l146_e0c98ecf34_18
        value_21 = value_20
        if value_13 is not None:
            raise value_13
        value_14._cell(9).value = value_21
        value_22 = None
        try:
            value_24 = local_t2p_l145_0cd52f4c23_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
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
        value_28 = value_27()
        if value_22 is not None:
            raise value_22
        value_23._cell(10).value = value_28
        value_29 = local_t2p_l145_0cd52f4c23_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
        local_t2p_l147_f90dc91665_31 = value_31
        value_33 = None
        try:
            value_35 = local_t2p_l145_0cd52f4c23_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        value_38 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
        if value_33 is not None:
            raise value_33
        value_34._cell(6).value = value_38
        value_39 = None
        try:
            value_41 = local_t2p_l145_0cd52f4c23_0
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_40 = value_42
        except PortableFault as value_43:
            value_39 = value_43
            value_40 = None
        value_44 = local_t2p_l145_0cd52f4c23_0
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
        value_47 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_46, True)
        if value_39 is not None:
            raise value_39
        value_40._cell(7).value = value_47
        value_48 = local_t2p_l147_f90dc91665_31
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke():
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, capture0)
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6), (state, capture0,))
        value_53 = value_50(value_49)
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c"
    try:
        value_1 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, local_t2p_l148_6d4368a803_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6"
    try:
        value_2 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43"
    if not _by_value:
        local_t2p_l149_a3697c3e83_0 = local_t2p_l149_a3697c3e83_0._value if not local_t2p_l149_a3697c3e83_0._state else local_t2p_l149_a3697c3e83_0.get()
        local_t2p_l150_e87f8ce08f_1 = local_t2p_l150_e87f8ce08f_1._value if not local_t2p_l150_e87f8ce08f_1._state else local_t2p_l150_e87f8ce08f_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = True
    try:
        value_3 = local_t2p_l149_a3697c3e83_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_7 = local_t2p_l150_e87f8ce08f_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l151_9fc4f6207a_9 = _Cell(value_9)
        value_11 = local_t2p_l151_9fc4f6207a_9
        value_12 = value_11
        value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, local_t2p_l156_cfe87aebb9_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
        local_t2p_l154_d6377fcd0c_2 = local_t2p_l154_d6377fcd0c_2._value if not local_t2p_l154_d6377fcd0c_2._state else local_t2p_l154_d6377fcd0c_2.get()
        local_t2p_l155_a896252f35_3 = local_t2p_l155_a896252f35_3._value if not local_t2p_l155_a896252f35_3._state else local_t2p_l155_a896252f35_3.get()
        local_t2p_l156_cfe87aebb9_4 = local_t2p_l156_cfe87aebb9_4._value if not local_t2p_l156_cfe87aebb9_4._state else local_t2p_l156_cfe87aebb9_4.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = True
    try:
        value_6 = local_t2p_l152_3241db987f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[11].get() if value_7._addressed & (1 << 11) else value_7._fields[11])
        value_9 = not (value_8)
        if value_9:
            value_10 = local_t2p_l155_a896252f35_3
            value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_10 is None:
                raise PortableFault(1, None)
            value_12 = value_10.invoke(value_11)
            raise _Return(None)
        else:
            pass
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l152_3241db987f_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                value_20 = local_t2p_l156_cfe87aebb9_4
                if value_19 is None:
                    raise PortableFault(1, None)
                value_21 = value_19.invoke(value_20)
                value_22 = local_t2p_l152_3241db987f_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
                if value_24:
                    value_25 = local_t2p_l154_d6377fcd0c_2
                    value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_27 = -(9.0)
                    value_28 = fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, value_27, True)
                    value_29 = _Cell(value_28)
                    value_30 = _Vector([value_29], 1)
                    local_t2p_l157_50fb04dc1b_30 = _Cell(value_30)
                    value_32 = local_t2p_l157_50fb04dc1b_30
                    value_33 = value_32
                    value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_26, value_33, True)
                else:
                    pass
                value_35 = local_t2p_l155_a896252f35_3
                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_37 = value_35.invoke(value_36)
            except _Thrown as value_14:
                if value_14.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l158_d72a5b5a82_37 = _Cell(value_14.value)
                    value_39 = local_t2p_l153_32630c5be0_1
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_43 = local_t2p_l158_d72a5b5a82_37._value if not local_t2p_l158_d72a5b5a82_37._state else local_t2p_l158_d72a5b5a82_37.get()
                    value_44 = _Cell(value_43)
                    value_45 = _Vector([value_44], 1)
                    local_t2p_l159_6525af1b89_45 = _Cell(value_45)
                    value_47 = local_t2p_l159_6525af1b89_45
                    value_48 = value_47
                    value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_41, value_42, value_48, True)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
        local_t2p_l161_56399994a4_1 = local_t2p_l161_56399994a4_1._value if not local_t2p_l161_56399994a4_1._state else local_t2p_l161_56399994a4_1.get()
    try:
        value_3 = local_t2p_l160_dba3228c45_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        if value_5:
            value_7 = local_t2p_l160_dba3228c45_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
            value_12 = local_t2p_l161_56399994a4_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_13 = value_11.invoke(value_12)
            value_6 = value_13
        else:
            value_14 = local_t2p_l161_56399994a4_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14.invoke()
            value_6 = value_15
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l166_17780fbaaa_4, local_t2p_l167_539316a31d_5, local_t2p_l168_b0cb593167_6, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
        local_t2p_l164_eedf7b2887_2 = local_t2p_l164_eedf7b2887_2._value if not local_t2p_l164_eedf7b2887_2._state else local_t2p_l164_eedf7b2887_2.get()
        local_t2p_l165_e9f40e69ab_3 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
        local_t2p_l166_17780fbaaa_4 = local_t2p_l166_17780fbaaa_4._value if not local_t2p_l166_17780fbaaa_4._state else local_t2p_l166_17780fbaaa_4.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = True
    try:
        value_8 = local_t2p_l162_8080691cd2_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
        value_11 = not (value_10)
        if value_11:
            value_12 = local_t2p_l164_eedf7b2887_2
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_12 is None:
                raise PortableFault(1, None)
            value_14 = value_12.invoke(value_13)
            value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_15)
        else:
            pass
        value_16 = None
        try:
            try:
                value_18 = local_t2p_l162_8080691cd2_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                value_23 = local_t2p_l166_17780fbaaa_4
                if value_22 is None:
                    raise PortableFault(1, None)
                value_24 = value_22.invoke(value_23)
                local_t2p_l169_cfb1510321_24 = value_24
                value_26 = local_t2p_l162_8080691cd2_0
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[11].get() if value_27._addressed & (1 << 11) else value_27._fields[11])
                if value_28:
                    value_29 = local_t2p_l163_2b47db7f96_1
                    value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    def value_31():
                        nonlocal local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l166_17780fbaaa_4
                        value_32 = local_t2p_l169_cfb1510321_24
                        value_33 = _Cell(value_32)
                        value_34 = _Vector([value_33], 1)
                        local_t2p_l170_ee05324780_34 = _Cell(value_34)
                        value_36 = local_t2p_l170_ee05324780_34
                        value_37 = value_36
                        return value_37
                    value_38 = value_31()
                    value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_30, value_38, True)
                else:
                    pass
                value_40 = local_t2p_l164_eedf7b2887_2
                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_42 = value_40.invoke(value_41)
            except _Thrown as value_17:
                if value_17.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l171_a234491217_42 = _Cell(value_17.value)
                    value_44 = local_t2p_l165_e9f40e69ab_3
                    value_45 = local_t2p_l171_a234491217_42._value if not local_t2p_l171_a234491217_42._state else local_t2p_l171_a234491217_42.get()
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_46 = value_44.invoke(value_45)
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
        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_47)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e"
    if not _by_value:
        local_t2p_l172_329f1406cf_0 = local_t2p_l172_329f1406cf_0._value if not local_t2p_l172_329f1406cf_0._state else local_t2p_l172_329f1406cf_0.get()
        local_t2p_l174_40543aba3e_2 = local_t2p_l174_40543aba3e_2._value if not local_t2p_l174_40543aba3e_2._state else local_t2p_l174_40543aba3e_2.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = True
    try:
        value_4 = local_t2p_l172_329f1406cf_0
        value_5 = local_t2p_l174_40543aba3e_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(value_6)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l180_1b5db7117d_5, local_t2p_l181_d33c509333_6, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l177_6943ff4e80_2 = local_t2p_l177_6943ff4e80_2._value if not local_t2p_l177_6943ff4e80_2._state else local_t2p_l177_6943ff4e80_2.get()
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
        local_t2p_l179_3f91bb9e57_4 = local_t2p_l179_3f91bb9e57_4._value if not local_t2p_l179_3f91bb9e57_4._state else local_t2p_l179_3f91bb9e57_4.get()
        local_t2p_l181_d33c509333_6 = local_t2p_l181_d33c509333_6._value if not local_t2p_l181_d33c509333_6._state else local_t2p_l181_d33c509333_6.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = True
    try:
        value_8 = local_t2p_l175_9a4619eb6b_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
        value_11 = not (value_10)
        if value_11:
            value_12 = local_t2p_l177_6943ff4e80_2
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_12 is None:
                raise PortableFault(1, None)
            value_14 = value_12.invoke(value_13)
            value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_15)
        else:
            pass
        value_16 = None
        try:
            try:
                value_18 = local_t2p_l175_9a4619eb6b_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = local_t2p_l181_d33c509333_6
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_25 = value_22.invoke(value_24)
                local_t2p_l182_cadb927072_25 = value_25
                value_27 = local_t2p_l175_9a4619eb6b_0
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[11].get() if value_28._addressed & (1 << 11) else value_28._fields[11])
                value_30 = not (value_29)
                if value_30:
                    value_31 = local_t2p_l177_6943ff4e80_2
                    value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_33 = value_31.invoke(value_32)
                    value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    raise _Return(value_34)
                else:
                    pass
                value_35 = local_t2p_l182_cadb927072_25
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_38 = value_37 == 0.0
                if value_38:
                    value_39 = local_t2p_l177_6943ff4e80_2
                    value_40 = local_t2p_l176_e12fe5541c_1
                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    def value_42():
                        nonlocal local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l181_d33c509333_6
                        value_43 = local_t2p_l182_cadb927072_25
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                        value_46 = _Cell(value_45)
                        value_47 = _Vector([value_46], 1)
                        local_t2p_l183_c8ce4b4dfb_47 = _Cell(value_47)
                        value_49 = local_t2p_l183_c8ce4b4dfb_47
                        value_50 = value_49
                        return value_50
                    value_51 = value_42()
                    value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_41, value_51, True)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_53 = value_39.invoke(value_52)
                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    raise _Return(value_54)
                else:
                    pass
                value_55 = local_t2p_l182_cadb927072_25
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                value_58 = value_57 == 1.0
                if value_58:
                    value_59 = local_t2p_l176_e12fe5541c_1
                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    def value_61():
                        nonlocal local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l181_d33c509333_6
                        value_62 = local_t2p_l182_cadb927072_25
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                        value_65 = _Cell(value_64)
                        value_66 = _Vector([value_65], 1)
                        local_t2p_l184_b59a86a168_66 = _Cell(value_66)
                        value_68 = local_t2p_l184_b59a86a168_66
                        value_69 = value_68
                        return value_69
                    value_70 = value_61()
                    value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_59, value_60, value_70, True)
                    value_72 = local_t2p_l177_6943ff4e80_2
                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_74 = value_72.invoke(value_73)
                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    raise _Return(value_75)
                else:
                    pass
                value_76 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                local_t2p_l185_cf50a3ed13_76 = value_76
                value_78 = None
                try:
                    try:
                        def value_80():
                            nonlocal local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l181_d33c509333_6
                            value_81 = local_t2p_l185_cf50a3ed13_76
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81._value if not value_81._state else value_81.get()
                            value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                            value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            value_85 = local_t2p_l175_9a4619eb6b_0
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85._value if not value_85._state else value_85.get()
                            value_87 = (value_86._fields[7].get() if value_86._addressed & (1 << 7) else value_86._fields[7])
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87._value if not value_87._state else value_87.get()
                            value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                            value_90 = local_t2p_l182_cadb927072_25
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_91 = value_89.invoke(value_90)
                            value_92 = _Cell(value_91)
                            value_93 = _Vector([value_92], 1)
                            local_t2p_l186_9ff616a9ae_93 = _Cell(value_93)
                            value_95 = local_t2p_l186_9ff616a9ae_93
                            value_96 = value_95
                            value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_83, value_84, value_96, True)
                        value_80()
                    except _Thrown as value_79:
                        if value_79.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l187_a8ac76b31e_97 = _Cell(value_79.value)
                            value_99 = local_t2p_l185_cf50a3ed13_76
                            if value_99 is None:
                                raise PortableFault(1, None)
                            value_100 = value_99._value if not value_99._state else value_99.get()
                            value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            def value_103():
                                nonlocal local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l181_d33c509333_6
                                value_104 = local_t2p_l187_a8ac76b31e_97._value if not local_t2p_l187_a8ac76b31e_97._state else local_t2p_l187_a8ac76b31e_97.get()
                                value_105 = _Cell(value_104)
                                value_106 = _Vector([value_105], 1)
                                local_t2p_l188_42f5e9db0d_106 = _Cell(value_106)
                                value_108 = local_t2p_l188_42f5e9db0d_106
                                value_109 = value_108
                                return value_109
                            value_110 = value_103()
                            value_111 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_101, value_102, value_110, True)
                        else:
                            raise
                except BaseException as value_79:
                    value_78 = value_79
                if not isinstance(value_78, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_78):
                            pass
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
                value_112 = local_t2p_l185_cf50a3ed13_76
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                value_115 = local_t2p_l175_9a4619eb6b_0
                value_116 = _Cell(value_115)
                value_117 = local_t2p_l176_e12fe5541c_1
                value_118 = _Cell(value_117)
                value_119 = local_t2p_l177_6943ff4e80_2
                value_120 = _Cell(value_119)
                value_121 = local_t2p_l178_3fae759af4_3
                value_122 = _Cell(value_121)
                value_123 = local_t2p_l182_cadb927072_25
                value_124 = _Cell(value_123)
                def value_125(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_126 = capture0._value if not capture0._state else capture0.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture1._value if not capture1._state else capture1.get()
                        value_129 = _storage._copy_e18b50ad06c684(value_128, True)
                        value_130 = _Cell(value_129)
                        value_131 = capture2._value if not capture2._state else capture2.get()
                        value_132 = value_131.clone() if value_131 is not None else None
                        value_133 = _Cell(value_132)
                        value_134 = capture3._value if not capture3._state else capture3.get()
                        value_135 = value_134.clone() if value_134 is not None else None
                        value_136 = _Cell(value_135)
                        value_137 = capture4._value if not capture4._state else capture4.get()
                        value_138 = _Cell(value_137)
                        return value_125(value_127, value_130, value_133, value_136, value_138)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d), (state, capture0, capture1, capture2, capture3, capture4,))
                value_139 = value_125(value_116, value_118, value_120, value_122, value_124)
                value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_139, True)
                value_141 = local_t2p_l178_3fae759af4_3
                value_142 = _Cell(value_141)
                def value_143(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_144 = capture0._value if not capture0._state else capture0.get()
                        value_145 = value_144.clone() if value_144 is not None else None
                        value_146 = _Cell(value_145)
                        return value_143(value_146)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e), (state, capture0,))
                value_147 = value_143(value_142)
                value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_147, True)
                value_149 = local_t2p_l179_3f91bb9e57_4
                value_150 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_114, value_140, value_148, value_149, True)
            except _Thrown as value_17:
                if value_17.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l189_8a5c294126_150 = _Cell(value_17.value)
                    value_152 = local_t2p_l178_3fae759af4_3
                    value_153 = local_t2p_l189_8a5c294126_150._value if not local_t2p_l189_8a5c294126_150._state else local_t2p_l189_8a5c294126_150.get()
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_154 = value_152.invoke(value_153)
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
        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_155)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l192_b4c235048b_2 = local_t2p_l192_b4c235048b_2._value if not local_t2p_l192_b4c235048b_2._state else local_t2p_l192_b4c235048b_2.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = True
    try:
        value_4 = local_t2p_l190_f685e4f0ec_0
        value_5 = local_t2p_l192_b4c235048b_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(value_6)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3, local_t2p_l197_205f8a75d2_4, local_t2p_l198_da5bf2b888_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222"
    if not _by_value:
        local_t2p_l193_447a231ebb_0 = local_t2p_l193_447a231ebb_0._value if not local_t2p_l193_447a231ebb_0._state else local_t2p_l193_447a231ebb_0.get()
        local_t2p_l194_cfeac37c04_1 = local_t2p_l194_cfeac37c04_1._value if not local_t2p_l194_cfeac37c04_1._state else local_t2p_l194_cfeac37c04_1.get()
        local_t2p_l198_da5bf2b888_5 = local_t2p_l198_da5bf2b888_5._value if not local_t2p_l198_da5bf2b888_5._state else local_t2p_l198_da5bf2b888_5.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = True
    try:
        value_7 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l199_7c77063e68_7 = value_7
        value_9 = local_t2p_l198_da5bf2b888_5
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        local_t2p_l200_41909c15b8_10 = value_10
        value_12 = local_t2p_l198_da5bf2b888_5
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        local_t2p_l201_6cec617665_13 = value_13
        value_15 = local_t2p_l199_7c77063e68_7
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43), (state, capture0,))
        value_20 = value_17(value_16)
        local_t2p_l202_29620d5fd4_20 = value_20
        value_22 = local_t2p_l193_447a231ebb_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l199_7c77063e68_7
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l201_6cec617665_13
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l202_29620d5fd4_20
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                value_37 = _Cell(value_36)
                value_38 = capture3._value if not capture3._state else capture3.get()
                value_39 = value_38.clone() if value_38 is not None else None
                value_40 = _Cell(value_39)
                return value_30(value_32, value_34, value_37, value_40)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9), (state, capture0, capture1, capture2, capture3,))
        value_41 = value_30(value_23, value_25, value_27, value_29)
        local_t2p_l203_4e0e49947a_41 = value_41
        value_43 = local_t2p_l193_447a231ebb_0
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, capture0, _Cell(argument1))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_48)
        local_t2p_l204_5d2babe075_49 = _Cell(value_49)
        value_51 = local_t2p_l204_5d2babe075_49
        value_52 = value_51
        local_t2p_l205_1523613f66_52 = value_52
        value_54 = None
        try:
            try:
                value_56 = local_t2p_l193_447a231ebb_0
                value_57 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_56, True)
                value_58 = local_t2p_l193_447a231ebb_0
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[7].get() if value_59._addressed & (1 << 7) else value_59._fields[7])
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                value_63 = local_t2p_l200_41909c15b8_10
                if value_62 is None:
                    raise PortableFault(1, None)
                value_64 = value_62.invoke(value_63)
                local_t2p_l206_5d7f623191_64 = value_64
                value_66 = local_t2p_l193_447a231ebb_0
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[11].get() if value_67._addressed & (1 << 11) else value_67._fields[11])
                value_69 = not (value_68)
                if value_69:
                    value_70 = local_t2p_l202_29620d5fd4_20
                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_72 = value_70.invoke(value_71)
                    value_73 = local_t2p_l199_7c77063e68_7
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                    raise _Return(value_75)
                else:
                    pass
                value_76 = local_t2p_l194_cfeac37c04_1
                value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_78 = local_t2p_l206_5d7f623191_64
                value_79 = _Cell(value_78)
                value_80 = _Vector([value_79], 1)
                local_t2p_l207_f203ca8f52_80 = _Cell(value_80)
                value_82 = local_t2p_l207_f203ca8f52_80
                value_83 = value_82
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_76, value_77, value_83, "t", True, True)
                local_t2p_l208_22c452a454_84 = value_84
                value_86 = local_t2p_l208_22c452a454_84
                value_87 = local_t2p_l193_447a231ebb_0
                value_88 = _Cell(value_87)
                value_89 = local_t2p_l201_6cec617665_13
                value_90 = _Cell(value_89)
                value_91 = local_t2p_l202_29620d5fd4_20
                value_92 = _Cell(value_91)
                value_93 = local_t2p_l203_4e0e49947a_41
                value_94 = _Cell(value_93)
                value_95 = local_t2p_l205_1523613f66_52
                value_96 = _Cell(value_95)
                def value_97(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_98 = capture0._value if not capture0._state else capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1._value if not capture1._state else capture1.get()
                        value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                        value_102 = _Cell(value_101)
                        value_103 = capture2._value if not capture2._state else capture2.get()
                        value_104 = value_103.clone() if value_103 is not None else None
                        value_105 = _Cell(value_104)
                        value_106 = capture3._value if not capture3._state else capture3.get()
                        value_107 = value_106.clone() if value_106 is not None else None
                        value_108 = _Cell(value_107)
                        value_109 = capture4._value if not capture4._state else capture4.get()
                        value_110 = _Cell(value_109)
                        return value_97(value_99, value_102, value_105, value_108, value_110)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283), (state, capture0, capture1, capture2, capture3, capture4,))
                value_111 = value_97(value_88, value_90, value_92, value_94, value_96)
                value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_111, True)
                value_113 = local_t2p_l203_4e0e49947a_41
                value_114 = _Cell(value_113)
                def value_115(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_116 = capture0._value if not capture0._state else capture0.get()
                        value_117 = value_116.clone() if value_116 is not None else None
                        value_118 = _Cell(value_117)
                        return value_115(value_118)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5), (state, capture0,))
                value_119 = value_115(value_114)
                value_120 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_119, True)
                value_121 = local_t2p_l205_1523613f66_52
                value_122 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_86, value_112, value_120, value_121, True)
            except _Thrown as value_55:
                if value_55.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l209_724b6680cc_122 = _Cell(value_55.value)
                    value_124 = local_t2p_l203_4e0e49947a_41
                    value_125 = local_t2p_l209_724b6680cc_122._value if not local_t2p_l209_724b6680cc_122._state else local_t2p_l209_724b6680cc_122.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_126 = value_124.invoke(value_125)
                else:
                    raise
        except BaseException as value_55:
            value_54 = value_55
        if not isinstance(value_54, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_54):
                    pass
            except BaseException as value_55:
                value_54 = value_55
        if value_54 is not None:
            raise value_54
        value_127 = local_t2p_l199_7c77063e68_7
        if value_127 is None:
            raise PortableFault(1, None)
        value_128 = value_127._value if not value_127._state else value_127.get()
        value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
        raise _Return(value_129)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, local_t2p_l210_0f00f135c2_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7"
    if not _by_value:
        local_t2p_l210_0f00f135c2_0 = local_t2p_l210_0f00f135c2_0._value if not local_t2p_l210_0f00f135c2_0._state else local_t2p_l210_0f00f135c2_0.get()
    _leaf_result = None
    value_2 = local_t2p_l210_0f00f135c2_0
    _leaf_result = value_2
    return _leaf_result

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3"
    if not _by_value:
        local_t2p_l211_804722c2e7_0 = local_t2p_l211_804722c2e7_0._value if not local_t2p_l211_804722c2e7_0._state else local_t2p_l211_804722c2e7_0.get()
        local_t2p_l212_c44a312e45_1 = local_t2p_l212_c44a312e45_1._value if not local_t2p_l212_c44a312e45_1._state else local_t2p_l212_c44a312e45_1.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = True
    try:
        value_3 = local_t2p_l212_c44a312e45_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7.invoke()
        if value_8:
            value_10 = local_t2p_l211_804722c2e7_0
            value_9 = value_10
        else:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Session can only be received when app is ready", True)
            value_9 = value_11
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native Protocol ancestor construction needs its template protocol", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native Protocol construction needs its session template protocol", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a"
    if not _by_value:
        local_t2p_l221_d6c300ab65_0 = local_t2p_l221_d6c300ab65_0._value if not local_t2p_l221_d6c300ab65_0._state else local_t2p_l221_d6c300ab65_0.get()
        local_t2p_l222_6f0d581dde_1 = local_t2p_l222_6f0d581dde_1._value if not local_t2p_l222_6f0d581dde_1._state else local_t2p_l222_6f0d581dde_1.get()
        local_t2p_l225_a8efe57cb0_4 = local_t2p_l225_a8efe57cb0_4._value if not local_t2p_l225_a8efe57cb0_4._state else local_t2p_l225_a8efe57cb0_4.get()
        local_t2p_l226_6c9e9c148d_5 = local_t2p_l226_6c9e9c148d_5._value if not local_t2p_l226_6c9e9c148d_5._state else local_t2p_l226_6c9e9c148d_5.get()
    try:
        value_7 = local_t2p_l222_6f0d581dde_1
        value_8 = value_7 == "handle"
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l222_6f0d581dde_1
            value_11 = value_10 == "unhandle"
            value_9 = value_11
        value_12 = value_9
        if not value_9:
            value_13 = local_t2p_l222_6f0d581dde_1
            value_14 = value_13 == "isProtocolHandled"
            value_12 = value_14
        if value_12:
            value_16 = local_t2p_l221_d6c300ab65_0
            value_17 = local_t2p_l222_6f0d581dde_1
            value_18 = local_t2p_l225_a8efe57cb0_4
            value_19 = local_t2p_l226_6c9e9c148d_5
            value_20 = fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, value_16, value_17, value_18, value_19, True)
            value_15 = value_20
        else:
            value_21 = local_t2p_l221_d6c300ab65_0
            value_22 = local_t2p_l222_6f0d581dde_1
            value_23 = local_t2p_l225_a8efe57cb0_4
            value_24 = local_t2p_l226_6c9e9c148d_5
            value_25 = fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, value_21, value_22, value_23, value_24, True)
            value_15 = value_25
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
        local_t2p_l232_30d45adcf1_5 = local_t2p_l232_30d45adcf1_5._value if not local_t2p_l232_30d45adcf1_5._state else local_t2p_l232_30d45adcf1_5.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = True
    try:
        value_7 = local_t2p_l227_2d4d13c241_0
        value_8 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_7, True)
        value_9 = local_t2p_l228_6a7fb1bc94_1
        value_10 = value_9 == "registerSchemesAsPrivileged"
        if value_10:
            value_11 = local_t2p_l227_2d4d13c241_0
            value_12 = local_t2p_l232_30d45adcf1_5
            value_13 = fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, value_11, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l228_6a7fb1bc94_1
        value_15 = value_14 == "getStandardSchemes"
        if value_15:
            value_16 = _Vector([], 0)
            local_t2p_l233_e0ea624ee3_16 = _Cell(value_16)
            value_18 = local_t2p_l233_e0ea624ee3_16
            value_19 = value_18
            local_t2p_l234_99f8724dff_19 = value_19
            local_t2p_l235_26c22d455c_20 = 0.0
            while True:
                value_22 = local_t2p_l235_26c22d455c_20
                value_23 = local_t2p_l227_2d4d13c241_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[8].get() if value_24._addressed & (1 << 8) else value_24._fields[8])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_22 < value_29
                value_31 = value_30
                if not value_31:
                    break
                try:
                    value_32 = local_t2p_l234_99f8724dff_19
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l227_2d4d13c241_0
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[8].get() if value_35._addressed & (1 << 8) else value_35._fields[8])
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l235_26c22d455c_20
                    value_39 = value_38
                    if math.isnan(value_39):
                        value_39 = 0
                    elif math.isinf(value_39):
                        value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                    else:
                        value_39 = int(value_39)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    if value_40 < 0 or value_40 >= len(value_37.cells):
                        raise PortableFault(1, None)
                    value_41 = value_37.cells[value_40]
                    value_41 = value_41._value if not value_41._state else value_41.get()
                    value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_41, True)
                    value_43 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_42))
                        value_44 = len(value_33.cells)
                        value_33.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                        if value_33.capacity != value_43:
                            value_33.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_45 = local_t2p_l235_26c22d455c_20
                    value_46 = value_45 + 1.0
                    local_t2p_l235_26c22d455c_20 = value_46
                except _Continue:
                    continue
                except _Break:
                    break
            value_47 = local_t2p_l234_99f8724dff_19
            value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_47, True)
            return value_48
        else:
            pass
        value_49 = local_t2p_l232_30d45adcf1_5
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_49, True)
        local_t2p_l236_fe30b3e5b5_50 = value_50
        value_52 = local_t2p_l227_2d4d13c241_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[10].get() if value_53._addressed & (1 << 10) else value_53._fields[10])
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54.invoke()
        local_t2p_l237_c486ecb3d7_55 = value_55
        value_57 = local_t2p_l237_c486ecb3d7_55
        value_58 = local_t2p_l228_6a7fb1bc94_1
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, value_58, True)
        local_t2p_l238_82cc8a8f4f_59 = value_59
        value_61 = _Vector([], 0)
        local_t2p_l239_4a1fc9c484_61 = _Cell(value_61)
        value_63 = local_t2p_l239_4a1fc9c484_61
        value_64 = value_63
        local_t2p_l240_b2de68daa3_64 = value_64
        value_66 = local_t2p_l240_b2de68daa3_64
        value_67 = local_t2p_l236_fe30b3e5b5_50
        value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_66, value_67, True)
        value_69 = local_t2p_l238_82cc8a8f4f_59
        value_70 = local_t2p_l237_c486ecb3d7_55
        value_71 = local_t2p_l240_b2de68daa3_64
        value_72 = local_t2p_l228_6a7fb1bc94_1
        value_73 = "s.session.defaultSession.protocol." + value_72
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_69, value_70, value_71, value_73, True, True)
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
        local_t2p_l243_ca8ea9adc4_2 = local_t2p_l243_ca8ea9adc4_2._value if not local_t2p_l243_ca8ea9adc4_2._state else local_t2p_l243_ca8ea9adc4_2.get()
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = True
    try:
        value_4 = local_t2p_l243_ca8ea9adc4_2
        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_6 = local_t2p_l241_ea025e53d8_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l242_b6edf2537f_1
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_7, value_9], 2)
        local_t2p_l244_a1c0e986e2_10 = _Cell(value_10)
        value_12 = local_t2p_l244_a1c0e986e2_10
        value_13 = value_12
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_4, value_5, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol owner is retired", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, local_t2p_l245_2dbae27358_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
    try:
        value_2 = local_t2p_l245_2dbae27358_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4.invoke()
        return None
    except _Return as returned:
        return returned.value
