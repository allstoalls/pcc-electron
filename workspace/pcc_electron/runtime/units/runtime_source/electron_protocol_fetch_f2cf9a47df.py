# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f66657463685f7473_s4a7350726f746f636f6c5265706c79506c616e5f353135"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(0)

    @property
    def _slot_head_9f2e6d33a3(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_fetch_ts_JsProt_7d78f2247f(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f66657463685f7473_s4a7350726f746f636f6c487474705f353934"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_response_a9f4b3d22a(self):
        return self._cell(1)

    @property
    def _slot_relay_682fbae20f(self):
        return self._cell(2)

    @property
    def _slot_finish_42af43e361(self):
        return self._cell(3)

    @property
    def _slot_report_845e918313(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8 = False
def fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8, unit_8216e04c66d9, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8:
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8 = True
    try:
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = value_3.tag
        value_5 = value_4 != 4
        if value_5:
            value_6 = local_t2p_l0_f2d30b3280_0
            value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "String", True)
            value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_9 = local_t2p_l1_135d58562b_1
            value_10 = _Cell(value_9)
            value_11 = _Vector([value_10], 1)
            local_t2p_l2_2f5406a576_11 = _Cell(value_11)
            value_13 = local_t2p_l2_2f5406a576_11
            value_14 = value_13
            value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_8, value_14, True)
            return value_15
        else:
            pass
        local_t2p_l3_4724bf89c3_15 = 0.0
        while True:
            value_17 = local_t2p_l3_4724bf89c3_15
            value_18 = local_t2p_l1_135d58562b_1
            if value_18.tag != 4:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = len(value_19.encode('utf-16-le')) // 2
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l1_135d58562b_1
                value_26 = local_t2p_l3_4724bf89c3_15
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_26, True)
                value_28 = _Cell(value_27)
                value_29 = _Vector([value_28], 1)
                local_t2p_l4_683efe3e44_29 = _Cell(value_29)
                value_31 = local_t2p_l4_683efe3e44_29
                value_32 = value_31
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_25, "charCodeAt", value_32, True)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_33, True)
                value_35 = value_34 > 255.0
                if value_35:
                    value_36 = local_t2p_l1_135d58562b_1
                    if value_36.tag != 4:
                        raise PortableFault(1, None)
                    value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                    value_38 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_37, True)
                    local_t2p_l5_b0cb50bf84_38 = value_38
                    value_40 = local_t2p_l5_b0cb50bf84_38
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = 0.0
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    value_44 = local_t2p_l5_b0cb50bf84_38
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = len(value_45.cells)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    value_48 = float(value_47)
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_43 < 0 or value_50 < value_43 or value_50 > len(value_41.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_51 = bytearray()
                    for value_52 in range(value_43, value_50):
                        value_53 = value_41.cells[value_52]
                        value_53 = value_53._value if not value_53._state else value_53.get()
                        if not (0 <= value_53 <= 65535) or int(value_53) != value_53:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_54 = int(value_53)
                        value_51.append(value_54 & 255)
                        value_51.append(value_54 >> 8)
                    try:
                        value_55 = value_51.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_55, True)
                    return value_56
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_57 = local_t2p_l3_4724bf89c3_15
                value_58 = value_57 + 1.0
                local_t2p_l3_4724bf89c3_15 = value_58
            except _Continue:
                continue
            except _Break:
                break
        value_59 = local_t2p_l1_135d58562b_1
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1 = False
def fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1 = True
    try:
        value_3 = local_t2p_l6_67104717c4_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_3, True)
        local_t2p_l8_73d7c64049_4 = value_4
        value_6 = local_t2p_l8_73d7c64049_4
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_6, 0.0, True)
        local_t2p_l9_48b1474cb7_7 = value_7
        while True:
            value_9 = local_t2p_l9_48b1474cb7_7
            value_10 = value_9 >= 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l8_73d7c64049_4
                value_13 = local_t2p_l9_48b1474cb7_7
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_12, value_13, True)
                local_t2p_l10_bfb1783f2d_14 = value_14
                value_16 = None
                try:
                    try:
                        def value_18():
                            nonlocal local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l9_48b1474cb7_7
                            value_19 = local_t2p_l7_cf2c831fd4_1
                            value_20 = local_t2p_l10_bfb1783f2d_14
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_21 = value_19.invoke(value_20)
                        value_18()
                    except _Thrown as value_17:
                        if value_17.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l11_3de17e38ad_21 = _Cell(value_17.value)
                            value_23 = None
                            try:
                                try:
                                    def value_25():
                                        nonlocal local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l9_48b1474cb7_7
                                        value_26 = local_t2p_l8_73d7c64049_4
                                        value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_26, True)
                                    value_25()
                                except _Thrown as value_24:
                                    if value_24.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l12_ce5cecb714_27 = _Cell(value_24.value)
                                    else:
                                        raise
                            except BaseException as value_24:
                                value_23 = value_24
                            if not isinstance(value_23, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_23):
                                        pass
                                except BaseException as value_24:
                                    value_23 = value_24
                            if value_23 is not None:
                                raise value_23
                            value_29 = local_t2p_l11_3de17e38ad_21._value if not local_t2p_l11_3de17e38ad_21._state else local_t2p_l11_3de17e38ad_21.get()
                            value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_29, True)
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
                value_31 = local_t2p_l8_73d7c64049_4
                value_32 = local_t2p_l9_48b1474cb7_7
                value_33 = value_32 + 1.0
                value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_31, value_33, True)
                local_t2p_l9_48b1474cb7_7 = value_34
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_0
        value_4 = local_t2p_l14_1e0578a88a_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = value_7.clone() if value_7 is not None else None
                value_9 = _Cell(value_8)
                return value_6(value_9)
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a), (state, capture0,))
        value_10 = value_6(value_5)
        value_11 = fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, value_3, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a = False
def fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a = True
    try:
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "uploadData", True)
        local_t2p_l17_abcbcd630c_4 = value_4
        value_6 = local_t2p_l17_abcbcd630c_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol uploads need original byte/stream ownership", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l15_c11a0aeb31_0
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "Headers", True)
        value_11 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_11 = _Cell(value_11)
        value_13 = local_t2p_l18_8601e4b9fd_11
        value_14 = value_13
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_14, True)
        local_t2p_l19_4c1a73dcb3_15 = value_15
        value_17 = local_t2p_l16_0ee134e0ea_1
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "headers", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = local_t2p_l15_c11a0aeb31_0
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "Object", True)
            local_t2p_l20_414de710bd_21 = value_21
            value_23 = local_t2p_l20_414de710bd_21
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "entries", True)
            local_t2p_l21_5df930dc86_24 = value_24
            value_26 = local_t2p_l21_5df930dc86_24
            value_27 = local_t2p_l20_414de710bd_21
            value_28 = local_t2p_l16_0ee134e0ea_1
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "headers", True)
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l22_ac72df1520_31 = _Cell(value_31)
            value_33 = local_t2p_l22_ac72df1520_31
            value_34 = value_33
            value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_26, value_27, value_34, True)
            local_t2p_l23_70c7383ef8_35 = value_35
            value_37 = local_t2p_l23_70c7383ef8_35
            value_38 = local_t2p_l15_c11a0aeb31_0
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l19_4c1a73dcb3_15
            value_41 = _Cell(value_40)
            def value_42(capture0, capture1):
                def invoke(argument2, argument3):
                    return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                def clone():
                    value_43 = capture0._value if not capture0._state else capture0.get()
                    value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                    value_45 = _Cell(value_44)
                    value_46 = capture1._value if not capture1._state else capture1.get()
                    value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                    value_48 = _Cell(value_47)
                    return value_42(value_45, value_48)
                return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342), (state, capture0, capture1,))
            value_49 = value_42(value_39, value_41)
            value_50 = fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, value_37, value_49, True)
        else:
            pass
        value_51 = local_t2p_l19_4c1a73dcb3_15
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "origin", True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l24_80c640f929_54 = _Cell(value_54)
        value_56 = local_t2p_l24_80c640f929_54
        value_57 = value_56
        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_51, "get", value_57, True)
        value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "null", True)
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_58, value_59, True)
        if value_60:
            value_61 = local_t2p_l19_4c1a73dcb3_15
            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "origin", True)
            value_63 = _Cell(value_62)
            value_64 = _Vector([value_63], 1)
            local_t2p_l25_e68f9c066f_64 = _Cell(value_64)
            value_66 = local_t2p_l25_e68f9c066f_64
            value_67 = value_66
            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_61, "delete", value_67, True)
        else:
            pass
        value_69 = local_t2p_l15_c11a0aeb31_0
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "Request", True)
        local_t2p_l26_3953cfda15_70 = value_70
        value_72 = local_t2p_l16_0ee134e0ea_1
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "url", True)
        local_t2p_l27_bbe1d21ecf_73 = value_73
        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l28_fa5f01525c_75 = value_75
        value_77 = local_t2p_l28_fa5f01525c_75
        value_78 = local_t2p_l19_4c1a73dcb3_15
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "headers", value_78, True)
        value_80 = local_t2p_l28_fa5f01525c_75
        value_81 = local_t2p_l16_0ee134e0ea_1
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "method", True)
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "method", value_82, True)
        value_84 = local_t2p_l28_fa5f01525c_75
        value_85 = local_t2p_l16_0ee134e0ea_1
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "referrer", True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, "referrer", value_86, True)
        value_88 = local_t2p_l28_fa5f01525c_75
        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "body", value_89, True)
        value_91 = local_t2p_l28_fa5f01525c_75
        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_91, "duplex", value_92, True)
        value_94 = local_t2p_l26_3953cfda15_70
        value_95 = local_t2p_l27_bbe1d21ecf_73
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l28_fa5f01525c_75
        value_98 = _Cell(value_97)
        value_99 = _Vector([value_96, value_98], 2)
        local_t2p_l29_4c5d1997b2_99 = _Cell(value_99)
        value_101 = local_t2p_l29_4c5d1997b2_99
        value_102 = value_101
        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_94, value_102, True)
        local_t2p_l30_f4b3324412_103 = value_103
        value_105 = local_t2p_l16_0ee134e0ea_1
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "initiatorOrigin", True)
        value_107 = value_106.tag
        value_108 = value_107 != 0
        if value_108:
            value_109 = local_t2p_l30_f4b3324412_103
            value_110 = local_t2p_l16_0ee134e0ea_1
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "initiatorOrigin", True)
            value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40(state, value_109, "initiatorOrigin", value_111, True, True)
        else:
            pass
        value_113 = local_t2p_l30_f4b3324412_103
        return value_113
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b = False
def fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b = True
    try:
        value_4 = local_t2p_l31_c45a39a612_0
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "Object", True)
        value_6 = local_t2p_l32_adacdc6612_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l33_2273933e52_2
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_7, value_10], 2)
        local_t2p_l34_ff37ecc8ca_11 = _Cell(value_11)
        value_13 = local_t2p_l34_ff37ecc8ca_11
        value_14 = value_13
        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_5, "hasOwn", value_14, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b = False
def fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b = True
    try:
        value_3 = local_t2p_l36_817f2a98e4_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l36_817f2a98e4_1
            value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_7, True)
            value_9 = value_8 != "object"
            value_6 = value_9
        if value_6:
            return False
        else:
            pass
        value_10 = local_t2p_l36_817f2a98e4_1
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "type", True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "error", True)
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
        if value_13:
            return True
        else:
            pass
        value_14 = local_t2p_l35_b2aa569bbd_0
        value_15 = local_t2p_l36_817f2a98e4_1
        value_16 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_14, value_15, "status", True)
        value_17 = value_16
        if value_16:
            value_18 = local_t2p_l36_817f2a98e4_1
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "status", True)
            value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_19, True)
            value_21 = value_20 != "number"
            value_17 = value_21
        if value_17:
            return False
        else:
            pass
        value_22 = local_t2p_l35_b2aa569bbd_0
        value_23 = local_t2p_l36_817f2a98e4_1
        value_24 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_22, value_23, "statusText", True)
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l36_817f2a98e4_1
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "statusText", True)
            value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_27, True)
            value_29 = value_28 != "string"
            value_25 = value_29
        if value_25:
            return False
        else:
            pass
        value_30 = local_t2p_l35_b2aa569bbd_0
        value_31 = local_t2p_l36_817f2a98e4_1
        value_32 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_30, value_31, "headers", True)
        value_33 = value_32
        if value_32:
            value_34 = local_t2p_l36_817f2a98e4_1
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "headers", True)
            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_35, True)
            value_37 = value_36 != "object"
            value_33 = value_37
        if value_33:
            return False
        else:
            pass
        value_38 = local_t2p_l35_b2aa569bbd_0
        value_39 = local_t2p_l36_817f2a98e4_1
        value_40 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_38, value_39, "body", True)
        if value_40:
            value_41 = local_t2p_l36_817f2a98e4_1
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "body", True)
            value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_42, True)
            value_44 = value_43 != "object"
            if value_44:
                return False
            else:
                pass
            value_45 = local_t2p_l36_817f2a98e4_1
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "body", True)
            value_47 = value_46.tag
            value_48 = value_47 != 1
            if value_48:
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol response body needs its source ReadableStream brand", True)
                return False
            else:
                pass
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed = False
def fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, local_t2p_l37_91a9f6584d_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed = True
    try:
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l38_1ba6fabe56_2 = value_2
        value_4 = local_t2p_l38_1ba6fabe56_2
        value_5 = local_t2p_l37_91a9f6584d_0
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_5, True)
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "error", value_6, True)
        value_8 = local_t2p_l38_1ba6fabe56_2
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9 = False
def fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9 = True
    try:
        value_3 = local_t2p_l39_f5e4bdac94_0
        value_4 = local_t2p_l40_8779ef86a9_1
        value_5 = fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b(state, value_3, value_4, True)
        value_6 = not (value_5)
        if value_6:
            value_7 = -(9.0)
            value_8 = fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, value_7, True)
            value_9 = local_t2p_l40_8779ef86a9_1
            value_10 = Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(0.0, value_8, value_9)
            local_t2p_l41_2e65edf862_10 = _Cell(value_10)
            value_12 = local_t2p_l41_2e65edf862_10
            value_13 = value_12
            return value_13
        else:
            pass
        value_14 = local_t2p_l40_8779ef86a9_1
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "type", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "error", True)
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
        if value_17:
            value_18 = -(2.0)
            value_19 = fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, value_18, True)
            value_20 = local_t2p_l40_8779ef86a9_1
            value_21 = Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(1.0, value_19, value_20)
            local_t2p_l42_cf6373f4d7_21 = _Cell(value_21)
            value_23 = local_t2p_l42_cf6373f4d7_21
            value_24 = value_23
            return value_24
        else:
            pass
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l43_afdf41e8b9_25 = value_25
        value_27 = local_t2p_l40_8779ef86a9_1
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "headers", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_30 = local_t2p_l40_8779ef86a9_1
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "headers", True)
            value_32 = local_t2p_l43_afdf41e8b9_25
            value_33 = _Cell(value_32)
            def value_34(capture0):
                def invoke(argument1, argument2):
                    return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_35 = capture0._value if not capture0._state else capture0.get()
                    value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                    value_37 = _Cell(value_36)
                    return value_34(value_37)
                return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b), (state, capture0,))
            value_38 = value_34(value_33)
            value_39 = fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, value_31, value_38, True)
        else:
            pass
        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l44_98e87f3811_40 = value_40
        value_42 = local_t2p_l44_98e87f3811_40
        value_43 = local_t2p_l43_afdf41e8b9_25
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "headers", value_43, True)
        value_45 = local_t2p_l44_98e87f3811_40
        value_46 = local_t2p_l40_8779ef86a9_1
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "status", True)
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, "statusCode", value_47, True)
        value_49 = local_t2p_l44_98e87f3811_40
        value_50 = local_t2p_l40_8779ef86a9_1
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "statusText", True)
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "statusText", value_51, True)
        value_53 = local_t2p_l40_8779ef86a9_1
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "__original_resp", True)
        local_t2p_l45_43479e4ff3_54 = value_54
        value_56 = local_t2p_l45_43479e4ff3_54
        value_57 = value_56.tag
        value_58 = value_57 == 0
        value_59 = value_58
        if not value_58:
            value_60 = local_t2p_l45_43479e4ff3_54
            value_61 = value_60.tag
            value_62 = value_61 == 1
            value_59 = value_62
        if value_59:
            value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_63 = value_64
        else:
            value_65 = local_t2p_l45_43479e4ff3_54
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "_responseHead", True)
            value_63 = value_66
        local_t2p_l46_1d7e83e9bb_66 = value_63
        value_68 = local_t2p_l44_98e87f3811_40
        value_69 = local_t2p_l46_1d7e83e9bb_66
        value_70 = value_69.tag
        value_71 = value_70 == 0
        value_72 = value_71
        if not value_71:
            value_73 = local_t2p_l46_1d7e83e9bb_66
            value_74 = value_73.tag
            value_75 = value_74 == 1
            value_72 = value_75
        if value_72:
            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_76 = value_77
        else:
            value_78 = local_t2p_l46_1d7e83e9bb_66
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "mimeType", True)
            value_76 = value_79
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "mimeType", value_76, True)
        value_81 = local_t2p_l44_98e87f3811_40
        value_82 = local_t2p_l40_8779ef86a9_1
        value_83 = Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(2.0, value_81, value_82)
        local_t2p_l47_e24738c294_83 = _Cell(value_83)
        value_85 = local_t2p_l47_e24738c294_83
        value_86 = value_85
        return value_86
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, local_t2p_l48_6e13c3f6c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    try:
        value_2 = local_t2p_l48_6e13c3f6c3_0
        value_3 = _Cell(value_2)
        def value_4(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00(state, capture0, _Cell(argument1))
            def clone():
                value_5 = capture0._value if not capture0._state else capture0.get()
                value_6 = _storage._copy_e18b50ad06c684(value_5, True)
                value_7 = _Cell(value_6)
                return value_4(value_7)
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00), (state, capture0,))
        value_8 = value_4(value_3)
        value_9 = local_t2p_l48_6e13c3f6c3_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_11(value_14)
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab), (state, capture0,))
        value_15 = value_11(value_10)
        def value_16():
            def invoke(argument0):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e), (state, ))
        value_17 = value_16()
        def value_18():
            def invoke(argument0):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b(state, _Cell(argument0))
            def clone():
                return value_18()
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b), (state, ))
        value_19 = value_18()
        value_20 = local_t2p_l48_6e13c3f6c3_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = Type_t2p_rt_electron_protocol_fetch_ts_JsProt_7d78f2247f(value_8, value_15, value_17, value_19, value_26)
        local_t2p_l49_dfa465f779_27 = _Cell(value_27)
        value_29 = local_t2p_l49_dfa465f779_27
        value_30 = value_29
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a = True
    try:
        value_3 = local_t2p_l51_495981ac44_1
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_3, True)
        local_t2p_l52_4223434bf1_4 = value_4
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l53_5fc9cb59f5_6 = _Cell(value_6)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l54_0591951947_8 = _Cell(value_8)
        value_10 = local_t2p_l52_4223434bf1_4
        value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_10, 0.0, True)
        local_t2p_l55_88de113ff7_11 = value_11
        value_13 = local_t2p_l55_88de113ff7_11
        value_14 = value_13 >= 0.0
        if value_14:
            value_15 = local_t2p_l52_4223434bf1_4
            value_16 = local_t2p_l55_88de113ff7_11
            value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_15, value_16, True)
            local_t2p_l53_5fc9cb59f5_6._value = value_17
            local_t2p_l53_5fc9cb59f5_6._state = 0
            value_18 = local_t2p_l52_4223434bf1_4
            value_19 = local_t2p_l55_88de113ff7_11
            value_20 = value_19 + 1.0
            value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_18, value_20, True)
            local_t2p_l56_3eec12e389_21 = value_21
            value_23 = local_t2p_l56_3eec12e389_21
            value_24 = value_23 >= 0.0
            if value_24:
                value_25 = local_t2p_l52_4223434bf1_4
                value_26 = local_t2p_l56_3eec12e389_21
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_25, value_26, True)
                local_t2p_l54_0591951947_8._value = value_27
                local_t2p_l54_0591951947_8._state = 0
                value_28 = local_t2p_l52_4223434bf1_4
                value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_28, True)
            else:
                pass
        else:
            pass
        value_30 = local_t2p_l50_a93244f920_0
        value_31 = local_t2p_l53_5fc9cb59f5_6._value if not local_t2p_l53_5fc9cb59f5_6._state else local_t2p_l53_5fc9cb59f5_6.get()
        value_32 = local_t2p_l54_0591951947_8._value if not local_t2p_l54_0591951947_8._state else local_t2p_l54_0591951947_8.get()
        if value_30 is None:
            raise PortableFault(1, None)
        value_33 = value_30.invoke(value_31, value_32)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
        local_t2p_l59_1390630493_2 = local_t2p_l59_1390630493_2._value if not local_t2p_l59_1390630493_2._state else local_t2p_l59_1390630493_2.get()
        local_t2p_l60_9f8a8b22eb_3 = local_t2p_l60_9f8a8b22eb_3._value if not local_t2p_l60_9f8a8b22eb_3._state else local_t2p_l60_9f8a8b22eb_3.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111 = True
    try:
        value_5 = local_t2p_l58_6c79e4146d_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "append", True)
        value_7 = local_t2p_l58_6c79e4146d_1
        value_8 = local_t2p_l59_1390630493_2
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l57_b6d032597d_0
        value_11 = local_t2p_l60_9f8a8b22eb_3
        value_12 = fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, value_10, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_9, value_13], 2)
        local_t2p_l61_2f58a2b6a6_14 = _Cell(value_14)
        value_16 = local_t2p_l61_2f58a2b6a6_14
        value_17 = value_16
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
        local_t2p_l64_adcd6ff785_2 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
        local_t2p_l65_f9c133897b_3 = local_t2p_l65_f9c133897b_3._value if not local_t2p_l65_f9c133897b_3._state else local_t2p_l65_f9c133897b_3.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342 = True
    try:
        value_5 = local_t2p_l62_b3013a9588_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "Array", True)
        value_7 = local_t2p_l65_f9c133897b_3
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l66_5e235f308e_9 = _Cell(value_9)
        value_11 = local_t2p_l66_5e235f308e_9
        value_12 = value_11
        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_6, "isArray", value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l65_f9c133897b_3
            value_16 = local_t2p_l62_b3013a9588_0
            value_17 = _Cell(value_16)
            value_18 = local_t2p_l63_db453540ac_1
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l64_adcd6ff785_2
            value_21 = _Cell(value_20)
            def value_22(capture0, capture1, capture2):
                def invoke(argument3):
                    return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_23 = capture0._value if not capture0._state else capture0.get()
                    value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                    value_25 = _Cell(value_24)
                    value_26 = capture1._value if not capture1._state else capture1.get()
                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                    value_28 = _Cell(value_27)
                    value_29 = capture2._value if not capture2._state else capture2.get()
                    value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                    value_31 = _Cell(value_30)
                    return value_22(value_25, value_28, value_31)
                return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111), (state, capture0, capture1, capture2,))
            value_32 = value_22(value_17, value_19, value_21)
            value_33 = fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, value_15, value_32, True)
        else:
            value_34 = local_t2p_l65_f9c133897b_3
            value_35 = value_34.tag
            value_36 = value_35 == 4
            if value_36:
                value_37 = local_t2p_l63_db453540ac_1
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "set", True)
                value_39 = local_t2p_l63_db453540ac_1
                value_40 = local_t2p_l64_adcd6ff785_2
                value_41 = _Cell(value_40)
                value_42 = local_t2p_l62_b3013a9588_0
                value_43 = local_t2p_l65_f9c133897b_3
                value_44 = fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, value_42, value_43, True)
                value_45 = _Cell(value_44)
                value_46 = _Vector([value_41, value_45], 2)
                local_t2p_l67_c324e1f797_46 = _Cell(value_46)
                value_48 = local_t2p_l67_c324e1f797_46
                value_49 = value_48
                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_38, value_39, value_49, True)
            else:
                pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l70_df915044d4_2 = local_t2p_l70_df915044d4_2._value if not local_t2p_l70_df915044d4_2._state else local_t2p_l70_df915044d4_2.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b = True
    try:
        value_4 = local_t2p_l69_b7c6e616fa_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "set-cookie", True)
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_5, True)
        if value_6:
            value_7 = local_t2p_l68_7c1e8a52bd_0
            value_8 = local_t2p_l69_b7c6e616fa_1
            value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_8, True)
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
            value_11 = not (value_10)
            if value_11:
                value_12 = local_t2p_l68_7c1e8a52bd_0
                value_13 = local_t2p_l69_b7c6e616fa_1
                value_14 = _Vector([], 0)
                local_t2p_l71_410ee583b3_14 = _Cell(value_14)
                value_16 = local_t2p_l71_410ee583b3_14
                value_17 = value_16
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_17, True)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_18, True, True)
            else:
                pass
            value_20 = local_t2p_l68_7c1e8a52bd_0
            value_21 = local_t2p_l69_b7c6e616fa_1
            value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
            value_23 = local_t2p_l70_df915044d4_2
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l72_8a8b358134_25 = _Cell(value_25)
            value_27 = local_t2p_l72_8a8b358134_25
            value_28 = value_27
            value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_22, "push", value_28, True)
        else:
            value_30 = local_t2p_l68_7c1e8a52bd_0
            value_31 = local_t2p_l69_b7c6e616fa_1
            value_32 = local_t2p_l70_df915044d4_2
            value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_30, value_31, value_32, True, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
        local_t2p_l74_dfd2936577_1 = local_t2p_l74_dfd2936577_1._value if not local_t2p_l74_dfd2936577_1._state else local_t2p_l74_dfd2936577_1.get()
    try:
        value_3 = local_t2p_l73_0c46b7f83c_0
        value_4 = local_t2p_l74_dfd2936577_1
        value_5 = fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
    try:
        value_3 = local_t2p_l75_8904cfc5f1_0
        value_4 = local_t2p_l76_7abea40ec6_1
        value_5 = fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e(state, local_t2p_l77_93acd82ba8_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e = True
    try:
        value_2 = local_t2p_l77_93acd82ba8_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "__fetch", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol untouched Fetch relay needs its native URL-loader/stream ownership", True)
            value_7 = value_8
        else:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_7 = value_9
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b(state, local_t2p_l78_74f2c69a00_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b = True
    try:
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l79_e582939d8a_2 = value_2
        value_4 = local_t2p_l78_74f2c69a00_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "body", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron protocol reply data needs its source ReadableStream conversion", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l79_e582939d8a_2
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "data", value_11, True)
        value_13 = [_Cell(item) for item in ("headers", "statusCode", "statusText", "mimeType",)]
        value_14 = _Vector(value_13, 4)
        local_t2p_l80_57d75c6e32_14 = _Cell(value_14)
        value_16 = local_t2p_l80_57d75c6e32_14
        value_17 = value_16
        local_t2p_l81_ac80d6242e_17 = value_17
        local_t2p_l82_620cd159b2_18 = 0.0
        while True:
            value_20 = local_t2p_l82_620cd159b2_18
            value_21 = local_t2p_l81_ac80d6242e_17
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l81_ac80d6242e_17
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l82_620cd159b2_18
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
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                local_t2p_l83_8862fa430a_33 = value_33
                value_35 = local_t2p_l79_e582939d8a_2
                value_36 = local_t2p_l83_8862fa430a_33
                value_37 = local_t2p_l78_74f2c69a00_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                value_40 = local_t2p_l83_8862fa430a_33
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, value_40, True)
                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, value_36, value_41, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l82_620cd159b2_18
                value_44 = value_43 + 1.0
                local_t2p_l82_620cd159b2_18 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l79_e582939d8a_2
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198 = True
    try:
        value_3 = local_t2p_l84_b80febd6a6_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "console", True)
        value_5 = local_t2p_l85_d19e62c43f_1
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l86_e42fdd540d_7 = _Cell(value_7)
        value_9 = local_t2p_l86_e42fdd540d_7
        value_10 = value_9
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_4, "error", value_10, True)
        return None
    except _Return as returned:
        return returned.value
