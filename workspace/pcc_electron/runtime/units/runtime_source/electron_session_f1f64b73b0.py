# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a7353657373696f6e496e7374616e63655f31313134"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_partition_2df962d37e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(2)

    @property
    def _slot_cookies_2f0030c535(self):
        return self._cell(3)

    @property
    def _slot_webRequest_6f84cb652b(self):
        return self._cell(4)

    @property
    def _slot_permissions_4fe3cdd404(self):
        return self._cell(5)

    @property
    def _slot_persistent_75b07bb3ff(self):
        return self._cell(6)

class Type_t2p_rt_electron_session_ts_JsSessionHost_9b72147fc5(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a7353657373696f6e486f73745f31333233"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_open_2348f99874(self):
        return self._cell(0)

    @property
    def _slot_created_406effb1e9(self):
        return self._cell(1)

    @property
    def _slot_storagePath_9140766420(self):
        return self._cell(2)

class Type_t2p_rt_electron_session_ts_JsElectronSes_48cdbf5ea5(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a73456c656374726f6e53657373696f6e5f31353139"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(2)

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(3)

    @property
    def _slot_cookies_2f0030c535(self):
        return self._cell(4)

    @property
    def _slot_web_4b5e57f6eb(self):
        return self._cell(5)

    @property
    def _slot_sessions_1225ae6c1a(self):
        return self._cell(6)

    @property
    def _slot_opening_2b3fdf05c4(self):
        return self._cell(7)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(8)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(9)

_linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee = False
def fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron session owner retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state):
    "Generated function: fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe"
    try:
        def value_1():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_session_ts_JsSessionHost_9b72147fc5(value_2, value_4, value_6)
        local_t2p_l1_135d58562b_7 = _Cell(value_7)
        value_9 = local_t2p_l1_135d58562b_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f = False
def fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f = True
    try:
        value_3 = local_t2p_l2_2f5406a576_0
        value_4 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_3, True)
        local_t2p_l4_683efe3e44_4 = 0.0
        while True:
            value_6 = local_t2p_l4_683efe3e44_4
            value_7 = local_t2p_l2_2f5406a576_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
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
                value_16 = local_t2p_l2_2f5406a576_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l4_683efe3e44_4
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
                local_t2p_l5_b0cb50bf84_23 = value_23
                value_25 = local_t2p_l5_b0cb50bf84_23
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = local_t2p_l3_4724bf89c3_1
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_27, value_28, True)
                if value_29:
                    value_30 = local_t2p_l5_b0cb50bf84_23
                    return value_30
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_31 = local_t2p_l4_683efe3e44_4
                value_32 = value_31 + 1.0
                local_t2p_l4_683efe3e44_4 = value_32
            except _Continue:
                continue
            except _Break:
                break
        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type Session", True)
        value_34 = local_t2p_l2_2f5406a576_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = 0.0
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        if value_39 < 0 or value_39 >= len(value_37.cells):
            raise PortableFault(1, None)
        value_40 = value_37.cells[value_39]
        value_40 = value_40._value if not value_40._state else value_40.get()
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, local_t2p_l6_67104717c4_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    try:
        value_2 = local_t2p_l6_67104717c4_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l7_cf2c831fd4_5 = _Cell(value_5)
        value_7 = local_t2p_l7_cf2c831fd4_5
        value_8 = value_7
        local_t2p_l8_73d7c64049_8 = value_8
        value_10 = local_t2p_l6_67104717c4_0
        value_11 = value_10 == ""
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l8_73d7c64049_8
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_17 >= 8.0
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l8_73d7c64049_8
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = 0.0
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = 8.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_23 < 0 or value_25 < value_23 or value_25 > len(value_21.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_26 = bytearray()
                for value_27 in range(value_23, value_25):
                    value_28 = value_21.cells[value_27]
                    value_28 = value_28._value if not value_28._state else value_28.get()
                    if not (0 <= value_28 <= 65535) or int(value_28) != value_28:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_29 = int(value_28)
                    value_26.append(value_29 & 255)
                    value_26.append(value_29 >> 8)
                try:
                    value_30 = value_26.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_31 = value_30 == "persist:"
                value_19 = value_31
            value_12 = value_19
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25 = False
def fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    global _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25, unit_08769edcdd54, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a4433a583004, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d31aac0c3202, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e171ccd9393d, unit_ee938cab54f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_dictionary_271ec638df as unit_e171ccd9393d
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_1
        value_4 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_3, 0.0, True)
        value_5 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_4, False, True)
        local_t2p_l11_3de17e38ad_5 = value_5
        value_7 = local_t2p_l9_48b1474cb7_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13.invoke()
        local_t2p_l12_ce5cecb714_14 = value_14
        value_16 = local_t2p_l9_48b1474cb7_0
        value_17 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_16, True)
        value_18 = local_t2p_l12_ce5cecb714_14
        value_19 = not (value_18)
        if value_19:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Session can only be received when app is ready", True)
            raise _Return(value_20)
        else:
            pass
        value_21 = local_t2p_l10_bfb1783f2d_1
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 > 1.0
        if value_26:
            value_28 = local_t2p_l10_bfb1783f2d_1
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = 1.0
            if math.isnan(value_30):
                value_30 = 0
            elif math.isinf(value_30):
                value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
            else:
                value_30 = int(value_30)
            value_31 = int(value_30) & ((1 << 64) - 1)
            if value_31 < 0 or value_31 >= len(value_29.cells):
                raise PortableFault(1, None)
            value_32 = value_29.cells[value_31]
            value_32 = value_32._value if not value_32._state else value_32.get()
            value_27 = value_32
        else:
            value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_27 = value_33
        value_34 = unit_e171ccd9393d.fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, value_27, True)
        local_t2p_l13_7c5e0b83ce_34 = value_34
        value_36 = local_t2p_l9_48b1474cb7_0
        value_37 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_36, True)
        value_38 = local_t2p_l11_3de17e38ad_5
        value_39 = value_38 == "persist:"
        if value_39:
            value_40 = ""
        else:
            value_41 = local_t2p_l11_3de17e38ad_5
            value_40 = value_41
        local_t2p_l14_1e0578a88a_41 = value_40
        local_t2p_l15_c11a0aeb31_42 = 0.0
        while True:
            value_44 = local_t2p_l15_c11a0aeb31_42
            value_45 = local_t2p_l9_48b1474cb7_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = len(value_48.cells)
            value_50 = int(value_49) & ((1 << 64) - 1)
            value_51 = float(value_50)
            value_52 = value_44 < value_51
            value_53 = value_52
            if not value_53:
                break
            try:
                value_54 = local_t2p_l9_48b1474cb7_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = local_t2p_l15_c11a0aeb31_42
                value_59 = value_58
                if math.isnan(value_59):
                    value_59 = 0
                elif math.isinf(value_59):
                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                else:
                    value_59 = int(value_59)
                value_60 = int(value_59) & ((1 << 64) - 1)
                if value_60 < 0 or value_60 >= len(value_57.cells):
                    raise PortableFault(1, None)
                value_61 = value_57.cells[value_60]
                value_61 = value_61._value if not value_61._state else value_61.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                value_64 = local_t2p_l14_1e0578a88a_41
                value_65 = value_63 == value_64
                if value_65:
                    value_66 = local_t2p_l9_48b1474cb7_0
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[6].get() if value_67._addressed & (1 << 6) else value_67._fields[6])
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l15_c11a0aeb31_42
                    value_71 = value_70
                    if math.isnan(value_71):
                        value_71 = 0
                    elif math.isinf(value_71):
                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                    else:
                        value_71 = int(value_71)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    if value_72 < 0 or value_72 >= len(value_69.cells):
                        raise PortableFault(1, None)
                    value_73 = value_69.cells[value_72]
                    value_73 = value_73._value if not value_73._state else value_73.get()
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                    raise _Return(value_75)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_76 = local_t2p_l15_c11a0aeb31_42
                value_77 = value_76 + 1.0
                local_t2p_l15_c11a0aeb31_42 = value_77
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l16_0ee134e0ea_77 = 0.0
        while True:
            value_79 = local_t2p_l16_0ee134e0ea_77
            value_80 = local_t2p_l9_48b1474cb7_0
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[7].get() if value_81._addressed & (1 << 7) else value_81._fields[7])
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = len(value_83.cells)
            value_85 = int(value_84) & ((1 << 64) - 1)
            value_86 = float(value_85)
            value_87 = value_79 < value_86
            value_88 = value_87
            if not value_88:
                break
            try:
                value_89 = local_t2p_l9_48b1474cb7_0
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = (value_90._fields[7].get() if value_90._addressed & (1 << 7) else value_90._fields[7])
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = local_t2p_l16_0ee134e0ea_77
                value_94 = value_93
                if math.isnan(value_94):
                    value_94 = 0
                elif math.isinf(value_94):
                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                else:
                    value_94 = int(value_94)
                value_95 = int(value_94) & ((1 << 64) - 1)
                if value_95 < 0 or value_95 >= len(value_92.cells):
                    raise PortableFault(1, None)
                value_96 = value_92.cells[value_95]
                value_96 = value_96._value if not value_96._state else value_96.get()
                value_97 = local_t2p_l14_1e0578a88a_41
                value_98 = value_96 == value_97
                if value_98:
                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: session storage reentered before creation", True)
                    raise _Return(value_99)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_100 = local_t2p_l16_0ee134e0ea_77
                value_101 = value_100 + 1.0
                local_t2p_l16_0ee134e0ea_77 = value_101
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l9_48b1474cb7_0
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[7].get() if value_103._addressed & (1 << 7) else value_103._fields[7])
        if value_104 is None:
            raise PortableFault(1, None)
        value_105 = value_104._value if not value_104._state else value_104.get()
        value_106 = local_t2p_l14_1e0578a88a_41
        value_107 = value_105.capacity
        try:
            value_105.cells.append(_Cell(value_106))
            value_108 = len(value_105.cells)
            value_105.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
            if value_105.capacity != value_107:
                value_105.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_109 = None
        try:
            try:
                value_111 = local_t2p_l9_48b1474cb7_0
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111._value if not value_111._state else value_111.get()
                value_113 = (value_112._fields[8].get() if value_112._addressed & (1 << 8) else value_112._fields[8])
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                value_116 = local_t2p_l14_1e0578a88a_41
                value_117 = local_t2p_l13_7c5e0b83ce_34
                if value_115 is None:
                    raise PortableFault(1, None)
                value_118 = value_115.invoke(value_116, value_117)
            except _Thrown as value_110:
                raise
        except BaseException as value_110:
            value_109 = value_110
        if not isinstance(value_109, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_109):
                    value_119 = local_t2p_l9_48b1474cb7_0
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119._value if not value_119._state else value_119.get()
                    value_121 = (value_120._fields[7].get() if value_120._addressed & (1 << 7) else value_120._fields[7])
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_123 = len(value_122.cells)
                    value_124 = int(value_123) & ((1 << 64) - 1)
                    value_125 = value_124 > 0
                    if value_125:
                        value_126 = local_t2p_l9_48b1474cb7_0
                        if value_126 is None:
                            raise PortableFault(1, None)
                        value_127 = value_126._value if not value_126._state else value_126.get()
                        value_128 = (value_127._fields[7].get() if value_127._addressed & (1 << 7) else value_127._fields[7])
                        value_129 = local_t2p_l9_48b1474cb7_0
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129._value if not value_129._state else value_129.get()
                        value_131 = (value_130._fields[7].get() if value_130._addressed & (1 << 7) else value_130._fields[7])
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131._value if not value_131._state else value_131.get()
                        value_133 = len(value_132.cells)
                        value_134 = int(value_133) & ((1 << 64) - 1)
                        value_135 = value_134 - 1
                        value_136 = int(value_135) & ((1 << 64) - 1)
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_137 = value_128._value if not value_128._state else value_128.get()
                        if value_136 < 0 or value_136 > len(value_137.cells):
                            raise PortableFault(1, None)
                        for value_138 in value_137.cells[value_136:]:
                            value_138.clear()
                        del value_137.cells[value_136:]
                    else:
                        pass
            except BaseException as value_110:
                value_109 = value_110
        if value_109 is not None:
            raise value_109
        value_139 = local_t2p_l9_48b1474cb7_0
        value_140 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_139, True)
        value_141 = local_t2p_l9_48b1474cb7_0
        if value_141 is None:
            raise PortableFault(1, None)
        value_142 = value_141._value if not value_141._state else value_141.get()
        value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_143, value_144, True)
        value_146 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_145, True)
        local_t2p_l17_abcbcd630c_146 = value_146
        value_148 = local_t2p_l17_abcbcd630c_146
        value_149 = value_148.tag
        value_150 = value_149 == 7
        if value_150:
            value_151 = None
            try:
                value_153 = local_t2p_l17_abcbcd630c_146
                if value_153.tag != 7:
                    raise PortableFault(1, None)
                value_154 = (value_153._payload[0] if type(value_153._payload) is tuple else value_153._payload[0].get())
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_152 = value_155
            except PortableFault as value_156:
                value_151 = value_156
                value_152 = None
            if value_151 is not None:
                raise value_151
            value_152._cell(10).value = True
        else:
            pass
        value_157 = local_t2p_l17_abcbcd630c_146
        def value_158():
            def invoke(argument0):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, _Cell(argument0))
            def clone():
                return value_158()
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45), (state, ))
        value_159 = value_158()
        value_160 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_157, "Session.instance", value_159, True)
        value_161 = local_t2p_l17_abcbcd630c_146
        value_162 = value_161.tag
        value_163 = value_162 == 7
        if value_163:
            local_t2p_l18_8601e4b9fd_163 = 0.0
            while True:
                value_165 = local_t2p_l18_8601e4b9fd_163
                value_166 = local_t2p_l17_abcbcd630c_146
                if value_166.tag != 7:
                    raise PortableFault(1, None)
                value_167 = (value_166._payload[0] if type(value_166._payload) is tuple else value_166._payload[0].get())
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167._value if not value_167._state else value_167.get()
                value_169 = (value_168._fields[3].get() if value_168._addressed & (1 << 3) else value_168._fields[3])
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169._value if not value_169._state else value_169.get()
                value_171 = len(value_170.cells)
                value_172 = int(value_171) & ((1 << 64) - 1)
                value_173 = float(value_172)
                value_174 = value_165 < value_173
                value_175 = value_174
                if not value_175:
                    break
                try:
                    value_176 = local_t2p_l17_abcbcd630c_146
                    if value_176.tag != 7:
                        raise PortableFault(1, None)
                    value_177 = (value_176._payload[0] if type(value_176._payload) is tuple else value_176._payload[0].get())
                    if value_177 is None:
                        raise PortableFault(1, None)
                    value_178 = value_177._value if not value_177._state else value_177.get()
                    value_179 = (value_178._fields[3].get() if value_178._addressed & (1 << 3) else value_178._fields[3])
                    if value_179 is None:
                        raise PortableFault(1, None)
                    value_180 = value_179._value if not value_179._state else value_179.get()
                    value_181 = local_t2p_l18_8601e4b9fd_163
                    value_182 = value_181
                    if math.isnan(value_182):
                        value_182 = 0
                    elif math.isinf(value_182):
                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                    else:
                        value_182 = int(value_182)
                    value_183 = int(value_182) & ((1 << 64) - 1)
                    if value_183 < 0 or value_183 >= len(value_180.cells):
                        raise PortableFault(1, None)
                    value_184 = value_180.cells[value_183]
                    value_184 = value_184._value if not value_184._state else value_184.get()
                    local_t2p_l19_4c1a73dcb3_184 = value_184
                    value_186 = local_t2p_l19_4c1a73dcb3_184
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                    local_t2p_l20_414de710bd_188 = value_188
                    value_190 = local_t2p_l20_414de710bd_188
                    value_191 = value_190.tag
                    value_192 = value_191 == 4
                    value_193 = value_192
                    if value_192:
                        value_194 = local_t2p_l20_414de710bd_188
                        if value_194.tag != 4:
                            raise PortableFault(1, None)
                        value_195 = (value_194._payload[0] if type(value_194._payload) is tuple else value_194._payload[0].get())
                        value_196 = value_195 == "_events"
                        value_193 = value_196
                    if value_193:
                        def value_197():
                            nonlocal local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_5, local_t2p_l12_ce5cecb714_14, local_t2p_l14_1e0578a88a_41, local_t2p_l18_8601e4b9fd_163, local_t2p_l9_48b1474cb7_0
                            value_198 = None
                            try:
                                value_200 = local_t2p_l19_4c1a73dcb3_184
                                if value_200 is None:
                                    raise PortableFault(1, None)
                                value_201 = value_200._value if not value_200._state else value_200.get()
                                value_199 = value_201
                            except PortableFault as value_202:
                                value_198 = value_202
                                value_199 = None
                            if value_198 is not None:
                                raise value_198
                            value_199._cell(8).value = "Session builtin IPC listeners require their source implementation"
                        value_197()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_203 = local_t2p_l18_8601e4b9fd_163
                    value_204 = value_203 + 1.0
                    local_t2p_l18_8601e4b9fd_163 = value_204
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_205 = local_t2p_l14_1e0578a88a_41
        value_206 = local_t2p_l17_abcbcd630c_146
        value_207 = local_t2p_l14_1e0578a88a_41
        value_208 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_207, True)
        value_209 = local_t2p_l14_1e0578a88a_41
        value_210 = value_209 == ""
        if value_210:
            value_212 = local_t2p_l9_48b1474cb7_0
            if value_212 is None:
                raise PortableFault(1, None)
            value_213 = value_212._value if not value_212._state else value_212.get()
            value_214 = (value_213._fields[3].get() if value_213._addressed & (1 << 3) else value_213._fields[3])
            if value_214 is None:
                raise PortableFault(1, None)
            value_215 = value_214._value if not value_214._state else value_214.get()
            value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
            value_211 = value_216
        else:
            value_217 = local_t2p_l9_48b1474cb7_0
            if value_217 is None:
                raise PortableFault(1, None)
            value_218 = value_217._value if not value_217._state else value_217.get()
            value_219 = (value_218._fields[3].get() if value_218._addressed & (1 << 3) else value_218._fields[3])
            value_220 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, value_219, True)
            value_211 = value_220
        value_221 = local_t2p_l9_48b1474cb7_0
        if value_221 is None:
            raise PortableFault(1, None)
        value_222 = value_221._value if not value_221._state else value_221.get()
        value_223 = (value_222._fields[4].get() if value_222._addressed & (1 << 4) else value_222._fields[4])
        value_224 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_319b69b857(state, value_223, True)
        value_225 = local_t2p_l9_48b1474cb7_0
        if value_225 is None:
            raise PortableFault(1, None)
        value_226 = value_225._value if not value_225._state else value_225.get()
        value_227 = (value_226._fields[5].get() if value_226._addressed & (1 << 5) else value_226._fields[5])
        value_228 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2955c02bd5(state, value_227, True)
        value_229 = local_t2p_l9_48b1474cb7_0
        if value_229 is None:
            raise PortableFault(1, None)
        value_230 = value_229._value if not value_229._state else value_229.get()
        value_231 = (value_230._fields[2].get() if value_230._addressed & (1 << 2) else value_230._fields[2])
        value_232 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569(state, value_231, True)
        value_233 = Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(value_205, value_206, value_211, value_224, value_228, value_232, value_208)
        local_t2p_l21_5df930dc86_233 = _Cell(value_233)
        value_235 = local_t2p_l21_5df930dc86_233
        value_236 = value_235
        local_t2p_l22_ac72df1520_236 = value_236
        value_238 = local_t2p_l9_48b1474cb7_0
        if value_238 is None:
            raise PortableFault(1, None)
        value_239 = value_238._value if not value_238._state else value_238.get()
        value_240 = (value_239._fields[6].get() if value_239._addressed & (1 << 6) else value_239._fields[6])
        if value_240 is None:
            raise PortableFault(1, None)
        value_241 = value_240._value if not value_240._state else value_240.get()
        value_242 = local_t2p_l22_ac72df1520_236
        value_243 = value_241.capacity
        try:
            value_241.cells.append(_Cell(value_242))
            value_244 = len(value_241.cells)
            value_241.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
            if value_241.capacity != value_243:
                value_241.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_245 = local_t2p_l9_48b1474cb7_0
        if value_245 is None:
            raise PortableFault(1, None)
        value_246 = value_245._value if not value_245._state else value_245.get()
        value_247 = (value_246._fields[8].get() if value_246._addressed & (1 << 8) else value_246._fields[8])
        if value_247 is None:
            raise PortableFault(1, None)
        value_248 = value_247._value if not value_247._state else value_247.get()
        value_249 = (value_248._fields[1].get() if value_248._addressed & (1 << 1) else value_248._fields[1])
        value_250 = local_t2p_l22_ac72df1520_236
        value_251 = local_t2p_l13_7c5e0b83ce_34
        if value_249 is None:
            raise PortableFault(1, None)
        value_252 = value_249.invoke(value_250, value_251)
        value_253 = local_t2p_l9_48b1474cb7_0
        value_254 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_253, True)
        value_255 = local_t2p_l17_abcbcd630c_146
        raise _Return(value_255)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d = False
def fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
    global _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d = True
    try:
        value_5 = local_t2p_l24_80c640f929_1
        value_6 = value_5 == "setPermissionCheckHandler"
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l24_80c640f929_1
            value_9 = value_8 == "setPermissionRequestHandler"
            value_7 = value_9
        if value_7:
            value_10 = local_t2p_l26_3953cfda15_3
            value_11 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_10, 0.0, True)
            local_t2p_l27_bbe1d21ecf_11 = value_11
            value_13 = local_t2p_l23_70c7383ef8_0
            value_14 = local_t2p_l25_e68f9c066f_2
            value_15 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_13, value_14, True)
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
            value_18 = local_t2p_l24_80c640f929_1
            value_19 = value_18 == "setPermissionCheckHandler"
            value_20 = local_t2p_l27_bbe1d21ecf_11
            value_21 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5(state, value_17, value_19, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l23_70c7383ef8_0
        value_23 = local_t2p_l25_e68f9c066f_2
        value_24 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_22, value_23, True)
        local_t2p_l28_fa5f01525c_24 = value_24
        value_26 = local_t2p_l24_80c640f929_1
        value_27 = value_26 == "cookies.get"
        if value_27:
            value_28 = local_t2p_l28_fa5f01525c_24
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
            return value_32
        else:
            pass
        value_33 = local_t2p_l24_80c640f929_1
        value_34 = value_33 == "protocol.get"
        if value_34:
            value_35 = local_t2p_l28_fa5f01525c_24
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
            return value_37
        else:
            pass
        value_38 = local_t2p_l24_80c640f929_1
        value_39 = value_38 == "webRequest.get"
        if value_39:
            value_40 = local_t2p_l28_fa5f01525c_24
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[4].get() if value_41._addressed & (1 << 4) else value_41._fields[4])
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
            return value_44
        else:
            pass
        value_45 = local_t2p_l24_80c640f929_1
        value_46 = value_45 == "isPersistent"
        if value_46:
            value_47 = local_t2p_l28_fa5f01525c_24
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
            value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_49, True)
            return value_50
        else:
            pass
        value_51 = local_t2p_l24_80c640f929_1
        value_52 = value_51 == "storagePath.get"
        value_53 = value_52
        if not value_52:
            value_54 = local_t2p_l24_80c640f929_1
            value_55 = value_54 == "getStoragePath"
            value_53 = value_55
        if value_53:
            value_56 = local_t2p_l28_fa5f01525c_24
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = (value_57._fields[6].get() if value_57._addressed & (1 << 6) else value_57._fields[6])
            if value_58:
                value_60 = local_t2p_l23_70c7383ef8_0
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[8].get() if value_61._addressed & (1 << 8) else value_61._fields[8])
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                value_65 = local_t2p_l28_fa5f01525c_24
                if value_64 is None:
                    raise PortableFault(1, None)
                value_66 = value_64.invoke(value_65)
                value_59 = value_66
            else:
                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_59 = value_67
            return value_59
        else:
            pass
        value_68 = local_t2p_l24_80c640f929_1
        value_69 = "t2p: Electron Session." + value_68
        value_70 = value_69 + " needs its native operation"
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_70, True)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731 = False
def fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731, unit_08769edcdd54, unit_14928ca5c28c, unit_232313f05355, unit_6ec0dbd18efc, unit_a4433a583004, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731 = True
    try:
        value_5 = local_t2p_l31_c45a39a612_2
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l33_2273933e52_8 = value_8
        value_10 = local_t2p_l29_4c5d1997b2_0
        value_11 = local_t2p_l30_f4b3324412_1
        value_12 = local_t2p_l33_2273933e52_8
        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_14 = _Vector([], 0)
        local_t2p_l34_ff37ecc8ca_14 = _Cell(value_14)
        value_16 = local_t2p_l34_ff37ecc8ca_14
        value_17 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_18 = _Cell(value_18)
        value_20 = local_t2p_l35_b2aa569bbd_18
        value_21 = value_20
        value_22 = fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state)
        value_23 = local_t2p_l29_4c5d1997b2_0
        value_24 = local_t2p_l31_c45a39a612_2
        value_25 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_b04f2d4bb6(state, value_23, value_24, True)
        value_26 = local_t2p_l29_4c5d1997b2_0
        value_27 = local_t2p_l32_adacdc6612_3
        value_28 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2e34872ed7(state, value_26, value_27, True)
        value_29 = Type_t2p_rt_electron_session_ts_JsElectronSes_48cdbf5ea5(value_13, value_12, value_10, value_11, value_25, value_28, value_17, value_21, value_22, True)
        local_t2p_l36_817f2a98e4_29 = _Cell(value_29)
        value_31 = local_t2p_l36_817f2a98e4_29
        value_32 = value_31
        local_t2p_l37_91a9f6584d_32 = value_32
        def value_34():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_34()
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39), (state, ))
        value_35 = value_34()
        value_36 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, "Session.prototype.constructor", value_35, True)
        local_t2p_l38_1ba6fabe56_36 = value_36
        value_38 = local_t2p_l38_1ba6fabe56_36
        value_39 = local_t2p_l33_2273933e52_8
        value_40 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_38, "prototype", value_39, False, True, False, True)
        value_41 = local_t2p_l33_2273933e52_8
        value_42 = local_t2p_l37_91a9f6584d_32
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l38_1ba6fabe56_36
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                value_51 = _Cell(value_50)
                return value_46(value_48, value_51)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223), (state, capture0, capture1,))
        value_52 = value_46(value_43, value_45)
        value_53 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_41, "Session.prototype", value_52, True)
        value_54 = local_t2p_l37_91a9f6584d_32
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
        value_57 = local_t2p_l37_91a9f6584d_32
        value_58 = _Cell(value_57)
        def value_59(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, capture0, _Cell(argument1))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                return value_59(value_61)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577), (state, capture0,))
        value_62 = value_59(value_58)
        value_63 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_56, "session", value_62, True)
        value_64 = None
        try:
            value_66 = local_t2p_l30_f4b3324412_1
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_65 = value_67
        except PortableFault as value_68:
            value_64 = value_68
            value_65 = None
        value_69 = local_t2p_l37_91a9f6584d_32
        value_70 = _Cell(value_69)
        def value_71(capture0):
            def invoke():
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, capture0)
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                return value_71(value_73)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71), (state, capture0,))
        value_74 = value_71(value_70)
        if value_64 is not None:
            raise value_64
        value_65._cell(10).value = value_74
        value_75 = local_t2p_l37_91a9f6584d_32
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
    try:
        value_3 = local_t2p_l39_f5e4bdac94_0
        value_4 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l39_f5e4bdac94_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l40_8779ef86a9_1
        if value_5 is not None:
            raise value_5
        value_6._cell(8).value = value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
    try:
        value_3 = local_t2p_l42_cf6373f4d7_1
        value_4 = local_t2p_l41_2e65edf862_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_3 >= value_8
        if value_9:
            raise _Return(None)
        else:
            pass
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l41_2e65edf862_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l42_cf6373f4d7_1
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
            except _Thrown as value_11:
                raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    value_19 = local_t2p_l41_2e65edf862_0
                    value_20 = local_t2p_l42_cf6373f4d7_1
                    value_21 = value_20 + 1.0
                    value_22 = fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, value_19, value_21, True)
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef = False
def fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, local_t2p_l43_afdf41e8b9_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef, unit_08769edcdd54, unit_a4433a583004, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef = True
    try:
        value_2 = local_t2p_l43_afdf41e8b9_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l43_afdf41e8b9_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(9).value = False
        value_13 = _Vector([], 0)
        local_t2p_l44_98e87f3811_13 = _Cell(value_13)
        value_15 = local_t2p_l44_98e87f3811_13
        value_16 = value_15
        local_t2p_l45_43479e4ff3_16 = value_16
        local_t2p_l46_1d7e83e9bb_17 = 0.0
        while True:
            value_19 = local_t2p_l46_1d7e83e9bb_17
            value_20 = local_t2p_l43_afdf41e8b9_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_19 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l43_afdf41e8b9_0
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l46_1d7e83e9bb_17
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                local_t2p_l47_e24738c294_36 = value_36
                value_38 = local_t2p_l47_e24738c294_36
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                value_41 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92(state, value_40, True)
                value_42 = local_t2p_l47_e24738c294_36
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[4].get() if value_43._addressed & (1 << 4) else value_43._fields[4])
                value_45 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_022cd06768(state, value_44, True)
                value_46 = local_t2p_l45_43479e4ff3_16
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l47_e24738c294_36
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                value_51 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_63b6b66022(state, value_50, True)
                value_52 = value_47.capacity
                try:
                    value_47.cells.append(_Cell(value_51))
                    value_53 = len(value_47.cells)
                    value_47.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                    if value_47.capacity != value_52:
                        value_47.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l46_1d7e83e9bb_17
                value_55 = value_54 + 1.0
                local_t2p_l46_1d7e83e9bb_17 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = None
        try:
            value_58 = local_t2p_l43_afdf41e8b9_0
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_57 = value_59
        except PortableFault as value_60:
            value_56 = value_60
            value_57 = None
        value_61 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_61 = _Cell(value_61)
        value_63 = local_t2p_l48_6e13c3f6c3_61
        value_64 = value_63
        if value_56 is not None:
            raise value_56
        value_57._cell(6).value = value_64
        value_65 = None
        try:
            value_67 = local_t2p_l43_afdf41e8b9_0
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_66 = value_68
        except PortableFault as value_69:
            value_65 = value_69
            value_66 = None
        value_70 = fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state)
        if value_65 is not None:
            raise value_65
        value_66._cell(8).value = value_70
        value_71 = local_t2p_l45_43479e4ff3_16
        value_72 = _Cell(value_71)
        def value_73(capture0):
            def invoke():
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1(state, capture0)
            def clone():
                value_74 = capture0._value if not capture0._state else capture0.get()
                value_75 = _Cell(value_74)
                return value_73(value_75)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1), (state, capture0,))
        value_76 = value_73(value_72)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee = True
    try:
        value_3 = local_t2p_l49_dfa465f779_0
        value_4 = value_3 != ""
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l49_dfa465f779_0
            value_7 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_6, True)
            value_5 = value_7
        if value_5:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a named persistent session requires its storage owner", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906(state, local_t2p_l53_5fc9cb59f5_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: persistent session path requires its storage owner", True)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, local_t2p_l54_0591951947_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45 = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39 = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Session construction needs its native template", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l63_db453540ac_4 = local_t2p_l63_db453540ac_4._value if not local_t2p_l63_db453540ac_4._state else local_t2p_l63_db453540ac_4.get()
        local_t2p_l64_adcd6ff785_5 = local_t2p_l64_adcd6ff785_5._value if not local_t2p_l64_adcd6ff785_5._state else local_t2p_l64_adcd6ff785_5.get()
    try:
        value_7 = local_t2p_l59_1390630493_0
        value_8 = local_t2p_l60_9f8a8b22eb_1
        value_9 = local_t2p_l63_db453540ac_4
        value_10 = local_t2p_l64_adcd6ff785_5
        value_11 = fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, value_7, value_8, value_9, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l67_c324e1f797_2 = local_t2p_l67_c324e1f797_2._value if not local_t2p_l67_c324e1f797_2._state else local_t2p_l67_c324e1f797_2.get()
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = True
    try:
        value_4 = local_t2p_l67_c324e1f797_2
        value_5 = value_4 == "constructor"
        if value_5:
            value_6 = local_t2p_l66_5e235f308e_1
            return value_6
        else:
            pass
        value_7 = local_t2p_l67_c324e1f797_2
        value_8 = "Session.prototype." + value_7
        value_9 = local_t2p_l65_f9c133897b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l67_c324e1f797_2
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_8, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l73_0c46b7f83c_5 = local_t2p_l73_0c46b7f83c_5._value if not local_t2p_l73_0c46b7f83c_5._state else local_t2p_l73_0c46b7f83c_5.get()
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = True
    try:
        value_7 = local_t2p_l68_7c1e8a52bd_0
        value_8 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_7, True)
        value_9 = local_t2p_l69_b7c6e616fa_1
        value_10 = value_9 == "defaultSession.get"
        if value_10:
            value_11 = local_t2p_l68_7c1e8a52bd_0
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_13 = _Cell(value_12)
            value_14 = _Vector([value_13], 1)
            local_t2p_l74_dfd2936577_14 = _Cell(value_14)
            value_16 = local_t2p_l74_dfd2936577_14
            value_17 = value_16
            value_18 = fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, value_11, value_17, True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l69_b7c6e616fa_1
        value_20 = value_19 == "fromPartition"
        if value_20:
            value_21 = local_t2p_l68_7c1e8a52bd_0
            value_22 = local_t2p_l73_0c46b7f83c_5
            value_23 = fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, value_21, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l69_b7c6e616fa_1
        value_25 = "t2p: Electron session." + value_24
        value_26 = value_25 + " requires its original storage mapping"
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577 = True
    try:
        value_3 = local_t2p_l76_7abea40ec6_1
        value_4 = "session." + value_3
        value_5 = local_t2p_l75_8904cfc5f1_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l76_7abea40ec6_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_4, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, local_t2p_l77_93acd82ba8_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71 = True
    try:
        value_2 = local_t2p_l77_93acd82ba8_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "defaultSession", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "protocol", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed(state) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1(state, local_t2p_l78_74f2c69a00_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
    try:
        value_2 = local_t2p_l78_74f2c69a00_0
        value_3 = fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, value_2, 0.0, True)
        return None
    except _Return as returned:
        return returned.value
