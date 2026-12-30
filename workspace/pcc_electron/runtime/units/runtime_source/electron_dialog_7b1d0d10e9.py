# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6469616c6f675f7473_s4a734469616c6f67486f73745f363230"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_isWindow_cb4fb88ff8(self):
        return self._cell(1)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(2)

    @property
    def _slot_close_310ff20014(self):
        return self._cell(3)

class Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6469616c6f675f7473_s4a73456c656374726f6e4469616c6f675f373736"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(3)

    @property
    def _slot_normalizer_fbbb4f94f1(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = False
def fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03"
    global _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dialog requires its native desktop host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5"
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0):
                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0):
                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a), (state, ))
        value_8 = value_7()
        value_9 = Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(value_2, value_4, value_6, value_8)
        local_t2p_l0_f2d30b3280_9 = _Cell(value_9)
        value_11 = local_t2p_l0_f2d30b3280_9
        value_12 = value_11
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = False
def fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = True
    try:
        value_4 = local_t2p_l1_135d58562b_0
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5, True)
        local_t2p_l4_683efe3e44_6 = value_6
        value_8 = local_t2p_l4_683efe3e44_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        if value_10:
            value_12 = local_t2p_l3_4724bf89c3_2
            value_11 = value_12
        else:
            value_13 = local_t2p_l4_683efe3e44_6
            value_11 = value_13
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = False
def fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireString__849840766e"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = value_3.tag
        value_5 = value_4 != 4
        if value_5:
            value_6 = local_t2p_l6_67104717c4_1
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = False
def fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l8_73d7c64049_1
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = False
def fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, local_t2p_l9_48b1474cb7_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = True
    try:
        value_2 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l10_bfb1783f2d_5 = _Cell(value_5)
        value_7 = local_t2p_l10_bfb1783f2d_5
        value_8 = value_7
        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_2, "isArray", value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = False
def fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = True
    try:
        value_3 = None
        try:
            try:
                value_5 = local_t2p_l11_3de17e38ad_0
                value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_5, True)
            except _Thrown as value_4:
                if value_4.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l13_7c5e0b83ce_6 = _Cell(value_4.value)
                else:
                    raise
        except BaseException as value_4:
            value_3 = value_4
        if not isinstance(value_3, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_3):
                    pass
            except BaseException as value_4:
                value_3 = value_4
        if value_3 is not None:
            raise value_3
        value_8 = local_t2p_l12_ce5cecb714_1
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_8, True)
        raise _Return(value_9)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = False
def fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, local_t2p_l14_1e0578a88a_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = True
    try:
        value_2 = local_t2p_l14_1e0578a88a_0
        value_3 = value_2.tag
        value_4 = value_3 != 4
        if value_4:
            value_5 = local_t2p_l14_1e0578a88a_0
            return value_5
        else:
            pass
        value_6 = local_t2p_l14_1e0578a88a_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "replaceAll", True)
        local_t2p_l15_c11a0aeb31_7 = value_7
        value_9 = local_t2p_l15_c11a0aeb31_7
        value_10 = local_t2p_l14_1e0578a88a_0
        value_11 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681(state, "&(&?)", "g", True)
        value_12 = _Cell(value_11)
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "$1", True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_12, value_14], 2)
        local_t2p_l16_0ee134e0ea_15 = _Cell(value_15)
        value_17 = local_t2p_l16_0ee134e0ea_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_18, "e.replaceAll", True, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = False
def fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = True
    try:
        value_3 = local_t2p_l18_8601e4b9fd_1
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_3, value_4, True)
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l17_abcbcd630c_0
            value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "length", True)
            value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_8, True)
            value_10 = value_9 > 1.0
            value_6 = value_10
        if value_6:
            value_11 = 1.0
        else:
            value_11 = 0.0
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_11, True)
        local_t2p_l19_4c1a73dcb3_12 = _Cell(value_12)
        value_14 = local_t2p_l17_abcbcd630c_0
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "entries", True)
        value_16 = local_t2p_l17_abcbcd630c_0
        value_17 = _Vector([], 0)
        local_t2p_l20_414de710bd_17 = _Cell(value_17)
        value_19 = local_t2p_l20_414de710bd_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_20, "n.entries", True, True)
        local_t2p_l21_5df930dc86_21 = value_21
        value_23 = local_t2p_l21_5df930dc86_21
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_23, True)
        local_t2p_l22_ac72df1520_24 = value_24
        value_26 = None
        try:
            try:
                value_28 = local_t2p_l22_ac72df1520_24
                value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_28, 0.0, True)
                local_t2p_l23_70c7383ef8_29 = value_29
                while True:
                    value_31 = local_t2p_l23_70c7383ef8_29
                    value_32 = value_31 >= 0.0
                    value_33 = value_32
                    if not value_33:
                        break
                    try:
                        value_34 = local_t2p_l22_ac72df1520_24
                        value_35 = local_t2p_l23_70c7383ef8_29
                        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_34, value_35, True)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_36, True)
                        local_t2p_l24_80c640f929_37 = value_37
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        local_t2p_l25_e68f9c066f_39 = _Cell(value_39)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        local_t2p_l26_3953cfda15_41 = _Cell(value_41)
                        value_43 = None
                        try:
                            try:
                                def value_45():
                                    nonlocal local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l23_70c7383ef8_29
                                    value_46 = local_t2p_l24_80c640f929_37
                                    value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_46, 0.0, True)
                                    local_t2p_l27_bbe1d21ecf_47 = value_47
                                    value_49 = local_t2p_l27_bbe1d21ecf_47
                                    value_50 = value_49 >= 0.0
                                    if value_50:
                                        value_51 = local_t2p_l24_80c640f929_37
                                        value_52 = local_t2p_l27_bbe1d21ecf_47
                                        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_51, value_52, True)
                                        local_t2p_l25_e68f9c066f_39._value = value_53
                                        local_t2p_l25_e68f9c066f_39._state = 0
                                        value_54 = local_t2p_l24_80c640f929_37
                                        value_55 = local_t2p_l27_bbe1d21ecf_47
                                        value_56 = value_55 + 1.0
                                        value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_54, value_56, True)
                                        local_t2p_l28_fa5f01525c_57 = value_57
                                        value_59 = local_t2p_l28_fa5f01525c_57
                                        value_60 = value_59 >= 0.0
                                        if value_60:
                                            value_61 = local_t2p_l24_80c640f929_37
                                            value_62 = local_t2p_l28_fa5f01525c_57
                                            value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_61, value_62, True)
                                            local_t2p_l26_3953cfda15_41._value = value_63
                                            local_t2p_l26_3953cfda15_41._state = 0
                                        else:
                                            pass
                                    else:
                                        pass
                                    value_64 = local_t2p_l24_80c640f929_37
                                    value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_64, True)
                                value_45()
                            except _Thrown as value_44:
                                if value_44.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l29_4c5d1997b2_65 = _Cell(value_44.value)
                                    value_67 = local_t2p_l24_80c640f929_37
                                    value_68 = local_t2p_l29_4c5d1997b2_65._value if not local_t2p_l29_4c5d1997b2_65._state else local_t2p_l29_4c5d1997b2_65.get()
                                    value_69 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_67, value_68, True)
                                else:
                                    raise
                        except BaseException as value_44:
                            value_43 = value_44
                        if not isinstance(value_43, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_43):
                                    pass
                            except BaseException as value_44:
                                value_43 = value_44
                        if value_43 is not None:
                            raise value_43
                        value_70 = local_t2p_l26_3953cfda15_41._value if not local_t2p_l26_3953cfda15_41._state else local_t2p_l26_3953cfda15_41.get()
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "toLowerCase", True)
                        value_72 = local_t2p_l26_3953cfda15_41._value if not local_t2p_l26_3953cfda15_41._state else local_t2p_l26_3953cfda15_41.get()
                        def value_73():
                            nonlocal local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l23_70c7383ef8_29
                            value_74 = _Vector([], 0)
                            local_t2p_l30_f4b3324412_74 = _Cell(value_74)
                            value_76 = local_t2p_l30_f4b3324412_74
                            value_77 = value_76
                            return value_77
                        value_78 = value_73()
                        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_71, value_72, value_78, "t.toLowerCase", True, True)
                        local_t2p_l31_c45a39a612_79 = value_79
                        value_81 = local_t2p_l31_c45a39a612_79
                        value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "cancel", True)
                        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_81, value_82, True)
                        value_84 = value_83
                        if not value_83:
                            value_85 = local_t2p_l31_c45a39a612_79
                            value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "no", True)
                            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_85, value_86, True)
                            value_84 = value_87
                        if value_84:
                            def value_88():
                                nonlocal local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l23_70c7383ef8_29
                                value_89 = local_t2p_l25_e68f9c066f_39._value if not local_t2p_l25_e68f9c066f_39._state else local_t2p_l25_e68f9c066f_39.get()
                                local_t2p_l19_4c1a73dcb3_12._value = value_89
                                local_t2p_l19_4c1a73dcb3_12._state = 0
                                value_90 = local_t2p_l22_ac72df1520_24
                                value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_90, True)
                                value_92 = local_t2p_l19_4c1a73dcb3_12._value if not local_t2p_l19_4c1a73dcb3_12._state else local_t2p_l19_4c1a73dcb3_12.get()
                                raise _Return(value_92)
                            value_88()
                        else:
                            pass
                        value_93 = local_t2p_l22_ac72df1520_24
                        value_94 = local_t2p_l23_70c7383ef8_29
                        value_95 = value_94 + 1.0
                        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_93, value_95, True)
                        local_t2p_l23_70c7383ef8_29 = value_96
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
            except _Thrown as value_27:
                if value_27.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l32_adacdc6612_96 = _Cell(value_27.value)
                    value_98 = local_t2p_l22_ac72df1520_24
                    value_99 = local_t2p_l32_adacdc6612_96._value if not local_t2p_l32_adacdc6612_96._state else local_t2p_l32_adacdc6612_96.get()
                    value_100 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_98, value_99, True)
                    raise _Return(value_100)
                else:
                    raise
        except BaseException as value_27:
            value_26 = value_27
        if not isinstance(value_26, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_26):
                    pass
            except BaseException as value_27:
                value_26 = value_27
        if value_26 is not None:
            raise value_26
        value_101 = local_t2p_l19_4c1a73dcb3_12._value if not local_t2p_l19_4c1a73dcb3_12._state else local_t2p_l19_4c1a73dcb3_12.get()
        raise _Return(value_101)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = False
def fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb, unit_10a897eda7c4, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_6 = value_5.tag
        value_7 = value_6 == 0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l36_817f2a98e4_3._value = value_12
            local_t2p_l36_817f2a98e4_3._state = 0
            value_13 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "none", True)
            value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "type", value_14, True)
            value_16 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "message", value_17, True)
        else:
            pass
        value_19 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_20 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_20 = _Cell(value_20)
        value_22 = local_t2p_l37_91a9f6584d_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_23, True)
        value_25 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_19, "buttons", value_24, True)
        local_t2p_l38_1ba6fabe56_25 = _Cell(value_25)
        value_27 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "cancelId", True)
        local_t2p_l39_f5e4bdac94_28 = _Cell(value_28)
        value_30 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "signal", True)
        local_t2p_l40_8779ef86a9_31 = value_31
        value_33 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_35 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_33, "checkboxLabel", value_34, True)
        local_t2p_l41_2e65edf862_35 = value_35
        value_37 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "checkboxChecked", True)
        local_t2p_l42_cf6373f4d7_38 = value_38
        value_40 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_41 = -(1.0)
        value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_41, True)
        value_43 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_40, "defaultId", value_42, True)
        local_t2p_l43_afdf41e8b9_43 = value_43
        value_45 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_47 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_45, "detail", value_46, True)
        local_t2p_l44_98e87f3811_47 = value_47
        value_49 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_51 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_49, "icon", value_50, True)
        local_t2p_l45_43479e4ff3_51 = value_51
        value_53 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_55 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_53, "textWidth", value_54, True)
        local_t2p_l46_1d7e83e9bb_55 = value_55
        value_57 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        value_59 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_57, "noLink", value_58, True)
        local_t2p_l47_e24738c294_59 = value_59
        value_61 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_63 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_61, "message", value_62, True)
        local_t2p_l48_6e13c3f6c3_63 = value_63
        value_65 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_67 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_65, "title", value_66, True)
        local_t2p_l49_dfa465f779_67 = value_67
        value_69 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "none", True)
        value_71 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_69, "type", value_70, True)
        local_t2p_l50_a93244f920_71 = value_71
        value_73 = []
        for value_74 in (
            ("none",),
            ("info",),
            ("warning",),
            ("error",),
            ("question",),
        ):
            value_75 = _Cell(value_74[0])
            value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_75)
            value_77 = _Cell(value_76)
            value_73.append(value_77)
        value_78 = _Vector(value_73, 5)
        local_t2p_l51_495981ac44_78 = _Cell(value_78)
        value_80 = local_t2p_l51_495981ac44_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_81, True)
        local_t2p_l52_4223434bf1_82 = value_82
        value_84 = local_t2p_l52_4223434bf1_82
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "indexOf", True)
        local_t2p_l53_5fc9cb59f5_85 = value_85
        value_87 = local_t2p_l53_5fc9cb59f5_85
        value_88 = local_t2p_l52_4223434bf1_82
        value_89 = local_t2p_l50_a93244f920_71
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l54_0591951947_91 = _Cell(value_91)
        value_93 = local_t2p_l54_0591951947_91
        value_94 = value_93
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_94, "[\"none\",\"info\",\"warning\",\"error\",\"question\"].indexOf", True, True)
        local_t2p_l55_88de113ff7_95 = value_95
        value_97 = local_t2p_l55_88de113ff7_95
        value_98 = -(1.0)
        value_99 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_98, True)
        value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_97, value_99, True)
        if value_100:
            value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid message box type", True)
            return value_101
        else:
            pass
        value_102 = local_t2p_l38_1ba6fabe56_25._value if not local_t2p_l38_1ba6fabe56_25._state else local_t2p_l38_1ba6fabe56_25.get()
        value_103 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_102, True)
        value_104 = not (value_103)
        if value_104:
            value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Buttons must be an array", True)
            return value_105
        else:
            pass
        value_106 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "normalizeAccessKeys", True)
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_109 = local_t2p_l38_1ba6fabe56_25._value if not local_t2p_l38_1ba6fabe56_25._state else local_t2p_l38_1ba6fabe56_25.get()
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "map", True)
            value_111 = local_t2p_l38_1ba6fabe56_25._value if not local_t2p_l38_1ba6fabe56_25._state else local_t2p_l38_1ba6fabe56_25.get()
            value_112 = local_t2p_l33_2273933e52_0
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
            value_115 = _Cell(value_114)
            value_116 = _Vector([value_115], 1)
            local_t2p_l56_3eec12e389_116 = _Cell(value_116)
            value_118 = local_t2p_l56_3eec12e389_116
            value_119 = value_118
            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_119, "n.map", True, True)
            local_t2p_l38_1ba6fabe56_25._value = value_120
            local_t2p_l38_1ba6fabe56_25._state = 0
        else:
            pass
        value_121 = local_t2p_l49_dfa465f779_67
        value_122 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_121, "Title must be a string", True)
        value_123 = local_t2p_l47_e24738c294_59
        value_124 = value_123.tag
        value_125 = value_124 != 2
        if value_125:
            value_126 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "noLink must be a boolean", True)
            return value_126
        else:
            pass
        value_127 = local_t2p_l48_6e13c3f6c3_63
        value_128 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_127, "Message must be a string", True)
        value_129 = local_t2p_l44_98e87f3811_47
        value_130 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_129, "Detail must be a string", True)
        value_131 = local_t2p_l41_2e65edf862_35
        value_132 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_131, "checkboxLabel must be a string", True)
        value_133 = local_t2p_l42_cf6373f4d7_38
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_133, True)
        local_t2p_l57_b6d032597d_134 = value_134
        value_136 = local_t2p_l57_b6d032597d_134
        value_137 = value_136
        if value_136:
            value_138 = local_t2p_l41_2e65edf862_35
            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
            value_140 = not (value_139)
            value_137 = value_140
        if value_137:
            value_141 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_141, "checkboxChecked requires that checkboxLabel also be passed", True)
            value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_142, True)
            return value_143
        else:
            pass
        value_144 = local_t2p_l39_f5e4bdac94_28._value if not local_t2p_l39_f5e4bdac94_28._state else local_t2p_l39_f5e4bdac94_28.get()
        value_145 = value_144.tag
        value_146 = value_145 == 0
        value_147 = value_146
        if not value_146:
            value_148 = local_t2p_l39_f5e4bdac94_28._value if not local_t2p_l39_f5e4bdac94_28._state else local_t2p_l39_f5e4bdac94_28.get()
            value_149 = value_148.tag
            value_150 = value_149 == 1
            value_147 = value_150
        if value_147:
            value_151 = local_t2p_l38_1ba6fabe56_25._value if not local_t2p_l38_1ba6fabe56_25._state else local_t2p_l38_1ba6fabe56_25.get()
            value_152 = local_t2p_l43_afdf41e8b9_43
            value_153 = fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, value_151, value_152, True)
            local_t2p_l39_f5e4bdac94_28._value = value_153
            local_t2p_l39_f5e4bdac94_28._state = 0
        else:
            pass
        value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l58_6c79e4146d_154 = _Cell(value_154)
        value_156 = local_t2p_l40_8779ef86a9_31
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
        if value_157:
            value_158 = None
            try:
                value_160 = local_t2p_l33_2273933e52_0
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_159 = value_161
            except PortableFault as value_162:
                value_158 = value_162
                value_159 = None
            value_163 = local_t2p_l33_2273933e52_0
            if value_163 is None:
                raise PortableFault(1, None)
            value_164 = value_163._value if not value_163._state else value_163.get()
            value_165 = (value_164._fields[2].get() if value_164._addressed & (1 << 2) else value_164._fields[2])
            value_166 = value_165 + 1.0
            if value_158 is not None:
                raise value_158
            value_159._cell(2).value = value_166
            value_167 = local_t2p_l33_2273933e52_0
            if value_167 is None:
                raise PortableFault(1, None)
            value_168 = value_167._value if not value_167._state else value_167.get()
            value_169 = (value_168._fields[2].get() if value_168._addressed & (1 << 2) else value_168._fields[2])
            local_t2p_l59_1390630493_169 = value_169
            value_171 = local_t2p_l59_1390630493_169
            value_172 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_171, True)
            local_t2p_l58_6c79e4146d_154._value = value_172
            local_t2p_l58_6c79e4146d_154._state = 0
            value_173 = local_t2p_l40_8779ef86a9_31
            value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "aborted", True)
            value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
            if value_175:
                value_176 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l60_9f8a8b22eb_176 = value_176
                value_178 = local_t2p_l60_9f8a8b22eb_176
                value_179 = local_t2p_l39_f5e4bdac94_28._value if not local_t2p_l39_f5e4bdac94_28._state else local_t2p_l39_f5e4bdac94_28.get()
                value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_178, "cancelId", value_179, True)
                value_181 = local_t2p_l60_9f8a8b22eb_176
                value_182 = local_t2p_l57_b6d032597d_134
                value_183 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_182, True)
                value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_181, "checkboxChecked", value_183, True)
                value_185 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                value_186 = local_t2p_l60_9f8a8b22eb_176
                value_187 = _Cell(value_186)
                value_188 = _Vector([value_187], 1)
                local_t2p_l61_2f58a2b6a6_188 = _Cell(value_188)
                value_190 = local_t2p_l61_2f58a2b6a6_188
                value_191 = value_190
                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_185, "resolve", value_191, True)
                return value_192
            else:
                pass
            value_193 = local_t2p_l33_2273933e52_0
            value_194 = _Cell(value_193)
            value_195 = local_t2p_l59_1390630493_169
            value_196 = _Cell(value_195)
            def value_197(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_198 = capture0._value if not capture0._state else capture0.get()
                    value_199 = _Cell(value_198)
                    value_200 = capture1._value if not capture1._state else capture1.get()
                    value_201 = _Cell(value_200)
                    return value_197(value_199, value_201)
                return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1), (state, capture0, capture1,))
            value_202 = value_197(value_194, value_196)
            value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>s._closeMessageBox(_)", False, True, value_202, True)
            local_t2p_l62_b3013a9588_203 = value_203
            value_205 = local_t2p_l40_8779ef86a9_31
            value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_205, "addEventListener", True)
            value_207 = local_t2p_l40_8779ef86a9_31
            value_208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "abort", True)
            value_209 = _Cell(value_208)
            value_210 = local_t2p_l62_b3013a9588_203
            value_211 = _Cell(value_210)
            value_212 = _Vector([value_209, value_211], 2)
            local_t2p_l63_db453540ac_212 = _Cell(value_212)
            value_214 = local_t2p_l63_db453540ac_212
            value_215 = value_214
            value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_206, value_207, value_215, "a.addEventListener", True, True)
        else:
            pass
        value_217 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l64_adcd6ff785_217 = value_217
        value_219 = local_t2p_l64_adcd6ff785_217
        value_220 = local_t2p_l35_b2aa569bbd_2
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_219, "window", value_220, True)
        value_222 = local_t2p_l64_adcd6ff785_217
        value_223 = local_t2p_l55_88de113ff7_95
        value_224 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_222, "messageBoxType", value_223, True)
        value_225 = local_t2p_l64_adcd6ff785_217
        value_226 = local_t2p_l38_1ba6fabe56_25._value if not local_t2p_l38_1ba6fabe56_25._state else local_t2p_l38_1ba6fabe56_25.get()
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_225, "buttons", value_226, True)
        value_228 = local_t2p_l64_adcd6ff785_217
        value_229 = local_t2p_l58_6c79e4146d_154._value if not local_t2p_l58_6c79e4146d_154._state else local_t2p_l58_6c79e4146d_154.get()
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "id", value_229, True)
        value_231 = local_t2p_l64_adcd6ff785_217
        value_232 = local_t2p_l43_afdf41e8b9_43
        value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, "defaultId", value_232, True)
        value_234 = local_t2p_l64_adcd6ff785_217
        value_235 = local_t2p_l39_f5e4bdac94_28._value if not local_t2p_l39_f5e4bdac94_28._state else local_t2p_l39_f5e4bdac94_28.get()
        value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_234, "cancelId", value_235, True)
        value_237 = local_t2p_l64_adcd6ff785_217
        value_238 = local_t2p_l47_e24738c294_59
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_237, "noLink", value_238, True)
        value_240 = local_t2p_l64_adcd6ff785_217
        value_241 = local_t2p_l49_dfa465f779_67
        value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_240, "title", value_241, True)
        value_243 = local_t2p_l64_adcd6ff785_217
        value_244 = local_t2p_l48_6e13c3f6c3_63
        value_245 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_243, "message", value_244, True)
        value_246 = local_t2p_l64_adcd6ff785_217
        value_247 = local_t2p_l44_98e87f3811_47
        value_248 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_246, "detail", value_247, True)
        value_249 = local_t2p_l64_adcd6ff785_217
        value_250 = local_t2p_l41_2e65edf862_35
        value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_249, "checkboxLabel", value_250, True)
        value_252 = local_t2p_l64_adcd6ff785_217
        value_253 = local_t2p_l57_b6d032597d_134
        value_254 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_253, True)
        value_255 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_252, "checkboxChecked", value_254, True)
        value_256 = local_t2p_l64_adcd6ff785_217
        value_257 = local_t2p_l45_43479e4ff3_51
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_256, "icon", value_257, True)
        value_259 = local_t2p_l64_adcd6ff785_217
        value_260 = local_t2p_l46_1d7e83e9bb_55
        value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, "textWidth", value_260, True)
        value_262 = local_t2p_l33_2273933e52_0
        if value_262 is None:
            raise PortableFault(1, None)
        value_263 = value_262._value if not value_262._state else value_262.get()
        value_264 = (value_263._fields[1].get() if value_263._addressed & (1 << 1) else value_263._fields[1])
        if value_264 is None:
            raise PortableFault(1, None)
        value_265 = value_264._value if not value_264._state else value_264.get()
        value_266 = (value_265._fields[2].get() if value_265._addressed & (1 << 2) else value_265._fields[2])
        value_267 = local_t2p_l34_ff37ecc8ca_1
        value_268 = local_t2p_l64_adcd6ff785_217
        if value_266 is None:
            raise PortableFault(1, None)
        value_269 = value_266.invoke(value_267, value_268)
        return value_269
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = False
def fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_58f9b655bc45, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = True
    try:
        value_3 = local_t2p_l66_5e235f308e_1
        if value_3:
            value_5 = [_Cell(item) for item in ("createDirectory", "showHiddenFiles", "treatPackageAsDirectory", "showOverwriteConfirmation", "dontAddToRecent",)]
            value_6 = _Vector(value_5, 5)
            local_t2p_l67_c324e1f797_6 = _Cell(value_6)
            value_8 = local_t2p_l67_c324e1f797_6
            value_9 = value_8
            value_4 = value_9
        else:
            value_10 = [_Cell(item) for item in ("openFile", "openDirectory", "multiSelections", "createDirectory", "showHiddenFiles", "promptToCreate", "noResolveAliases", "treatPackageAsDirectory", "dontAddToRecent",)]
            value_11 = _Vector(value_10, 9)
            local_t2p_l68_7c1e8a52bd_11 = _Cell(value_11)
            value_13 = local_t2p_l68_7c1e8a52bd_11
            value_14 = value_13
            value_4 = value_14
        local_t2p_l69_b7c6e616fa_14 = value_4
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l70_df915044d4_16 = value_16
        local_t2p_l71_410ee583b3_17 = 1.0
        local_t2p_l72_8a8b358134_18 = 0.0
        while True:
            value_20 = local_t2p_l72_8a8b358134_18
            value_21 = local_t2p_l69_b7c6e616fa_14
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
                value_28 = local_t2p_l70_df915044d4_16
                value_29 = local_t2p_l69_b7c6e616fa_14
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l72_8a8b358134_18
                value_32 = value_31
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_34 = value_30.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = local_t2p_l71_410ee583b3_17
                value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_35, True)
                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, value_34, value_36, True)
                value_38 = local_t2p_l70_df915044d4_16
                value_39 = local_t2p_l71_410ee583b3_17
                local_t2p_l73_0c46b7f83c_39 = value_39
                value_41 = local_t2p_l73_0c46b7f83c_39
                value_42 = value_41 == 0.0
                if value_42:
                    value_43 = "0"
                else:
                    value_44 = local_t2p_l73_0c46b7f83c_39
                    value_45 = _t2p_float_text(value_44, 64, "Decimal")
                    value_43 = value_45
                value_46 = value_43
                value_47 = "" + value_46
                value_48 = local_t2p_l69_b7c6e616fa_14
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = local_t2p_l72_8a8b358134_18
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_53 = value_49.cells[value_52]
                value_53 = value_53._value if not value_53._state else value_53.get()
                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_53, True)
                value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, value_47, value_54, True)
                value_56 = local_t2p_l71_410ee583b3_17
                value_57 = value_56 * 2.0
                local_t2p_l71_410ee583b3_17 = value_57
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l72_8a8b358134_18
                value_59 = value_58 + 1.0
                local_t2p_l72_8a8b358134_18 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        local_t2p_l74_dfd2936577_60 = _Cell(value_60)
        value_62 = local_t2p_l65_f9c133897b_0
        value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_62, True)
        local_t2p_l75_8904cfc5f1_63 = value_63
        value_65 = None
        try:
            try:
                value_67 = local_t2p_l75_8904cfc5f1_63
                value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_67, 0.0, True)
                local_t2p_l76_7abea40ec6_68 = value_68
                while True:
                    value_70 = local_t2p_l76_7abea40ec6_68
                    value_71 = value_70 >= 0.0
                    value_72 = value_71
                    if not value_72:
                        break
                    try:
                        value_73 = local_t2p_l75_8904cfc5f1_63
                        value_74 = local_t2p_l76_7abea40ec6_68
                        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_73, value_74, True)
                        local_t2p_l77_93acd82ba8_75 = value_75
                        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        def value_78():
                            nonlocal local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l71_410ee583b3_17, local_t2p_l76_7abea40ec6_68
                            value_79 = local_t2p_l70_df915044d4_16
                            value_80 = _Cell(value_79)
                            value_81 = local_t2p_l77_93acd82ba8_75
                            value_82 = _Cell(value_81)
                            value_83 = _Vector([value_80, value_82], 2)
                            local_t2p_l78_74f2c69a00_83 = _Cell(value_83)
                            value_85 = local_t2p_l78_74f2c69a00_83
                            value_86 = value_85
                            return value_86
                        value_87 = value_78()
                        value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_77, "hasOwn", value_87, True)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
                        if value_89:
                            def value_90():
                                nonlocal local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l71_410ee583b3_17, local_t2p_l76_7abea40ec6_68
                                value_91 = local_t2p_l74_dfd2936577_60._value if not local_t2p_l74_dfd2936577_60._state else local_t2p_l74_dfd2936577_60.get()
                                value_92 = local_t2p_l70_df915044d4_16
                                value_93 = local_t2p_l77_93acd82ba8_75
                                value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_92, value_93, True)
                                value_95 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_91, value_94, True)
                                local_t2p_l74_dfd2936577_60._value = value_95
                                local_t2p_l74_dfd2936577_60._state = 0
                            value_90()
                        else:
                            pass
                        value_96 = local_t2p_l75_8904cfc5f1_63
                        value_97 = local_t2p_l76_7abea40ec6_68
                        value_98 = value_97 + 1.0
                        value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_96, value_98, True)
                        local_t2p_l76_7abea40ec6_68 = value_99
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
            except _Thrown as value_66:
                if value_66.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l79_e582939d8a_99 = _Cell(value_66.value)
                    value_101 = local_t2p_l75_8904cfc5f1_63
                    value_102 = local_t2p_l79_e582939d8a_99._value if not local_t2p_l79_e582939d8a_99._state else local_t2p_l79_e582939d8a_99.get()
                    value_103 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_101, value_102, True)
                    raise _Return(value_103)
                else:
                    raise
        except BaseException as value_66:
            value_65 = value_66
        if not isinstance(value_65, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_65):
                    pass
            except BaseException as value_66:
                value_65 = value_66
        if value_65 is not None:
            raise value_65
        value_104 = local_t2p_l74_dfd2936577_60._value if not local_t2p_l74_dfd2936577_60._state else local_t2p_l74_dfd2936577_60.get()
        raise _Return(value_104)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = False
def fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
        local_t2p_l82_620cd159b2_2 = local_t2p_l82_620cd159b2_2._value if not local_t2p_l82_620cd159b2_2._state else local_t2p_l82_620cd159b2_2.get()
        local_t2p_l84_b80febd6a6_4 = local_t2p_l84_b80febd6a6_4._value if not local_t2p_l84_b80febd6a6_4._state else local_t2p_l84_b80febd6a6_4.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = True
    try:
        value_6 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_7 = value_6.tag
        value_8 = value_7 == 0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
            value_11 = value_10.tag
            value_12 = value_11 == 1
            value_9 = value_12
        if value_9:
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l83_8862fa430a_3._value = value_13
            local_t2p_l83_8862fa430a_3._state = 0
            value_14 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
            value_15 = local_t2p_l84_b80febd6a6_4
            if value_15:
                value_16 = "Save"
            else:
                value_16 = "Open"
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_16, True)
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "title", value_17, True)
            value_19 = local_t2p_l84_b80febd6a6_4
            value_20 = not (value_19)
            if value_20:
                value_21 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "openFile", True)
                value_23 = _Cell(value_22)
                value_24 = _Vector([value_23], 1)
                local_t2p_l85_d19e62c43f_24 = _Cell(value_24)
                value_26 = local_t2p_l85_d19e62c43f_24
                value_27 = value_26
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_27, True)
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "properties", value_28, True)
            else:
                pass
        else:
            pass
        value_30 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_32 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_30, "buttonLabel", value_31, True)
        local_t2p_l86_e42fdd540d_32 = value_32
        value_34 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_36 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_34, "defaultPath", value_35, True)
        local_t2p_l87_b8501ed3b0_36 = value_36
        value_38 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_39 = _Vector([], 0)
        local_t2p_l88_53a4f681e3_39 = _Cell(value_39)
        value_41 = local_t2p_l88_53a4f681e3_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_42, True)
        value_44 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_38, "filters", value_43, True)
        local_t2p_l89_8ab40717a2_44 = value_44
        value_46 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_47 = local_t2p_l84_b80febd6a6_4
        if value_47:
            value_49 = _Vector([], 0)
            local_t2p_l90_7eadb0def4_49 = _Cell(value_49)
            value_51 = local_t2p_l90_7eadb0def4_49
            value_52 = value_51
            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_52, True)
            value_48 = value_53
        else:
            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "openFile", True)
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l91_73f9084c56_56 = _Cell(value_56)
            value_58 = local_t2p_l91_73f9084c56_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_59, True)
            value_48 = value_60
        value_61 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_46, "properties", value_48, True)
        local_t2p_l92_887e886a3b_61 = value_61
        value_63 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_65 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_63, "title", value_64, True)
        local_t2p_l93_bae8f70828_65 = value_65
        value_67 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
        value_69 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_67, "message", value_68, True)
        local_t2p_l94_457d2acd90_69 = value_69
        value_71 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
        value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        value_73 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_71, "securityScopedBookmarks", value_72, True)
        local_t2p_l95_83189293b8_73 = value_73
        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l96_15cb31a92e_75 = _Cell(value_75)
        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l97_710aa6b62f_77 = _Cell(value_77)
        value_79 = local_t2p_l84_b80febd6a6_4
        if value_79:
            value_80 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
            value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_82 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_80, "nameFieldLabel", value_81, True)
            local_t2p_l96_15cb31a92e_75._value = value_82
            local_t2p_l96_15cb31a92e_75._state = 0
            value_83 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
            value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            value_85 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_83, "showsTagField", value_84, True)
            local_t2p_l97_710aa6b62f_77._value = value_85
            local_t2p_l97_710aa6b62f_77._state = 0
        else:
            value_86 = local_t2p_l92_887e886a3b_61
            value_87 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_86, True)
            value_88 = not (value_87)
            if value_88:
                value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Properties must be an array", True)
                return value_89
            else:
                pass
        value_90 = local_t2p_l93_bae8f70828_65
        value_91 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_90, "Title must be a string", True)
        value_92 = local_t2p_l86_e42fdd540d_32
        value_93 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_92, "Button label must be a string", True)
        value_94 = local_t2p_l87_b8501ed3b0_36
        value_95 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_94, "Default path must be a string", True)
        value_96 = local_t2p_l94_457d2acd90_69
        value_97 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_96, "Message must be a string", True)
        value_98 = local_t2p_l84_b80febd6a6_4
        if value_98:
            value_99 = local_t2p_l96_15cb31a92e_75._value if not local_t2p_l96_15cb31a92e_75._state else local_t2p_l96_15cb31a92e_75.get()
            value_100 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_99, "Name field label must be a string", True)
        else:
            pass
        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l98_fb80d8a83a_101 = value_101
        value_103 = local_t2p_l84_b80febd6a6_4
        value_104 = not (value_103)
        if value_104:
            value_105 = local_t2p_l98_fb80d8a83a_101
            value_106 = local_t2p_l93_bae8f70828_65
            value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, "title", value_106, True)
        else:
            pass
        value_108 = local_t2p_l98_fb80d8a83a_101
        value_109 = local_t2p_l86_e42fdd540d_32
        value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_108, "buttonLabel", value_109, True)
        value_111 = local_t2p_l98_fb80d8a83a_101
        value_112 = local_t2p_l87_b8501ed3b0_36
        value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_111, "defaultPath", value_112, True)
        value_114 = local_t2p_l98_fb80d8a83a_101
        value_115 = local_t2p_l89_8ab40717a2_44
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_114, "filters", value_115, True)
        value_117 = local_t2p_l84_b80febd6a6_4
        if value_117:
            value_118 = local_t2p_l98_fb80d8a83a_101
            value_119 = local_t2p_l93_bae8f70828_65
            value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, "title", value_119, True)
        else:
            pass
        value_121 = local_t2p_l98_fb80d8a83a_101
        value_122 = local_t2p_l94_457d2acd90_69
        value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "message", value_122, True)
        value_124 = local_t2p_l98_fb80d8a83a_101
        value_125 = local_t2p_l95_83189293b8_73
        value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_124, "securityScopedBookmarks", value_125, True)
        value_127 = local_t2p_l84_b80febd6a6_4
        if value_127:
            value_128 = local_t2p_l98_fb80d8a83a_101
            value_129 = local_t2p_l96_15cb31a92e_75._value if not local_t2p_l96_15cb31a92e_75._state else local_t2p_l96_15cb31a92e_75.get()
            value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "nameFieldLabel", value_129, True)
            value_131 = local_t2p_l98_fb80d8a83a_101
            value_132 = local_t2p_l97_710aa6b62f_77._value if not local_t2p_l97_710aa6b62f_77._state else local_t2p_l97_710aa6b62f_77.get()
            value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "showsTagField", value_132, True)
        else:
            pass
        value_134 = local_t2p_l98_fb80d8a83a_101
        value_135 = local_t2p_l82_620cd159b2_2
        value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "window", value_135, True)
        value_137 = local_t2p_l98_fb80d8a83a_101
        value_138 = local_t2p_l92_887e886a3b_61
        value_139 = local_t2p_l84_b80febd6a6_4
        value_140 = fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, value_138, value_139, True)
        value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_137, "properties", value_140, True)
        value_142 = local_t2p_l80_57d75c6e32_0
        if value_142 is None:
            raise PortableFault(1, None)
        value_143 = value_142._value if not value_142._state else value_142.get()
        value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
        if value_144 is None:
            raise PortableFault(1, None)
        value_145 = value_144._value if not value_144._state else value_144.get()
        value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
        value_147 = local_t2p_l81_ac80d6242e_1
        value_148 = local_t2p_l98_fb80d8a83a_101
        if value_146 is None:
            raise PortableFault(1, None)
        value_149 = value_146.invoke(value_147, value_148)
        return value_149
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = False
def fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = True
    try:
        value_4 = local_t2p_l99_92f082e013_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dialog owner has retired", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l100_b145b592de_1
        value_10 = value_9 == "showErrorBox"
        if value_10:
            value_11 = local_t2p_l99_92f082e013_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
            value_16 = local_t2p_l100_b145b592de_1
            value_17 = local_t2p_l101_11840e347f_2
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_17, True)
            if value_15 is None:
                raise PortableFault(1, None)
            value_19 = value_15.invoke(value_16, value_18)
            return value_19
        else:
            pass
        value_20 = local_t2p_l101_11840e347f_2
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 0.0, True)
        local_t2p_l102_cfdbf1cea5_21 = value_21
        value_23 = local_t2p_l102_cfdbf1cea5_21
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        value_25 = not (value_24)
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l99_92f082e013_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
            value_32 = local_t2p_l102_cfdbf1cea5_21
            if value_31 is None:
                raise PortableFault(1, None)
            value_33 = value_31.invoke(value_32)
            value_26 = value_33
        local_t2p_l103_c6600a5705_33 = value_26
        value_35 = local_t2p_l103_c6600a5705_33
        if value_35:
            value_37 = local_t2p_l102_cfdbf1cea5_21
            value_36 = value_37
        else:
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_36 = value_38
        local_t2p_l104_7e36effbcb_38 = value_36
        value_40 = local_t2p_l103_c6600a5705_33
        if value_40:
            value_42 = local_t2p_l101_11840e347f_2
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_42, 1.0, True)
            value_41 = value_43
        else:
            value_44 = local_t2p_l102_cfdbf1cea5_21
            value_41 = value_44
        local_t2p_l105_94afa48e74_44 = value_41
        value_46 = local_t2p_l100_b145b592de_1
        value_47 = value_46 == "showCertificateTrustDialog"
        if value_47:
            value_48 = local_t2p_l105_94afa48e74_44
            value_49 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_48, "options must be an object", True)
            value_50 = local_t2p_l105_94afa48e74_44
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "certificate", True)
            local_t2p_l106_ce297db04e_51 = value_51
            value_53 = local_t2p_l105_94afa48e74_44
            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_55 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_53, "message", value_54, True)
            local_t2p_l107_4e12ac27c8_55 = value_55
            value_57 = local_t2p_l106_ce297db04e_51
            value_58 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_57, "certificate must be an object", True)
            value_59 = local_t2p_l107_4e12ac27c8_55
            value_60 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_59, "message must be a string", True)
            value_61 = local_t2p_l99_92f082e013_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
            value_66 = local_t2p_l100_b145b592de_1
            value_67 = local_t2p_l104_7e36effbcb_38
            value_68 = _Cell(value_67)
            value_69 = local_t2p_l106_ce297db04e_51
            value_70 = _Cell(value_69)
            value_71 = local_t2p_l107_4e12ac27c8_55
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_68, value_70, value_72], 3)
            local_t2p_l108_d9cd7b3475_73 = _Cell(value_73)
            value_75 = local_t2p_l108_d9cd7b3475_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_76, True)
            if value_65 is None:
                raise PortableFault(1, None)
            value_78 = value_65.invoke(value_66, value_77)
            return value_78
        else:
            pass
        value_79 = local_t2p_l99_92f082e013_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83.invoke()
        value_85 = not (value_84)
        if value_85:
            value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_86, "dialog module can only be used after app is ready", True)
            value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_87, True)
            return value_88
        else:
            pass
        value_89 = local_t2p_l100_b145b592de_1
        value_90 = value_89 == "showMessageBox"
        value_91 = value_90
        if not value_90:
            value_92 = local_t2p_l100_b145b592de_1
            value_93 = value_92 == "showMessageBoxSync"
            value_91 = value_93
        if value_91:
            value_94 = local_t2p_l99_92f082e013_0
            value_95 = local_t2p_l100_b145b592de_1
            value_96 = local_t2p_l104_7e36effbcb_38
            value_97 = local_t2p_l105_94afa48e74_44
            value_98 = _Cell(value_97)
            value_99 = fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, value_94, value_95, value_96, value_98, True)
            return value_99
        else:
            pass
        value_100 = local_t2p_l99_92f082e013_0
        value_101 = local_t2p_l100_b145b592de_1
        value_102 = local_t2p_l104_7e36effbcb_38
        value_103 = local_t2p_l105_94afa48e74_44
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l100_b145b592de_1
        value_106 = value_105 == "showSaveDialog"
        value_107 = value_106
        if not value_106:
            value_108 = local_t2p_l100_b145b592de_1
            value_109 = value_108 == "showSaveDialogSync"
            value_107 = value_109
        value_110 = fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, value_100, value_101, value_102, value_104, value_107, True)
        return value_110
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = False
def fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc"
    global _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c77450a116b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_dialog_metadata_71cb60024d as unit_c77450a116b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = True
    try:
        value_1 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_d9a3fdf536(state)
        local_t2p_l109_9cb708f1bd_1 = value_1
        value_3 = local_t2p_l109_9cb708f1bd_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l109_9cb708f1bd_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = local_t2p_l109_9cb708f1bd_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
        value_12 = local_t2p_l109_9cb708f1bd_1
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc), (state, ))
        value_16 = value_15()
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_8, value_11, value_14, True, value_16, True)
        local_t2p_l110_ea352cdc7a_17 = value_17
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l111_90fcc95819_19 = value_19
        value_21 = local_t2p_l111_90fcc95819_19
        value_22 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
        value_23 = local_t2p_l110_ea352cdc7a_17
        value_24 = Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(value_21, value_22, 0.0, True, value_23)
        local_t2p_l112_d2555c70f0_24 = _Cell(value_24)
        value_26 = local_t2p_l112_d2555c70f0_24
        value_27 = value_26
        local_t2p_l113_2af19f2002_27 = value_27
        value_29 = local_t2p_l111_90fcc95819_19
        value_30 = value_29.tag
        value_31 = value_30 == 7
        if value_31:
            value_32 = local_t2p_l111_90fcc95819_19
            if value_32.tag != 7:
                raise PortableFault(1, None)
            value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
            value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, "__esModule", value_34, False, False, False, True)
        else:
            pass
        value_36 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_f7f1cb0825(state)
        local_t2p_l114_c1b047f1d0_36 = value_36
        local_t2p_l115_7d3eede67d_37 = 0.0
        while True:
            value_39 = local_t2p_l115_7d3eede67d_37
            value_40 = local_t2p_l114_c1b047f1d0_36
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = float(value_43)
            value_45 = value_39 < value_44
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l114_c1b047f1d0_36
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l115_7d3eede67d_37
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                local_t2p_l116_1b5eaeac14_52 = value_52
                value_54 = local_t2p_l111_90fcc95819_19
                value_55 = local_t2p_l116_1b5eaeac14_52
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                value_58 = local_t2p_l116_1b5eaeac14_52
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                value_61 = local_t2p_l116_1b5eaeac14_52
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                value_64 = local_t2p_l116_1b5eaeac14_52
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                value_67 = local_t2p_l116_1b5eaeac14_52
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                value_70 = local_t2p_l113_2af19f2002_27
                value_71 = _Cell(value_70)
                value_72 = local_t2p_l116_1b5eaeac14_52
                value_73 = _Cell(value_72)
                def value_74(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_75 = capture0._value if not capture0._state else capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1._value if not capture1._state else capture1.get()
                        value_78 = _Cell(value_77)
                        return value_74(value_76, value_78)
                    return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9), (state, capture0, capture1,))
                value_79 = value_74(value_71, value_73)
                value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_60, value_63, value_66, value_69, True, value_79, True)
                value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, value_57, value_80, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_82 = local_t2p_l115_7d3eede67d_37
                value_83 = value_82 + 1.0
                local_t2p_l115_7d3eede67d_37 = value_83
            except _Continue:
                continue
            except _Break:
                break
        value_84 = local_t2p_l113_2af19f2002_27
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
    try:
        value_3 = local_t2p_l117_eddef7ff3e_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        value_6 = not (value_5)
        if value_6:
            value_7 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
            return None
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l117_eddef7ff3e_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l118_0f6ac37989_1
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, local_t2p_l119_ee62bc8e3f_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l119_ee62bc8e3f_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(3).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l119_ee62bc8e3f_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_12
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3"
    try:
        value_1 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, local_t2p_l120_83e9545801_0) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949"
    try:
        value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999"
    try:
        value_3 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, local_t2p_l123_b768544202_0) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a"
    try:
        value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = True
    try:
        value_7 = local_t2p_l124_90f030d837_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
        value_12 = local_t2p_l125_dfc203f750_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_13 = value_11.invoke(value_12)
        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = True
    try:
        value_5 = local_t2p_l133_93c8fd8dd5_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, local_t2p_l138_ca7e7b6362_4, local_t2p_l139_5521bc3a57_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
        local_t2p_l139_5521bc3a57_5 = local_t2p_l139_5521bc3a57_5._value if not local_t2p_l139_5521bc3a57_5._state else local_t2p_l139_5521bc3a57_5.get()
    try:
        value_7 = local_t2p_l134_a802cd0be7_0
        value_8 = local_t2p_l135_096085a258_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l139_5521bc3a57_5
        value_12 = fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, value_7, value_10, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value
