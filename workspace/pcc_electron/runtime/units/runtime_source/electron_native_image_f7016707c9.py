# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_native_image_ts_JsNative_947fa7a561(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6e61746976655f696d6167655f7473_s4a734e6174697665496d616765486f73745f383738"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(0)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_native_image_ts_JsNative_4b93d07a6b(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6e61746976655f696d6167655f7473_s4a734e6174697665496d6167654d6574686f645f31303330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_electron_native_image_ts_JsElectr_3932eeb120(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6e61746976655f696d6167655f7473_s4a73456c656374726f6e4e6174697665496d6167655f31303934"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_global_8001c27439(self):
        return self._cell(3)

    @property
    def _slot_methods_3f3867313a(self):
        return self._cell(4)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(7)

_linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529 = False
def fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_missing__062f9d9529"
    global _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron nativeImage requires its native image host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f"
    try:
        def value_1():
            def invoke(argument0, argument1):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1, argument2):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_native_image_ts_JsNative_947fa7a561(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = False
def fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron nativeImage owner has retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    try:
        value_3 = local_t2p_l3_4724bf89c3_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l2_2f5406a576_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
            value_10 = local_t2p_l3_4724bf89c3_1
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

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = True
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_3, True)
        value_5 = local_t2p_l5_b0cb50bf84_1
        value_6 = value_5.tag
        value_7 = value_6 == 7
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l4_683efe3e44_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
            value_12 = local_t2p_l5_b0cb50bf84_1
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if not isinstance(value_11, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
            value_14 = id(value_13) in value_11.entries
            value_8 = value_14
        if value_8:
            value_15 = local_t2p_l4_683efe3e44_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
            value_18 = local_t2p_l5_b0cb50bf84_1
            if value_18.tag != 7:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if not isinstance(value_17, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
            value_21 = value_17.entries.get(id(value_19))
            if value_21 is None:
                value_22 = value_20
            else:
                value_22 = value_21[1]
            value_23 = value_22
            return value_23
        else:
            pass
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type NativeImage", True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = False
def fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = True
    try:
        value_5 = local_t2p_l6_67104717c4_0
        value_6 = local_t2p_l7_cf2c831fd4_1
        value_7 = fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_5, value_6, True)
        local_t2p_l10_bfb1783f2d_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_9 = _Cell(value_9)
        value_11 = local_t2p_l11_3de17e38ad_9
        value_12 = value_11
        local_t2p_l12_ce5cecb714_12 = value_12
        value_14 = local_t2p_l8_73d7c64049_2
        value_15 = value_14 == "setTemplateImage"
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l8_73d7c64049_2
            value_18 = value_17 == "isMacTemplateImage.set"
            value_16 = value_18
        if value_16:
            value_19 = local_t2p_l12_ce5cecb714_12
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = local_t2p_l9_48b1474cb7_3
            value_22 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_21, 0.0, True)
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
            value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_23, True)
            value_25 = value_20.capacity
            try:
                value_20.cells.append(_Cell(value_24))
                value_26 = len(value_20.cells)
                value_20.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                if value_20.capacity != value_25:
                    value_20.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_27 = local_t2p_l8_73d7c64049_2
            value_28 = value_27 == "getSize"
            value_29 = value_28
            if not value_28:
                value_30 = local_t2p_l8_73d7c64049_2
                value_31 = value_30 == "getAspectRatio"
                value_29 = value_31
            if value_29:
                value_32 = local_t2p_l9_48b1474cb7_3
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_36 > 0.0
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l9_48b1474cb7_3
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = 0.0
                    if math.isnan(value_41):
                        value_41 = 0
                    elif math.isinf(value_41):
                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                    else:
                        value_41 = int(value_41)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    if value_42 < 0 or value_42 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_43 = value_40.cells[value_42]
                    value_43 = value_43._value if not value_43._state else value_43.get()
                    value_44 = value_43.tag
                    value_45 = value_44 != 0
                    value_38 = value_45
                if value_38:
                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nativeImage scale selection needs its representation protocol", True)
                    return value_46
                else:
                    pass
            else:
                value_47 = local_t2p_l8_73d7c64049_2
                value_48 = value_47 != "isEmpty"
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l8_73d7c64049_2
                    value_51 = value_50 != "getScaleFactors"
                    value_49 = value_51
                value_52 = value_49
                if value_49:
                    value_53 = local_t2p_l8_73d7c64049_2
                    value_54 = value_53 != "isTemplateImage"
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l8_73d7c64049_2
                    value_57 = value_56 != "isMacTemplateImage.get"
                    value_55 = value_57
                if value_55:
                    value_58 = local_t2p_l8_73d7c64049_2
                    value_59 = "t2p: nativeImage." + value_58
                    value_60 = value_59 + " requires its original native value protocol"
                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_60, True)
                    return value_61
                else:
                    pass
        value_62 = local_t2p_l8_73d7c64049_2
        value_63 = value_62 == "isMacTemplateImage.get"
        if value_63:
            value_64 = "isTemplateImage"
        else:
            value_65 = local_t2p_l8_73d7c64049_2
            value_66 = value_65 == "isMacTemplateImage.set"
            if value_66:
                value_67 = "setTemplateImage"
            else:
                value_68 = local_t2p_l8_73d7c64049_2
                value_67 = value_68
            value_64 = value_67
        local_t2p_l13_7c5e0b83ce_68 = value_64
        value_70 = local_t2p_l6_67104717c4_0
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[6].get() if value_71._addressed & (1 << 6) else value_71._fields[6])
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
        value_75 = local_t2p_l13_7c5e0b83ce_68
        value_76 = local_t2p_l10_bfb1783f2d_7
        value_77 = local_t2p_l12_ce5cecb714_12
        if value_74 is None:
            raise PortableFault(1, None)
        value_78 = value_74.invoke(value_75, value_76, value_77)
        return value_78
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = False
def fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = True
    try:
        value_3 = local_t2p_l15_c11a0aeb31_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
        local_t2p_l16_0ee134e0ea_6 = value_6
        value_8 = local_t2p_l16_0ee134e0ea_6
        value_9 = local_t2p_l14_1e0578a88a_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_8, "NativeImage.instance", value_14, True)
        value_16 = local_t2p_l16_0ee134e0ea_6
        value_17 = value_16.tag
        value_18 = value_17 == 7
        if value_18:
            value_19 = None
            try:
                value_21 = local_t2p_l16_0ee134e0ea_6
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
            if value_19 is not None:
                raise value_19
            value_20._cell(10).value = True
        else:
            pass
        value_25 = local_t2p_l16_0ee134e0ea_6
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
    try:
        value_4 = local_t2p_l17_abcbcd630c_0
        value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4, True)
        value_6 = local_t2p_l17_abcbcd630c_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l18_8601e4b9fd_1
        value_12 = local_t2p_l19_4c1a73dcb3_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_13 = value_10.invoke(value_11, value_12)
        local_t2p_l20_414de710bd_13 = value_13
        value_15 = local_t2p_l17_abcbcd630c_0
        value_16 = local_t2p_l17_abcbcd630c_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
        value_19 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_15, value_18, True)
        local_t2p_l21_5df930dc86_19 = value_19
        value_21 = local_t2p_l21_5df930dc86_19
        value_22 = value_21.tag
        value_23 = value_22 == 7
        if value_23:
            value_24 = local_t2p_l17_abcbcd630c_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
            value_27 = local_t2p_l21_5df930dc86_19
            if value_27.tag != 7:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
            value_29 = local_t2p_l20_414de710bd_13
            if not isinstance(value_26, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_26.check(state._heap, value_28, 1, "t2p: invalid weak-table handle")
            value_26.set_entry(value_28, value_29)
        else:
            pass
        value_30 = local_t2p_l21_5df930dc86_19
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266, unit_4d89f1d7a209, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = True
    try:
        value_3 = local_t2p_l22_ac72df1520_0
        value_4 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_3, True)
        value_5 = local_t2p_l23_70c7383ef8_1
        value_6 = value_5.tag
        value_7 = value_6 == 4
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l23_70c7383ef8_1
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            value_12 = local_t2p_l23_70c7383ef8_1
            value_13 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_12, True, True)
            local_t2p_l24_80c640f929_13 = value_13
            value_15 = local_t2p_l22_ac72df1520_0
            value_16 = local_t2p_l24_80c640f929_13
            value_17 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_15, "createFromPath", value_16, True)
            local_t2p_l25_e68f9c066f_17 = value_17
            value_19 = local_t2p_l22_ac72df1520_0
            value_20 = local_t2p_l25_e68f9c066f_17
            value_21 = _Vector([], 0)
            local_t2p_l26_3953cfda15_21 = _Cell(value_21)
            value_23 = local_t2p_l26_3953cfda15_21
            value_24 = value_23
            value_25 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_19, value_20, "isEmpty", value_24, True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            if value_26:
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                value_28 = local_t2p_l24_80c640f929_13
                value_29 = "Failed to load image from path '" + value_28
                value_30 = value_29 + "'"
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_27, value_30, True)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_31, True)
                return value_32
            else:
                pass
            value_33 = local_t2p_l25_e68f9c066f_17
            return value_33
        else:
            pass
        value_34 = local_t2p_l22_ac72df1520_0
        value_35 = local_t2p_l23_70c7383ef8_1
        value_36 = fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, value_34, value_35, True)
        if value_36:
            value_37 = local_t2p_l23_70c7383ef8_1
            return value_37
        else:
            pass
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_38, "Argument must be a file path or a NativeImage", True)
        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_39, True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4444____3334c9707a(state)
        value_2 = fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_1, True)
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, local_t2p_l27_bbe1d21ecf_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87, unit_232313f05355, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = True
    try:
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l28_fa5f01525c_2 = value_2
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_6 = local_t2p_l28_fa5f01525c_2
        value_7 = local_t2p_l27_bbe1d21ecf_0
        value_8 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_8 = _Cell(value_8)
        value_10 = local_t2p_l29_4c5d1997b2_8
        value_11 = value_10
        value_12 = _WeakMap(state._heap)
        value_13 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
        value_14 = Type_t2p_rt_electron_native_image_ts_JsElectr_3932eeb120(value_4, value_5, value_6, value_7, value_11, value_12, value_13, True)
        local_t2p_l30_f4b3324412_14 = _Cell(value_14)
        value_16 = local_t2p_l30_f4b3324412_14
        value_17 = value_16
        local_t2p_l31_c45a39a612_17 = value_17
        value_19 = None
        try:
            value_21 = local_t2p_l31_c45a39a612_17
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l28_fa5f01525c_2
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l31_c45a39a612_17
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _Cell(value_32)
                return value_28(value_31, value_33)
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3), (state, capture0, capture1,))
        value_34 = value_28(value_25, value_27)
        value_35 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, "NativeImage", value_34, True)
        if value_19 is not None:
            raise value_19
        value_20._cell(1).value = value_35
        value_36 = local_t2p_l31_c45a39a612_17
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
        value_39 = local_t2p_l28_fa5f01525c_2
        value_40 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_38, "prototype", value_39, False, True, False, True)
        value_41 = local_t2p_l28_fa5f01525c_2
        value_42 = local_t2p_l31_c45a39a612_17
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
        value_45 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_41, "constructor", value_44, False, True, True, True)
        value_46 = [_Cell(item) for item in ("toPNG", "toJPEG", "toBitmap", "getBitmap", "getScaleFactors", "getNativeHandle", "toDataURL", "isEmpty", "getSize", "setTemplateImage", "isTemplateImage", "isMacTemplateImage.get", "isMacTemplateImage.set", "resize", "crop", "getAspectRatio", "addRepresentation",)]
        value_47 = _Vector(value_46, 17)
        local_t2p_l32_adacdc6612_47 = _Cell(value_47)
        value_49 = local_t2p_l32_adacdc6612_47
        value_50 = value_49
        local_t2p_l33_2273933e52_50 = value_50
        local_t2p_l34_ff37ecc8ca_51 = 0.0
        while True:
            value_53 = local_t2p_l34_ff37ecc8ca_51
            value_54 = local_t2p_l33_2273933e52_50
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = len(value_55.cells)
            value_57 = int(value_56) & ((1 << 64) - 1)
            value_58 = float(value_57)
            value_59 = value_53 < value_58
            value_60 = value_59
            if not value_60:
                break
            try:
                value_61 = local_t2p_l33_2273933e52_50
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = local_t2p_l34_ff37ecc8ca_51
                value_64 = value_63
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_66 = value_62.cells[value_65]
                value_66 = value_66._value if not value_66._state else value_66.get()
                local_t2p_l35_b2aa569bbd_66 = value_66
                value_68 = local_t2p_l31_c45a39a612_17
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_70 = (value_69._fields[4].get() if value_69._addressed & (1 << 4) else value_69._fields[4])
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = local_t2p_l35_b2aa569bbd_66
                value_73 = local_t2p_l35_b2aa569bbd_66
                value_74 = "NativeImage.instance." + value_73
                value_75 = local_t2p_l31_c45a39a612_17
                value_76 = _Cell(value_75)
                value_77 = local_t2p_l35_b2aa569bbd_66
                value_78 = _Cell(value_77)
                def value_79(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_80 = capture0._value if not capture0._state else capture0.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture1._value if not capture1._state else capture1.get()
                        value_83 = _Cell(value_82)
                        return value_79(value_81, value_83)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2), (state, capture0, capture1,))
                value_84 = value_79(value_76, value_78)
                value_85 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_74, value_84, True)
                value_86 = Type_t2p_rt_electron_native_image_ts_JsNative_4b93d07a6b(value_72, value_85)
                local_t2p_l36_817f2a98e4_86 = _Cell(value_86)
                value_88 = local_t2p_l36_817f2a98e4_86
                value_89 = value_88
                value_90 = value_71.capacity
                try:
                    value_71.cells.append(_Cell(value_89))
                    value_91 = len(value_71.cells)
                    value_71.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                    if value_71.capacity != value_90:
                        value_71.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_92 = local_t2p_l34_ff37ecc8ca_51
                value_93 = value_92 + 1.0
                local_t2p_l34_ff37ecc8ca_51 = value_93
            except _Continue:
                continue
            except _Break:
                break
        value_94 = local_t2p_l31_c45a39a612_17
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94._value if not value_94._state else value_94.get()
        value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
        value_97 = local_t2p_l31_c45a39a612_17
        value_98 = _Cell(value_97)
        def value_99(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb(state, capture0, _Cell(argument1))
            def clone():
                value_100 = capture0._value if not capture0._state else capture0.get()
                value_101 = _Cell(value_100)
                return value_99(value_101)
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb), (state, capture0,))
        value_102 = value_99(value_98)
        value_103 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_96, "nativeImage", value_102, True)
        value_104 = local_t2p_l31_c45a39a612_17
        return value_104
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    try:
        value_3 = local_t2p_l37_91a9f6584d_0
        value_4 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l37_91a9f6584d_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l38_1ba6fabe56_1
        if value_5 is not None:
            raise value_5
        value_6._cell(6).value = value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, local_t2p_l39_f5e4bdac94_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
    try:
        value_2 = local_t2p_l39_f5e4bdac94_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l39_f5e4bdac94_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(7).value = False
        value_13 = None
        try:
            value_15 = local_t2p_l39_f5e4bdac94_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = _WeakMap(state._heap)
        if value_13 is not None:
            raise value_13
        value_14._cell(5).value = value_18
        value_19 = local_t2p_l39_f5e4bdac94_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
        local_t2p_l40_8779ef86a9_21 = value_21
        value_23 = None
        try:
            value_25 = local_t2p_l39_f5e4bdac94_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        value_28 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
        if value_23 is not None:
            raise value_23
        value_24._cell(6).value = value_28
        value_29 = local_t2p_l40_8779ef86a9_21
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke():
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0(state, capture0)
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0), (state, capture0,))
        value_34 = value_31(value_30)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1(state, local_t2p_l41_2e65edf862_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
    try:
        value_2 = local_t2p_l41_2e65edf862_0
        value_3 = fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_2, True)
        local_t2p_l42_cf6373f4d7_3 = value_3
        value_5 = local_t2p_l42_cf6373f4d7_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660"
    try:
        value_3 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63"
    try:
        value_4 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = True
    try:
        local_t2p_l50_a93244f920_2 = 0.0
        while True:
            value_4 = local_t2p_l50_a93244f920_2
            value_5 = local_t2p_l48_6e13c3f6c3_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l48_6e13c3f6c3_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l50_a93244f920_2
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l49_dfa465f779_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l48_6e13c3f6c3_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l50_a93244f920_2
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
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l50_a93244f920_2
                value_37 = value_36 + 1.0
                local_t2p_l50_a93244f920_2 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native image member was not installed", True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4, local_t2p_l56_3eec12e389_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
        local_t2p_l54_0591951947_3 = local_t2p_l54_0591951947_3._value if not local_t2p_l54_0591951947_3._state else local_t2p_l54_0591951947_3.get()
        local_t2p_l55_88de113ff7_4 = local_t2p_l55_88de113ff7_4._value if not local_t2p_l55_88de113ff7_4._state else local_t2p_l55_88de113ff7_4.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, unit_6ec0dbd18efc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = True
    try:
        value_7 = local_t2p_l54_0591951947_3
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_11 = local_t2p_l55_88de113ff7_4
            value_12 = local_t2p_l52_4223434bf1_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_11, value_14, True)
            value_10 = value_15
        else:
            value_16 = local_t2p_l52_4223434bf1_1
            value_17 = local_t2p_l54_0591951947_3
            value_18 = local_t2p_l53_5fc9cb59f5_2
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
            value_20 = not (value_19)
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l55_88de113ff7_4
                value_23 = value_22.tag
                value_24 = value_23 == 7
                value_21 = value_24
            if value_21:
                value_26 = local_t2p_l55_88de113ff7_4
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_25 = value_29
            else:
                value_30 = local_t2p_l51_495981ac44_0
                value_25 = value_30
            value_31 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_16, value_25, True)
            value_10 = value_31
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
        local_t2p_l59_1390630493_2 = local_t2p_l59_1390630493_2._value if not local_t2p_l59_1390630493_2._state else local_t2p_l59_1390630493_2.get()
        local_t2p_l60_9f8a8b22eb_3 = local_t2p_l60_9f8a8b22eb_3._value if not local_t2p_l60_9f8a8b22eb_3._state else local_t2p_l60_9f8a8b22eb_3.get()
    try:
        value_5 = local_t2p_l57_b6d032597d_0
        value_6 = local_t2p_l59_1390630493_2
        value_7 = local_t2p_l58_6c79e4146d_1
        value_8 = local_t2p_l60_9f8a8b22eb_3
        value_9 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l64_adcd6ff785_3 = local_t2p_l64_adcd6ff785_3._value if not local_t2p_l64_adcd6ff785_3._state else local_t2p_l64_adcd6ff785_3.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = True
    try:
        value_5 = local_t2p_l62_b3013a9588_1
        value_6 = value_5 == "createEmpty"
        if value_6:
            value_7 = local_t2p_l61_2f58a2b6a6_0
            value_8 = local_t2p_l62_b3013a9588_1
            value_9 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_7, value_8, "", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l62_b3013a9588_1
        value_11 = value_10 == "createFromPath"
        if value_11:
            value_12 = local_t2p_l61_2f58a2b6a6_0
            value_13 = local_t2p_l62_b3013a9588_1
            value_14 = local_t2p_l64_adcd6ff785_3
            value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_14, 0.0, True)
            value_16 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_15, True, True)
            value_17 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_12, value_13, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l62_b3013a9588_1
        value_19 = "t2p: nativeImage." + value_18
        value_20 = value_19 + " requires its original native value protocol"
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_20, True)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = True
    try:
        value_3 = local_t2p_l66_5e235f308e_1
        value_4 = "nativeImage." + value_3
        value_5 = local_t2p_l65_f9c133897b_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l66_5e235f308e_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_4, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0(state, local_t2p_l67_c324e1f797_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
    try:
        value_2 = local_t2p_l67_c324e1f797_0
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
