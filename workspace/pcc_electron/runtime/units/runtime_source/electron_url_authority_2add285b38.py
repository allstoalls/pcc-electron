# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f75726c5f617574686f726974795f7473_s4a73417574686f726974795f363135"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(0)

    @property
    def _slot_hostname_7063dece7c(self):
        return self._cell(1)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(2)

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(3)

class Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f75726c5f617574686f726974795f7473_s4a734d61696e55726c5265636f72645f373034"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_href_fea45fa70a(self):
        return self._cell(0)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(1)

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(2)

    @property
    def _slot_authority_8f76fd501b(self):
        return self._cell(3)

class Type_t2p_rt_electron_url_authority_ts_JsMainU_6015435428(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f75726c5f617574686f726974795f7473_s4a734d61696e55726c5461626c655f373938"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(0)

def fn_t2p_rt_electron_url_authority_ts_jsMainU_4e441c5848(state):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_4e441c5848"
    try:
        value_1 = _WeakMap(state._heap)
        value_2 = Type_t2p_rt_electron_url_authority_ts_JsMainU_6015435428(value_1)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = True
    try:
        value_4 = local_t2p_l2_2f5406a576_1
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: URL wrapper requires an object", True)
            return None
        else:
            pass
        value_8 = local_t2p_l1_135d58562b_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l2_2f5406a576_1
        if value_11.tag != 7:
            raise PortableFault(1, None)
        value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
        value_13 = local_t2p_l3_4724bf89c3_2
        if not isinstance(value_10, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_10.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
        value_10.set_entry(value_12, value_13)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l5_b0cb50bf84_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l4_683efe3e44_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_10 = local_t2p_l5_b0cb50bf84_1
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if not isinstance(value_9, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
            value_12 = id(value_11) in value_9.entries
            value_6 = value_12
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = True
    try:
        value_3 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
        local_t2p_l8_73d7c64049_3 = _Cell(value_3)
        value_5 = local_t2p_l8_73d7c64049_3
        value_6 = value_5
        value_7 = Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1("", "", False, value_6)
        local_t2p_l9_48b1474cb7_7 = _Cell(value_7)
        value_9 = local_t2p_l9_48b1474cb7_7
        value_10 = value_9
        local_t2p_l10_bfb1783f2d_10 = value_10
        value_12 = local_t2p_l7_cf2c831fd4_1
        value_13 = value_12.tag
        value_14 = value_13 == 7
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l6_67104717c4_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            value_19 = local_t2p_l7_cf2c831fd4_1
            if value_19.tag != 7:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            if not isinstance(value_18, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
            value_21 = id(value_20) in value_18.entries
            value_15 = value_21
        if value_15:
            value_22 = local_t2p_l6_67104717c4_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
            value_25 = local_t2p_l7_cf2c831fd4_1
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = local_t2p_l10_bfb1783f2d_10
            if not isinstance(value_24, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
            value_28 = value_24.entries.get(id(value_26))
            if value_28 is None:
                value_29 = value_27
            else:
                value_29 = value_28[1]
            value_30 = value_29
            return value_30
        else:
            pass
        value_31 = local_t2p_l7_cf2c831fd4_1
        value_32 = value_31.tag
        value_33 = value_32 == 1
        if value_33:
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot read properties of null (reading '#context')", True)
        else:
            pass
        value_35 = local_t2p_l7_cf2c831fd4_1
        value_36 = value_35.tag
        value_37 = value_36 == 0
        if value_37:
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot read properties of undefined (reading '#context')", True)
        else:
            pass
        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot read private member #context from an object whose class did not declare it", True)
        value_40 = local_t2p_l10_bfb1783f2d_10
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, local_t2p_l11_3de17e38ad_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    _leaf_result = None
    value_2 = local_t2p_l11_3de17e38ad_0
    value_3 = value_2 >= 65.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l11_3de17e38ad_0
        value_6 = value_5 <= 90.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l11_3de17e38ad_0
        value_9 = value_8 >= 97.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l11_3de17e38ad_0
            value_12 = value_11 <= 122.0
            value_10 = value_12
        value_7 = value_10
    _leaf_result = value_7
    return _leaf_result

def fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, local_t2p_l12_ce5cecb714_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    _leaf_result = None
    value_2 = local_t2p_l12_ce5cecb714_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = False
def fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111"
    global _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: URL authority requires its wider WHATWG parsing profile", True)
        value_2 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
        local_t2p_l13_7c5e0b83ce_2 = _Cell(value_2)
        value_4 = local_t2p_l13_7c5e0b83ce_2
        value_5 = value_4
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = False
def fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, local_t2p_l14_1e0578a88a_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    global _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, "Invalid URL", True)
        local_t2p_l15_c11a0aeb31_3 = value_3
        value_5 = local_t2p_l15_c11a0aeb31_3
        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "ERR_INVALID_URL", True)
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "code", value_6, True)
        value_8 = local_t2p_l15_c11a0aeb31_3
        value_9 = local_t2p_l14_1e0578a88a_0
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_9, True)
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "input", value_10, True)
        value_12 = local_t2p_l15_c11a0aeb31_3
        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_12, True)
        value_14 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
        local_t2p_l16_0ee134e0ea_14 = _Cell(value_14)
        value_16 = local_t2p_l16_0ee134e0ea_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l20_414de710bd_4 = _Cell(value_4)
        value_6 = local_t2p_l20_414de710bd_4
        value_7 = value_6
        local_t2p_l21_5df930dc86_7 = value_7
        value_9 = local_t2p_l18_8601e4b9fd_1
        local_t2p_l22_ac72df1520_9 = value_9
        while True:
            value_11 = local_t2p_l22_ac72df1520_9
            value_12 = local_t2p_l19_4c1a73dcb3_2
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l17_abcbcd630c_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l22_ac72df1520_9
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                local_t2p_l23_70c7383ef8_20 = value_20
                value_22 = local_t2p_l21_5df930dc86_7
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l23_70c7383ef8_20
                value_25 = value_24 >= 65.0
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l23_70c7383ef8_20
                    value_28 = value_27 <= 90.0
                    value_26 = value_28
                if value_26:
                    value_30 = local_t2p_l23_70c7383ef8_20
                    value_31 = value_30 + 32.0
                    value_29 = value_31
                else:
                    value_32 = local_t2p_l23_70c7383ef8_20
                    value_29 = value_32
                value_33 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_29))
                    value_34 = len(value_23.cells)
                    value_23.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_23.capacity != value_33:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l22_ac72df1520_9
                value_36 = value_35 + 1.0
                local_t2p_l22_ac72df1520_9 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l21_5df930dc86_7
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = 0.0
        if math.isnan(value_39):
            value_39 = 0
        elif math.isinf(value_39):
            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
        else:
            value_39 = int(value_39)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = local_t2p_l21_5df930dc86_7
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = len(value_42.cells)
        value_44 = int(value_43) & ((1 << 64) - 1)
        value_45 = float(value_44)
        value_46 = value_45
        if math.isnan(value_46):
            value_46 = 0
        elif math.isinf(value_46):
            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
        else:
            value_46 = int(value_46)
        value_47 = int(value_46) & ((1 << 64) - 1)
        if value_40 < 0 or value_47 < value_40 or value_47 > len(value_38.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_48 = bytearray()
        for value_49 in range(value_40, value_47):
            value_50 = value_38.cells[value_49]
            value_50 = value_50._value if not value_50._state else value_50.get()
            if not (0 <= value_50 <= 65535) or int(value_50) != value_50:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_51 = int(value_50)
            value_48.append(value_51 & 255)
            value_48.append(value_51 >> 8)
        try:
            value_52 = value_48.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    try:
        local_t2p_l27_bbe1d21ecf_3 = 0.0
        value_5 = local_t2p_l25_e68f9c066f_1
        local_t2p_l28_fa5f01525c_5 = value_5
        while True:
            value_7 = local_t2p_l28_fa5f01525c_5
            value_8 = local_t2p_l26_3953cfda15_2
            value_9 = value_7 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l28_fa5f01525c_5
                local_t2p_l29_4c5d1997b2_11 = value_11
                local_t2p_l30_f4b3324412_12 = 0.0
                while True:
                    value_14 = local_t2p_l28_fa5f01525c_5
                    value_15 = local_t2p_l26_3953cfda15_2
                    value_16 = value_14 < value_15
                    value_17 = value_16
                    if value_16:
                        value_18 = local_t2p_l24_80c640f929_0
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18._value if not value_18._state else value_18.get()
                        value_20 = local_t2p_l28_fa5f01525c_5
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
                        value_24 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_23, True)
                        value_17 = value_24
                    value_25 = value_17
                    if not value_25:
                        break
                    try:
                        value_26 = local_t2p_l30_f4b3324412_12
                        value_27 = value_26 * 10.0
                        value_28 = local_t2p_l24_80c640f929_0
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = local_t2p_l28_fa5f01525c_5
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
                        value_34 = value_27 + value_33
                        value_35 = value_34 - 48.0
                        local_t2p_l30_f4b3324412_12 = value_35
                        value_36 = local_t2p_l28_fa5f01525c_5
                        value_37 = value_36 + 1.0
                        local_t2p_l28_fa5f01525c_5 = value_37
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
                value_38 = local_t2p_l28_fa5f01525c_5
                value_39 = local_t2p_l29_4c5d1997b2_11
                value_40 = value_38 == value_39
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l30_f4b3324412_12
                    value_43 = value_42 > 255.0
                    value_41 = value_43
                value_44 = value_41
                if not value_41:
                    value_45 = local_t2p_l28_fa5f01525c_5
                    value_46 = local_t2p_l29_4c5d1997b2_11
                    value_47 = value_45 - value_46
                    value_48 = value_47 > 1.0
                    value_49 = value_48
                    if value_48:
                        value_50 = local_t2p_l24_80c640f929_0
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = local_t2p_l29_4c5d1997b2_11
                        value_53 = value_52
                        if math.isnan(value_53):
                            value_53 = 0
                        elif math.isinf(value_53):
                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                        else:
                            value_53 = int(value_53)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        if value_54 < 0 or value_54 >= len(value_51.cells):
                            raise PortableFault(1, None)
                        value_55 = value_51.cells[value_54]
                        value_55 = value_55._value if not value_55._state else value_55.get()
                        value_56 = value_55 == 48.0
                        value_49 = value_56
                    value_44 = value_49
                if value_44:
                    return False
                else:
                    pass
                value_57 = local_t2p_l27_bbe1d21ecf_3
                value_58 = value_57 + 1.0
                local_t2p_l27_bbe1d21ecf_3 = value_58
                value_59 = local_t2p_l28_fa5f01525c_5
                value_60 = local_t2p_l26_3953cfda15_2
                value_61 = value_59 == value_60
                if value_61:
                    raise _Break()
                else:
                    pass
                value_62 = local_t2p_l24_80c640f929_0
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l28_fa5f01525c_5
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_67 = value_63.cells[value_66]
                value_67 = value_67._value if not value_67._state else value_67.get()
                value_68 = value_67 != 46.0
                value_69 = value_68
                if not value_68:
                    value_70 = local_t2p_l28_fa5f01525c_5
                    value_71 = value_70 + 1.0
                    value_72 = local_t2p_l26_3953cfda15_2
                    value_73 = value_71 == value_72
                    value_69 = value_73
                if value_69:
                    return False
                else:
                    pass
                value_74 = local_t2p_l28_fa5f01525c_5
                value_75 = value_74 + 1.0
                local_t2p_l28_fa5f01525c_5 = value_75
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
        value_76 = local_t2p_l27_bbe1d21ecf_3
        value_77 = value_76 == 4.0
        return value_77
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, local_t2p_l31_c45a39a612_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
    try:
        value_2 = local_t2p_l31_c45a39a612_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l32_adacdc6612_5 = _Cell(value_5)
        value_7 = local_t2p_l32_adacdc6612_5
        value_8 = value_7
        local_t2p_l33_2273933e52_8 = value_8
        local_t2p_l34_ff37ecc8ca_9 = 0.0
        while True:
            value_11 = local_t2p_l34_ff37ecc8ca_9
            value_12 = local_t2p_l33_2273933e52_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l33_2273933e52_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l34_ff37ecc8ca_9
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = value_24 < 32.0
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l33_2273933e52_8
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l34_ff37ecc8ca_9
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_32 = value_28.cells[value_31]
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    value_33 = value_32 > 126.0
                    value_26 = value_33
                value_34 = value_26
                if not value_26:
                    value_35 = local_t2p_l33_2273933e52_8
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l34_ff37ecc8ca_9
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
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
                    value_41 = value_40 == 92.0
                    value_34 = value_41
                if value_34:
                    value_42 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                    return value_42
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l34_ff37ecc8ca_9
                value_44 = value_43 + 1.0
                local_t2p_l34_ff37ecc8ca_9 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l33_2273933e52_8
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = len(value_46.cells)
        value_48 = int(value_47) & ((1 << 64) - 1)
        value_49 = float(value_48)
        value_50 = value_49 == 0.0
        if value_50:
            value_51 = local_t2p_l31_c45a39a612_0
            value_52 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_51, True)
            return value_52
        else:
            pass
        value_53 = local_t2p_l33_2273933e52_8
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = 0.0
        if math.isnan(value_55):
            value_55 = 0
        elif math.isinf(value_55):
            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
        else:
            value_55 = int(value_55)
        value_56 = int(value_55) & ((1 << 64) - 1)
        if value_56 < 0 or value_56 >= len(value_54.cells):
            raise PortableFault(1, None)
        value_57 = value_54.cells[value_56]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_57 == 32.0
        value_59 = value_58
        if not value_58:
            value_60 = local_t2p_l33_2273933e52_8
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = local_t2p_l33_2273933e52_8
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = len(value_63.cells)
            value_65 = int(value_64) & ((1 << 64) - 1)
            value_66 = float(value_65)
            value_67 = value_66 - 1.0
            value_68 = value_67
            if math.isnan(value_68):
                value_68 = 0
            elif math.isinf(value_68):
                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
            else:
                value_68 = int(value_68)
            value_69 = int(value_68) & ((1 << 64) - 1)
            if value_69 < 0 or value_69 >= len(value_61.cells):
                raise PortableFault(1, None)
            value_70 = value_61.cells[value_69]
            value_70 = value_70._value if not value_70._state else value_70.get()
            value_71 = value_70 == 32.0
            value_59 = value_71
        if value_59:
            value_72 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
            return value_72
        else:
            pass
        value_73 = local_t2p_l33_2273933e52_8
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = 0.0
        if math.isnan(value_75):
            value_75 = 0
        elif math.isinf(value_75):
            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
        else:
            value_75 = int(value_75)
        value_76 = int(value_75) & ((1 << 64) - 1)
        if value_76 < 0 or value_76 >= len(value_74.cells):
            raise PortableFault(1, None)
        value_77 = value_74.cells[value_76]
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_77, True)
        value_79 = not (value_78)
        if value_79:
            value_80 = local_t2p_l31_c45a39a612_0
            value_81 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_80, True)
            return value_81
        else:
            pass
        local_t2p_l35_b2aa569bbd_81 = 1.0
        while True:
            value_83 = local_t2p_l35_b2aa569bbd_81
            value_84 = local_t2p_l33_2273933e52_8
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = len(value_85.cells)
            value_87 = int(value_86) & ((1 << 64) - 1)
            value_88 = float(value_87)
            value_89 = value_83 < value_88
            value_90 = value_89
            if value_89:
                value_91 = local_t2p_l33_2273933e52_8
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = local_t2p_l35_b2aa569bbd_81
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
                value_97 = value_96 != 58.0
                value_90 = value_97
            value_98 = value_90
            if not value_98:
                break
            try:
                value_99 = local_t2p_l33_2273933e52_8
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = local_t2p_l35_b2aa569bbd_81
                value_102 = value_101
                if math.isnan(value_102):
                    value_102 = 0
                elif math.isinf(value_102):
                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                else:
                    value_102 = int(value_102)
                value_103 = int(value_102) & ((1 << 64) - 1)
                if value_103 < 0 or value_103 >= len(value_100.cells):
                    raise PortableFault(1, None)
                value_104 = value_100.cells[value_103]
                value_104 = value_104._value if not value_104._state else value_104.get()
                local_t2p_l36_817f2a98e4_104 = value_104
                value_106 = local_t2p_l36_817f2a98e4_104
                value_107 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_106, True)
                value_108 = not (value_107)
                value_109 = value_108
                if value_108:
                    value_110 = local_t2p_l36_817f2a98e4_104
                    value_111 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_110, True)
                    value_112 = not (value_111)
                    value_109 = value_112
                value_113 = value_109
                if value_109:
                    value_114 = local_t2p_l36_817f2a98e4_104
                    value_115 = value_114 != 43.0
                    value_113 = value_115
                value_116 = value_113
                if value_113:
                    value_117 = local_t2p_l36_817f2a98e4_104
                    value_118 = value_117 != 45.0
                    value_116 = value_118
                value_119 = value_116
                if value_116:
                    value_120 = local_t2p_l36_817f2a98e4_104
                    value_121 = value_120 != 46.0
                    value_119 = value_121
                if value_119:
                    value_122 = local_t2p_l31_c45a39a612_0
                    value_123 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_122, True)
                    return value_123
                else:
                    pass
                value_124 = local_t2p_l35_b2aa569bbd_81
                value_125 = value_124 + 1.0
                local_t2p_l35_b2aa569bbd_81 = value_125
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
        value_126 = local_t2p_l35_b2aa569bbd_81
        value_127 = local_t2p_l33_2273933e52_8
        if value_127 is None:
            raise PortableFault(1, None)
        value_128 = value_127._value if not value_127._state else value_127.get()
        value_129 = len(value_128.cells)
        value_130 = int(value_129) & ((1 << 64) - 1)
        value_131 = float(value_130)
        value_132 = value_126 == value_131
        if value_132:
            value_133 = local_t2p_l31_c45a39a612_0
            value_134 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_133, True)
            return value_134
        else:
            pass
        value_135 = local_t2p_l33_2273933e52_8
        value_136 = local_t2p_l35_b2aa569bbd_81
        value_137 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_135, 0.0, value_136, True)
        local_t2p_l37_91a9f6584d_137 = value_137
        value_139 = local_t2p_l37_91a9f6584d_137
        value_140 = value_139 == "http"
        value_141 = value_140
        if not value_140:
            value_142 = local_t2p_l37_91a9f6584d_137
            value_143 = value_142 == "https"
            value_141 = value_143
        value_144 = value_141
        if not value_141:
            value_145 = local_t2p_l37_91a9f6584d_137
            value_146 = value_145 == "ws"
            value_144 = value_146
        value_147 = value_144
        if not value_144:
            value_148 = local_t2p_l37_91a9f6584d_137
            value_149 = value_148 == "wss"
            value_147 = value_149
        local_t2p_l38_1ba6fabe56_149 = value_147
        value_151 = local_t2p_l38_1ba6fabe56_149
        value_152 = not (value_151)
        value_153 = value_152
        if value_152:
            value_154 = local_t2p_l37_91a9f6584d_137
            value_155 = value_154 != "dsh-app"
            value_153 = value_155
        if value_153:
            value_156 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
            return value_156
        else:
            pass
        value_157 = local_t2p_l35_b2aa569bbd_81
        value_158 = value_157 + 2.0
        value_159 = local_t2p_l33_2273933e52_8
        if value_159 is None:
            raise PortableFault(1, None)
        value_160 = value_159._value if not value_159._state else value_159.get()
        value_161 = len(value_160.cells)
        value_162 = int(value_161) & ((1 << 64) - 1)
        value_163 = float(value_162)
        value_164 = value_158 >= value_163
        value_165 = value_164
        if not value_164:
            value_166 = local_t2p_l33_2273933e52_8
            if value_166 is None:
                raise PortableFault(1, None)
            value_167 = value_166._value if not value_166._state else value_166.get()
            value_168 = local_t2p_l35_b2aa569bbd_81
            value_169 = value_168 + 1.0
            value_170 = value_169
            if math.isnan(value_170):
                value_170 = 0
            elif math.isinf(value_170):
                value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
            else:
                value_170 = int(value_170)
            value_171 = int(value_170) & ((1 << 64) - 1)
            if value_171 < 0 or value_171 >= len(value_167.cells):
                raise PortableFault(1, None)
            value_172 = value_167.cells[value_171]
            value_172 = value_172._value if not value_172._state else value_172.get()
            value_173 = value_172 != 47.0
            value_165 = value_173
        value_174 = value_165
        if not value_165:
            value_175 = local_t2p_l33_2273933e52_8
            if value_175 is None:
                raise PortableFault(1, None)
            value_176 = value_175._value if not value_175._state else value_175.get()
            value_177 = local_t2p_l35_b2aa569bbd_81
            value_178 = value_177 + 2.0
            value_179 = value_178
            if math.isnan(value_179):
                value_179 = 0
            elif math.isinf(value_179):
                value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
            else:
                value_179 = int(value_179)
            value_180 = int(value_179) & ((1 << 64) - 1)
            if value_180 < 0 or value_180 >= len(value_176.cells):
                raise PortableFault(1, None)
            value_181 = value_176.cells[value_180]
            value_181 = value_181._value if not value_181._state else value_181.get()
            value_182 = value_181 != 47.0
            value_174 = value_182
        if value_174:
            value_183 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
            return value_183
        else:
            pass
        value_184 = local_t2p_l35_b2aa569bbd_81
        value_185 = value_184 + 3.0
        local_t2p_l39_f5e4bdac94_185 = value_185
        value_187 = local_t2p_l38_1ba6fabe56_149
        if value_187:
            while True:
                value_188 = local_t2p_l39_f5e4bdac94_185
                value_189 = local_t2p_l33_2273933e52_8
                if value_189 is None:
                    raise PortableFault(1, None)
                value_190 = value_189._value if not value_189._state else value_189.get()
                value_191 = len(value_190.cells)
                value_192 = int(value_191) & ((1 << 64) - 1)
                value_193 = float(value_192)
                value_194 = value_188 < value_193
                value_195 = value_194
                if value_194:
                    value_196 = local_t2p_l33_2273933e52_8
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196._value if not value_196._state else value_196.get()
                    value_198 = local_t2p_l39_f5e4bdac94_185
                    value_199 = value_198
                    if math.isnan(value_199):
                        value_199 = 0
                    elif math.isinf(value_199):
                        value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                    else:
                        value_199 = int(value_199)
                    value_200 = int(value_199) & ((1 << 64) - 1)
                    if value_200 < 0 or value_200 >= len(value_197.cells):
                        raise PortableFault(1, None)
                    value_201 = value_197.cells[value_200]
                    value_201 = value_201._value if not value_201._state else value_201.get()
                    value_202 = value_201 == 47.0
                    value_195 = value_202
                value_203 = value_195
                if not value_203:
                    break
                try:
                    value_204 = local_t2p_l39_f5e4bdac94_185
                    value_205 = value_204 + 1.0
                    local_t2p_l39_f5e4bdac94_185 = value_205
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
        else:
            pass
        value_206 = local_t2p_l39_f5e4bdac94_185
        local_t2p_l40_8779ef86a9_206 = value_206
        while True:
            value_208 = local_t2p_l40_8779ef86a9_206
            value_209 = local_t2p_l33_2273933e52_8
            if value_209 is None:
                raise PortableFault(1, None)
            value_210 = value_209._value if not value_209._state else value_209.get()
            value_211 = len(value_210.cells)
            value_212 = int(value_211) & ((1 << 64) - 1)
            value_213 = float(value_212)
            value_214 = value_208 < value_213
            value_215 = value_214
            if value_214:
                value_216 = local_t2p_l33_2273933e52_8
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216._value if not value_216._state else value_216.get()
                value_218 = local_t2p_l40_8779ef86a9_206
                value_219 = value_218
                if math.isnan(value_219):
                    value_219 = 0
                elif math.isinf(value_219):
                    value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                else:
                    value_219 = int(value_219)
                value_220 = int(value_219) & ((1 << 64) - 1)
                if value_220 < 0 or value_220 >= len(value_217.cells):
                    raise PortableFault(1, None)
                value_221 = value_217.cells[value_220]
                value_221 = value_221._value if not value_221._state else value_221.get()
                value_222 = value_221 != 47.0
                value_215 = value_222
            value_223 = value_215
            if value_215:
                value_224 = local_t2p_l33_2273933e52_8
                if value_224 is None:
                    raise PortableFault(1, None)
                value_225 = value_224._value if not value_224._state else value_224.get()
                value_226 = local_t2p_l40_8779ef86a9_206
                value_227 = value_226
                if math.isnan(value_227):
                    value_227 = 0
                elif math.isinf(value_227):
                    value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                else:
                    value_227 = int(value_227)
                value_228 = int(value_227) & ((1 << 64) - 1)
                if value_228 < 0 or value_228 >= len(value_225.cells):
                    raise PortableFault(1, None)
                value_229 = value_225.cells[value_228]
                value_229 = value_229._value if not value_229._state else value_229.get()
                value_230 = value_229 != 63.0
                value_223 = value_230
            value_231 = value_223
            if value_223:
                value_232 = local_t2p_l33_2273933e52_8
                if value_232 is None:
                    raise PortableFault(1, None)
                value_233 = value_232._value if not value_232._state else value_232.get()
                value_234 = local_t2p_l40_8779ef86a9_206
                value_235 = value_234
                if math.isnan(value_235):
                    value_235 = 0
                elif math.isinf(value_235):
                    value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                else:
                    value_235 = int(value_235)
                value_236 = int(value_235) & ((1 << 64) - 1)
                if value_236 < 0 or value_236 >= len(value_233.cells):
                    raise PortableFault(1, None)
                value_237 = value_233.cells[value_236]
                value_237 = value_237._value if not value_237._state else value_237.get()
                value_238 = value_237 != 35.0
                value_231 = value_238
            value_239 = value_231
            if not value_239:
                break
            try:
                value_240 = local_t2p_l40_8779ef86a9_206
                value_241 = value_240 + 1.0
                local_t2p_l40_8779ef86a9_206 = value_241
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
        value_242 = local_t2p_l40_8779ef86a9_206
        value_243 = local_t2p_l39_f5e4bdac94_185
        value_244 = value_242 == value_243
        if value_244:
            value_245 = local_t2p_l38_1ba6fabe56_149
            if value_245:
                value_247 = local_t2p_l31_c45a39a612_0
                value_248 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_247, True)
                value_246 = value_248
            else:
                value_249 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                value_246 = value_249
            return value_246
        else:
            pass
        value_250 = local_t2p_l39_f5e4bdac94_185
        local_t2p_l41_2e65edf862_250 = value_250
        while True:
            value_252 = local_t2p_l41_2e65edf862_250
            value_253 = local_t2p_l40_8779ef86a9_206
            value_254 = value_252 < value_253
            value_255 = value_254
            if not value_255:
                break
            try:
                value_256 = local_t2p_l33_2273933e52_8
                if value_256 is None:
                    raise PortableFault(1, None)
                value_257 = value_256._value if not value_256._state else value_256.get()
                value_258 = local_t2p_l41_2e65edf862_250
                value_259 = value_258
                if math.isnan(value_259):
                    value_259 = 0
                elif math.isinf(value_259):
                    value_259 = ((1 << 64) - 1) if value_259 > 0 else 0
                else:
                    value_259 = int(value_259)
                value_260 = int(value_259) & ((1 << 64) - 1)
                if value_260 < 0 or value_260 >= len(value_257.cells):
                    raise PortableFault(1, None)
                value_261 = value_257.cells[value_260]
                value_261 = value_261._value if not value_261._state else value_261.get()
                value_262 = value_261 == 64.0
                value_263 = value_262
                if not value_262:
                    value_264 = local_t2p_l33_2273933e52_8
                    if value_264 is None:
                        raise PortableFault(1, None)
                    value_265 = value_264._value if not value_264._state else value_264.get()
                    value_266 = local_t2p_l41_2e65edf862_250
                    value_267 = value_266
                    if math.isnan(value_267):
                        value_267 = 0
                    elif math.isinf(value_267):
                        value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                    else:
                        value_267 = int(value_267)
                    value_268 = int(value_267) & ((1 << 64) - 1)
                    if value_268 < 0 or value_268 >= len(value_265.cells):
                        raise PortableFault(1, None)
                    value_269 = value_265.cells[value_268]
                    value_269 = value_269._value if not value_269._state else value_269.get()
                    value_270 = value_269 == 37.0
                    value_263 = value_270
                if value_263:
                    value_271 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                    return value_271
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_272 = local_t2p_l41_2e65edf862_250
                value_273 = value_272 + 1.0
                local_t2p_l41_2e65edf862_250 = value_273
            except _Continue:
                continue
            except _Break:
                break
        value_274 = local_t2p_l39_f5e4bdac94_185
        local_t2p_l42_cf6373f4d7_274 = value_274
        value_276 = local_t2p_l39_f5e4bdac94_185
        local_t2p_l43_afdf41e8b9_276 = value_276
        while True:
            value_278 = local_t2p_l42_cf6373f4d7_274
            value_279 = local_t2p_l40_8779ef86a9_206
            value_280 = value_278 < value_279
            value_281 = value_280
            if value_280:
                value_282 = local_t2p_l33_2273933e52_8
                if value_282 is None:
                    raise PortableFault(1, None)
                value_283 = value_282._value if not value_282._state else value_282.get()
                value_284 = local_t2p_l42_cf6373f4d7_274
                value_285 = value_284
                if math.isnan(value_285):
                    value_285 = 0
                elif math.isinf(value_285):
                    value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
                else:
                    value_285 = int(value_285)
                value_286 = int(value_285) & ((1 << 64) - 1)
                if value_286 < 0 or value_286 >= len(value_283.cells):
                    raise PortableFault(1, None)
                value_287 = value_283.cells[value_286]
                value_287 = value_287._value if not value_287._state else value_287.get()
                value_288 = value_287 != 58.0
                value_281 = value_288
            value_289 = value_281
            if not value_289:
                break
            try:
                value_290 = local_t2p_l33_2273933e52_8
                if value_290 is None:
                    raise PortableFault(1, None)
                value_291 = value_290._value if not value_290._state else value_290.get()
                value_292 = local_t2p_l42_cf6373f4d7_274
                value_293 = value_292
                if math.isnan(value_293):
                    value_293 = 0
                elif math.isinf(value_293):
                    value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
                else:
                    value_293 = int(value_293)
                value_294 = int(value_293) & ((1 << 64) - 1)
                if value_294 < 0 or value_294 >= len(value_291.cells):
                    raise PortableFault(1, None)
                value_295 = value_291.cells[value_294]
                value_295 = value_295._value if not value_295._state else value_295.get()
                local_t2p_l44_98e87f3811_295 = value_295
                value_297 = local_t2p_l44_98e87f3811_295
                value_298 = value_297 == 46.0
                if value_298:
                    value_299 = local_t2p_l42_cf6373f4d7_274
                    value_300 = local_t2p_l43_afdf41e8b9_276
                    value_301 = value_299 == value_300
                    if value_301:
                        value_302 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        return value_302
                    else:
                        pass
                    value_303 = local_t2p_l42_cf6373f4d7_274
                    value_304 = value_303 + 1.0
                    local_t2p_l43_afdf41e8b9_276 = value_304
                else:
                    value_305 = local_t2p_l44_98e87f3811_295
                    value_306 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_305, True)
                    value_307 = not (value_306)
                    value_308 = value_307
                    if value_307:
                        value_309 = local_t2p_l44_98e87f3811_295
                        value_310 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_309, True)
                        value_311 = not (value_310)
                        value_308 = value_311
                    value_312 = value_308
                    if value_308:
                        value_313 = local_t2p_l44_98e87f3811_295
                        value_314 = value_313 != 45.0
                        value_312 = value_314
                    if value_312:
                        value_315 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        return value_315
                    else:
                        pass
                value_316 = local_t2p_l42_cf6373f4d7_274
                value_317 = value_316 + 1.0
                local_t2p_l42_cf6373f4d7_274 = value_317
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
        value_318 = local_t2p_l42_cf6373f4d7_274
        value_319 = local_t2p_l43_afdf41e8b9_276
        value_320 = value_318 == value_319
        if value_320:
            value_321 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
            return value_321
        else:
            pass
        value_322 = local_t2p_l38_1ba6fabe56_149
        if value_322:
            value_324 = local_t2p_l33_2273933e52_8
            value_325 = local_t2p_l39_f5e4bdac94_185
            value_326 = local_t2p_l42_cf6373f4d7_274
            value_327 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_324, value_325, value_326, True)
            value_323 = value_327
        else:
            value_328 = local_t2p_l33_2273933e52_8
            if value_328 is None:
                raise PortableFault(1, None)
            value_329 = value_328._value if not value_328._state else value_328.get()
            value_330 = local_t2p_l39_f5e4bdac94_185
            value_331 = value_330
            if math.isnan(value_331):
                value_331 = 0
            elif math.isinf(value_331):
                value_331 = ((1 << 64) - 1) if value_331 > 0 else 0
            else:
                value_331 = int(value_331)
            value_332 = int(value_331) & ((1 << 64) - 1)
            value_333 = local_t2p_l42_cf6373f4d7_274
            value_334 = value_333
            if math.isnan(value_334):
                value_334 = 0
            elif math.isinf(value_334):
                value_334 = ((1 << 64) - 1) if value_334 > 0 else 0
            else:
                value_334 = int(value_334)
            value_335 = int(value_334) & ((1 << 64) - 1)
            if value_332 < 0 or value_335 < value_332 or value_335 > len(value_329.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_336 = bytearray()
            for value_337 in range(value_332, value_335):
                value_338 = value_329.cells[value_337]
                value_338 = value_338._value if not value_338._state else value_338.get()
                if not (0 <= value_338 <= 65535) or int(value_338) != value_338:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_339 = int(value_338)
                value_336.append(value_339 & 255)
                value_336.append(value_339 >> 8)
            try:
                value_340 = value_336.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_323 = value_340
        local_t2p_l45_43479e4ff3_340 = value_323
        value_342 = local_t2p_l38_1ba6fabe56_149
        if value_342:
            value_343 = local_t2p_l39_f5e4bdac94_185
            local_t2p_l46_1d7e83e9bb_343 = value_343
            value_345 = local_t2p_l39_f5e4bdac94_185
            local_t2p_l47_e24738c294_345 = value_345
            while True:
                value_347 = local_t2p_l47_e24738c294_345
                value_348 = local_t2p_l42_cf6373f4d7_274
                value_349 = value_347 <= value_348
                value_350 = value_349
                if not value_350:
                    break
                try:
                    value_351 = local_t2p_l47_e24738c294_345
                    value_352 = local_t2p_l42_cf6373f4d7_274
                    value_353 = value_351 == value_352
                    value_354 = value_353
                    if not value_353:
                        value_355 = local_t2p_l33_2273933e52_8
                        if value_355 is None:
                            raise PortableFault(1, None)
                        value_356 = value_355._value if not value_355._state else value_355.get()
                        value_357 = local_t2p_l47_e24738c294_345
                        value_358 = value_357
                        if math.isnan(value_358):
                            value_358 = 0
                        elif math.isinf(value_358):
                            value_358 = ((1 << 64) - 1) if value_358 > 0 else 0
                        else:
                            value_358 = int(value_358)
                        value_359 = int(value_358) & ((1 << 64) - 1)
                        if value_359 < 0 or value_359 >= len(value_356.cells):
                            raise PortableFault(1, None)
                        value_360 = value_356.cells[value_359]
                        value_360 = value_360._value if not value_360._state else value_360.get()
                        value_361 = value_360 == 46.0
                        value_354 = value_361
                    if value_354:
                        value_362 = local_t2p_l47_e24738c294_345
                        value_363 = local_t2p_l46_1d7e83e9bb_343
                        value_364 = value_362 - value_363
                        value_365 = value_364 >= 4.0
                        value_366 = value_365
                        if value_365:
                            value_367 = local_t2p_l33_2273933e52_8
                            value_368 = local_t2p_l46_1d7e83e9bb_343
                            value_369 = local_t2p_l46_1d7e83e9bb_343
                            value_370 = value_369 + 4.0
                            value_371 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_367, value_368, value_370, True)
                            value_372 = value_371 == "xn--"
                            value_366 = value_372
                        if value_366:
                            value_373 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                            return value_373
                        else:
                            pass
                        value_374 = local_t2p_l47_e24738c294_345
                        value_375 = value_374 + 1.0
                        local_t2p_l46_1d7e83e9bb_343 = value_375
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_376 = local_t2p_l47_e24738c294_345
                    value_377 = value_376 + 1.0
                    local_t2p_l47_e24738c294_345 = value_377
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l48_6e13c3f6c3_377 = True
            value_379 = local_t2p_l43_afdf41e8b9_276
            local_t2p_l49_dfa465f779_379 = value_379
            while True:
                value_381 = local_t2p_l49_dfa465f779_379
                value_382 = local_t2p_l42_cf6373f4d7_274
                value_383 = value_381 < value_382
                value_384 = value_383
                if not value_384:
                    break
                try:
                    value_385 = local_t2p_l33_2273933e52_8
                    if value_385 is None:
                        raise PortableFault(1, None)
                    value_386 = value_385._value if not value_385._state else value_385.get()
                    value_387 = local_t2p_l49_dfa465f779_379
                    value_388 = value_387
                    if math.isnan(value_388):
                        value_388 = 0
                    elif math.isinf(value_388):
                        value_388 = ((1 << 64) - 1) if value_388 > 0 else 0
                    else:
                        value_388 = int(value_388)
                    value_389 = int(value_388) & ((1 << 64) - 1)
                    if value_389 < 0 or value_389 >= len(value_386.cells):
                        raise PortableFault(1, None)
                    value_390 = value_386.cells[value_389]
                    value_390 = value_390._value if not value_390._state else value_390.get()
                    value_391 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_390, True)
                    value_392 = not (value_391)
                    if value_392:
                        local_t2p_l48_6e13c3f6c3_377 = False
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_393 = local_t2p_l49_dfa465f779_379
                    value_394 = value_393 + 1.0
                    local_t2p_l49_dfa465f779_379 = value_394
                except _Continue:
                    continue
                except _Break:
                    break
            value_395 = local_t2p_l48_6e13c3f6c3_377
            value_396 = value_395
            if value_395:
                value_397 = local_t2p_l33_2273933e52_8
                value_398 = local_t2p_l39_f5e4bdac94_185
                value_399 = local_t2p_l42_cf6373f4d7_274
                value_400 = fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, value_397, value_398, value_399, True)
                value_401 = not (value_400)
                value_396 = value_401
            if value_396:
                value_402 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                return value_402
            else:
                pass
            value_403 = local_t2p_l42_cf6373f4d7_274
            value_404 = local_t2p_l43_afdf41e8b9_276
            value_405 = value_403 - value_404
            value_406 = value_405 >= 2.0
            value_407 = value_406
            if value_406:
                value_408 = local_t2p_l33_2273933e52_8
                value_409 = local_t2p_l43_afdf41e8b9_276
                value_410 = local_t2p_l43_afdf41e8b9_276
                value_411 = value_410 + 2.0
                value_412 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_408, value_409, value_411, True)
                value_413 = value_412 == "0x"
                value_407 = value_413
            if value_407:
                value_414 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                return value_414
            else:
                pass
        else:
            pass
        value_415 = local_t2p_l45_43479e4ff3_340
        local_t2p_l50_a93244f920_415 = value_415
        value_417 = local_t2p_l42_cf6373f4d7_274
        value_418 = local_t2p_l40_8779ef86a9_206
        value_419 = value_417 < value_418
        value_420 = value_419
        if value_419:
            value_421 = local_t2p_l42_cf6373f4d7_274
            value_422 = value_421 + 1.0
            value_423 = local_t2p_l40_8779ef86a9_206
            value_424 = value_422 < value_423
            value_420 = value_424
        if value_420:
            local_t2p_l51_495981ac44_424 = 0.0
            value_426 = local_t2p_l42_cf6373f4d7_274
            value_427 = value_426 + 1.0
            local_t2p_l52_4223434bf1_427 = value_427
            while True:
                value_429 = local_t2p_l52_4223434bf1_427
                value_430 = local_t2p_l40_8779ef86a9_206
                value_431 = value_429 < value_430
                value_432 = value_431
                if not value_432:
                    break
                try:
                    value_433 = local_t2p_l33_2273933e52_8
                    if value_433 is None:
                        raise PortableFault(1, None)
                    value_434 = value_433._value if not value_433._state else value_433.get()
                    value_435 = local_t2p_l52_4223434bf1_427
                    value_436 = value_435
                    if math.isnan(value_436):
                        value_436 = 0
                    elif math.isinf(value_436):
                        value_436 = ((1 << 64) - 1) if value_436 > 0 else 0
                    else:
                        value_436 = int(value_436)
                    value_437 = int(value_436) & ((1 << 64) - 1)
                    if value_437 < 0 or value_437 >= len(value_434.cells):
                        raise PortableFault(1, None)
                    value_438 = value_434.cells[value_437]
                    value_438 = value_438._value if not value_438._state else value_438.get()
                    value_439 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_438, True)
                    value_440 = not (value_439)
                    if value_440:
                        value_441 = local_t2p_l31_c45a39a612_0
                        value_442 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_441, True)
                        return value_442
                    else:
                        pass
                    value_443 = local_t2p_l51_495981ac44_424
                    value_444 = value_443 * 10.0
                    value_445 = local_t2p_l33_2273933e52_8
                    if value_445 is None:
                        raise PortableFault(1, None)
                    value_446 = value_445._value if not value_445._state else value_445.get()
                    value_447 = local_t2p_l52_4223434bf1_427
                    value_448 = value_447
                    if math.isnan(value_448):
                        value_448 = 0
                    elif math.isinf(value_448):
                        value_448 = ((1 << 64) - 1) if value_448 > 0 else 0
                    else:
                        value_448 = int(value_448)
                    value_449 = int(value_448) & ((1 << 64) - 1)
                    if value_449 < 0 or value_449 >= len(value_446.cells):
                        raise PortableFault(1, None)
                    value_450 = value_446.cells[value_449]
                    value_450 = value_450._value if not value_450._state else value_450.get()
                    value_451 = value_444 + value_450
                    value_452 = value_451 - 48.0
                    local_t2p_l51_495981ac44_424 = value_452
                    value_453 = local_t2p_l51_495981ac44_424
                    value_454 = value_453 > 65535.0
                    if value_454:
                        value_455 = local_t2p_l31_c45a39a612_0
                        value_456 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_455, True)
                        return value_456
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_457 = local_t2p_l52_4223434bf1_427
                    value_458 = value_457 + 1.0
                    local_t2p_l52_4223434bf1_427 = value_458
                except _Continue:
                    continue
                except _Break:
                    break
            value_459 = local_t2p_l37_91a9f6584d_137
            value_460 = value_459 == "http"
            value_461 = value_460
            if not value_460:
                value_462 = local_t2p_l37_91a9f6584d_137
                value_463 = value_462 == "ws"
                value_461 = value_463
            value_464 = value_461
            if value_461:
                value_465 = local_t2p_l51_495981ac44_424
                value_466 = value_465 == 80.0
                value_464 = value_466
            value_467 = value_464
            if not value_464:
                value_468 = local_t2p_l37_91a9f6584d_137
                value_469 = value_468 == "https"
                value_470 = value_469
                if not value_469:
                    value_471 = local_t2p_l37_91a9f6584d_137
                    value_472 = value_471 == "wss"
                    value_470 = value_472
                value_473 = value_470
                if value_470:
                    value_474 = local_t2p_l51_495981ac44_424
                    value_475 = value_474 == 443.0
                    value_473 = value_475
                value_467 = value_473
            local_t2p_l53_5fc9cb59f5_475 = value_467
            value_477 = local_t2p_l53_5fc9cb59f5_475
            value_478 = not (value_477)
            if value_478:
                value_479 = local_t2p_l50_a93244f920_415
                value_480 = local_t2p_l51_495981ac44_424
                local_t2p_l54_0591951947_480 = value_480
                value_482 = local_t2p_l54_0591951947_480
                value_483 = value_482 == 0.0
                if value_483:
                    value_484 = "0"
                else:
                    value_485 = local_t2p_l54_0591951947_480
                    value_486 = _t2p_float_text(value_485, 64, "Decimal")
                    value_484 = value_486
                value_487 = value_484
                value_488 = ":" + value_487
                value_489 = value_479 + value_488
                local_t2p_l50_a93244f920_415 = value_489
            else:
                pass
        else:
            pass
        value_490 = local_t2p_l37_91a9f6584d_137
        value_491 = value_490 + ":"
        value_492 = local_t2p_l45_43479e4ff3_340
        value_493 = local_t2p_l50_a93244f920_415
        value_494 = local_t2p_l38_1ba6fabe56_149
        if value_494:
            value_496 = local_t2p_l37_91a9f6584d_137
            value_497 = value_496 + "://"
            value_498 = local_t2p_l50_a93244f920_415
            value_499 = value_497 + value_498
            value_495 = value_499
        else:
            value_495 = "null"
        value_500 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8(value_491, value_492, value_493, value_495)
        local_t2p_l55_88de113ff7_500 = _Cell(value_500)
        value_502 = local_t2p_l55_88de113ff7_500
        value_503 = value_502
        return value_503
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = True
    try:
        value_3 = [_Cell(item) for item in ("protocol", "host", "hostname", "origin", "href",)]
        value_4 = _Vector(value_3, 5)
        local_t2p_l58_6c79e4146d_4 = _Cell(value_4)
        value_6 = local_t2p_l58_6c79e4146d_4
        value_7 = value_6
        local_t2p_l59_1390630493_7 = value_7
        local_t2p_l60_9f8a8b22eb_8 = 0.0
        while True:
            value_10 = local_t2p_l60_9f8a8b22eb_8
            value_11 = local_t2p_l59_1390630493_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l59_1390630493_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l60_9f8a8b22eb_8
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
                local_t2p_l61_2f58a2b6a6_23 = value_23
                value_25 = local_t2p_l61_2f58a2b6a6_23
                value_26 = "URL.views." + value_25
                value_27 = value_26 + ".get"
                value_28 = local_t2p_l57_b6d032597d_1
                value_29 = _Cell(value_28)
                value_30 = local_t2p_l61_2f58a2b6a6_23
                value_31 = _Cell(value_30)
                def value_32(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_33 = capture0._value if not capture0._state else capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1._value if not capture1._state else capture1.get()
                        value_36 = _Cell(value_35)
                        return value_32(value_34, value_36)
                    return _Function(fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa, invoke, clone, state._function_code(fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa), (state, capture0, capture1,))
                value_37 = value_32(value_29, value_31)
                value_38 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_27, value_37, True)
                local_t2p_l62_b3013a9588_38 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l63_db453540ac_40 = _Cell(value_40)
                value_42 = local_t2p_l61_2f58a2b6a6_23
                value_43 = value_42 != "origin"
                if value_43:
                    value_44 = local_t2p_l61_2f58a2b6a6_23
                    value_45 = "URL.views." + value_44
                    value_46 = value_45 + ".set"
                    def value_47():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_47()
                        return _Function(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, invoke, clone, state._function_code(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b), (state, ))
                    value_48 = value_47()
                    value_49 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_46, value_48, True)
                    local_t2p_l63_db453540ac_40._value = value_49
                    local_t2p_l63_db453540ac_40._state = 0
                else:
                    pass
                value_50 = local_t2p_l56_3eec12e389_0
                value_51 = local_t2p_l61_2f58a2b6a6_23
                value_52 = local_t2p_l62_b3013a9588_38
                value_53 = local_t2p_l63_db453540ac_40._value if not local_t2p_l63_db453540ac_40._state else local_t2p_l63_db453540ac_40.get()
                value_54 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_50, value_51, value_52, value_53, True, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l60_9f8a8b22eb_8
                value_56 = value_55 + 1.0
                local_t2p_l60_9f8a8b22eb_8 = value_56
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a(state, local_t2p_l64_adcd6ff785_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
    try:
        value_2 = local_t2p_l64_adcd6ff785_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l65_f9c133897b_5 = _Cell(value_5)
        value_7 = local_t2p_l65_f9c133897b_5
        value_8 = value_7
        local_t2p_l66_5e235f308e_8 = value_8
        value_10 = local_t2p_l66_5e235f308e_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l66_5e235f308e_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = 0.0
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            if value_20 < 0 or value_20 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_21 = value_18.cells[value_20]
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = value_21 != 47.0
            value_16 = value_22
        if value_16:
            return False
        else:
            pass
        local_t2p_l67_c324e1f797_22 = 1.0
        local_t2p_l68_7c1e8a52bd_23 = 1.0
        while True:
            value_25 = local_t2p_l68_7c1e8a52bd_23
            value_26 = local_t2p_l66_5e235f308e_8
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_25 <= value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = local_t2p_l68_7c1e8a52bd_23
                value_34 = local_t2p_l66_5e235f308e_8
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_33 == value_38
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l66_5e235f308e_8
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = local_t2p_l68_7c1e8a52bd_23
                    value_44 = value_43
                    if math.isnan(value_44):
                        value_44 = 0
                    elif math.isinf(value_44):
                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                    else:
                        value_44 = int(value_44)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    if value_45 < 0 or value_45 >= len(value_42.cells):
                        raise PortableFault(1, None)
                    value_46 = value_42.cells[value_45]
                    value_46 = value_46._value if not value_46._state else value_46.get()
                    value_47 = value_46 == 47.0
                    value_40 = value_47
                if value_40:
                    value_48 = local_t2p_l68_7c1e8a52bd_23
                    value_49 = local_t2p_l67_c324e1f797_22
                    value_50 = value_48 == value_49
                    value_51 = value_50
                    if value_50:
                        value_52 = local_t2p_l68_7c1e8a52bd_23
                        value_53 = local_t2p_l66_5e235f308e_8
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53._value if not value_53._state else value_53.get()
                        value_55 = len(value_54.cells)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        value_57 = float(value_56)
                        value_58 = value_52 < value_57
                        value_51 = value_58
                    value_59 = value_51
                    if not value_51:
                        value_60 = local_t2p_l68_7c1e8a52bd_23
                        value_61 = local_t2p_l67_c324e1f797_22
                        value_62 = value_60 - value_61
                        value_63 = value_62 == 1.0
                        value_64 = value_63
                        if value_63:
                            value_65 = local_t2p_l66_5e235f308e_8
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65._value if not value_65._state else value_65.get()
                            value_67 = local_t2p_l67_c324e1f797_22
                            value_68 = value_67
                            if math.isnan(value_68):
                                value_68 = 0
                            elif math.isinf(value_68):
                                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                            else:
                                value_68 = int(value_68)
                            value_69 = int(value_68) & ((1 << 64) - 1)
                            if value_69 < 0 or value_69 >= len(value_66.cells):
                                raise PortableFault(1, None)
                            value_70 = value_66.cells[value_69]
                            value_70 = value_70._value if not value_70._state else value_70.get()
                            value_71 = value_70 == 46.0
                            value_64 = value_71
                        value_59 = value_64
                    value_72 = value_59
                    if not value_59:
                        value_73 = local_t2p_l68_7c1e8a52bd_23
                        value_74 = local_t2p_l67_c324e1f797_22
                        value_75 = value_73 - value_74
                        value_76 = value_75 == 2.0
                        value_77 = value_76
                        if value_76:
                            value_78 = local_t2p_l66_5e235f308e_8
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78._value if not value_78._state else value_78.get()
                            value_80 = local_t2p_l67_c324e1f797_22
                            value_81 = value_80
                            if math.isnan(value_81):
                                value_81 = 0
                            elif math.isinf(value_81):
                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                            else:
                                value_81 = int(value_81)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                raise PortableFault(1, None)
                            value_83 = value_79.cells[value_82]
                            value_83 = value_83._value if not value_83._state else value_83.get()
                            value_84 = value_83 == 46.0
                            value_77 = value_84
                        value_85 = value_77
                        if value_77:
                            value_86 = local_t2p_l66_5e235f308e_8
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86._value if not value_86._state else value_86.get()
                            value_88 = local_t2p_l67_c324e1f797_22
                            value_89 = value_88 + 1.0
                            value_90 = value_89
                            if math.isnan(value_90):
                                value_90 = 0
                            elif math.isinf(value_90):
                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                            else:
                                value_90 = int(value_90)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            if value_91 < 0 or value_91 >= len(value_87.cells):
                                raise PortableFault(1, None)
                            value_92 = value_87.cells[value_91]
                            value_92 = value_92._value if not value_92._state else value_92.get()
                            value_93 = value_92 == 46.0
                            value_85 = value_93
                        value_72 = value_85
                    if value_72:
                        return False
                    else:
                        pass
                    value_94 = local_t2p_l68_7c1e8a52bd_23
                    value_95 = value_94 + 1.0
                    local_t2p_l67_c324e1f797_22 = value_95
                else:
                    value_96 = local_t2p_l66_5e235f308e_8
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = local_t2p_l68_7c1e8a52bd_23
                    value_99 = value_98
                    if math.isnan(value_99):
                        value_99 = 0
                    elif math.isinf(value_99):
                        value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                    else:
                        value_99 = int(value_99)
                    value_100 = int(value_99) & ((1 << 64) - 1)
                    if value_100 < 0 or value_100 >= len(value_97.cells):
                        raise PortableFault(1, None)
                    value_101 = value_97.cells[value_100]
                    value_101 = value_101._value if not value_101._state else value_101.get()
                    local_t2p_l69_b7c6e616fa_101 = value_101
                    value_103 = local_t2p_l69_b7c6e616fa_101
                    value_104 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_103, True)
                    value_105 = not (value_104)
                    value_106 = value_105
                    if value_105:
                        value_107 = local_t2p_l69_b7c6e616fa_101
                        value_108 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_107, True)
                        value_109 = not (value_108)
                        value_106 = value_109
                    value_110 = value_106
                    if value_106:
                        value_111 = local_t2p_l69_b7c6e616fa_101
                        value_112 = value_111 != 45.0
                        value_110 = value_112
                    value_113 = value_110
                    if value_110:
                        value_114 = local_t2p_l69_b7c6e616fa_101
                        value_115 = value_114 != 46.0
                        value_113 = value_115
                    value_116 = value_113
                    if value_113:
                        value_117 = local_t2p_l69_b7c6e616fa_101
                        value_118 = value_117 != 95.0
                        value_116 = value_118
                    value_119 = value_116
                    if value_116:
                        value_120 = local_t2p_l69_b7c6e616fa_101
                        value_121 = value_120 != 126.0
                        value_119 = value_121
                    if value_119:
                        return False
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_122 = local_t2p_l68_7c1e8a52bd_23
                value_123 = value_122 + 1.0
                local_t2p_l68_7c1e8a52bd_23 = value_123
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4, local_t2p_l75_8904cfc5f1_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
        local_t2p_l74_dfd2936577_4 = local_t2p_l74_dfd2936577_4._value if not local_t2p_l74_dfd2936577_4._state else local_t2p_l74_dfd2936577_4.get()
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = True
    try:
        value_7 = local_t2p_l70_df915044d4_0
        value_8 = local_t2p_l74_dfd2936577_4
        value_9 = fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, value_7, value_8, True)
        local_t2p_l76_7abea40ec6_9 = value_9
        value_11 = local_t2p_l71_410ee583b3_1
        value_12 = value_11 == "href"
        if value_12:
            value_13 = local_t2p_l76_7abea40ec6_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            value_16 = value_15 == ""
            if value_16:
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: URL serialization needs its original path protocol", True)
                value_17 = value_18
            else:
                value_19 = local_t2p_l76_7abea40ec6_9
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_21, True)
                value_17 = value_22
            return value_17
        else:
            pass
        value_23 = local_t2p_l76_7abea40ec6_9
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
        local_t2p_l77_93acd82ba8_25 = value_25
        value_27 = local_t2p_l71_410ee583b3_1
        value_28 = value_27 == "protocol"
        if value_28:
            value_29 = local_t2p_l77_93acd82ba8_25
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
            value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_31, True)
            return value_32
        else:
            pass
        value_33 = local_t2p_l71_410ee583b3_1
        value_34 = value_33 == "host"
        if value_34:
            value_35 = local_t2p_l77_93acd82ba8_25
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_37, True)
            return value_38
        else:
            pass
        value_39 = local_t2p_l71_410ee583b3_1
        value_40 = value_39 == "hostname"
        if value_40:
            value_41 = local_t2p_l77_93acd82ba8_25
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_43, True)
            return value_44
        else:
            pass
        value_45 = local_t2p_l77_93acd82ba8_25
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b"
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: URL setters require mutable URL state", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
