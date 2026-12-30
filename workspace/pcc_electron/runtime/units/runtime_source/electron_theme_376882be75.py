# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_theme_ts_JsNativeThemeHo_df2175797f(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7468656d655f7473_s4a734e61746976655468656d65486f73745f353935"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_read_3316348dba(self):
        return self._cell(0)

    @property
    def _slot_write_10fd874b68(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_theme_ts_JsThemeMember_6_3cd084343b(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7468656d655f7473_s4a735468656d654d656d6265725f363937"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_get_2998b3232d(self):
        return self._cell(1)

    @property
    def _slot_set_6ee0eb490f(self):
        return self._cell(2)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(3)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(4)

class Type_t2p_rt_electron_theme_ts_JsElectronTheme_dd14f9e278(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7468656d655f7473_s4a73456c656374726f6e5468656d655f383035"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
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
    def _slot_members_17373ca1c7(self):
        return self._cell(4)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(5)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(6)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(7)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(8)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(9)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(10)

_linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9 = False
def fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state):
    "Generated function: fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9"
    global _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron nativeTheme requires its native appearance host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state):
    "Generated function: fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0"
    try:
        def value_1():
            def invoke(argument0):
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0):
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_theme_ts_JsNativeThemeHo_df2175797f(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = False
def fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron nativeTheme owner has retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = False
def fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = True
    try:
        value_3 = local_t2p_l2_2f5406a576_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l3_4724bf89c3_1
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type NativeTheme", True)
        else:
            pass
        value_10 = local_t2p_l2_2f5406a576_0
        value_11 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = False
def fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, local_t2p_l4_683efe3e44_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = True
    try:
        value_2 = local_t2p_l4_683efe3e44_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l4_683efe3e44_0
            if value_6.tag != 4:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = value_7 == "system"
            value_9 = value_8
            if not value_8:
                value_10 = local_t2p_l4_683efe3e44_0
                if value_10.tag != 4:
                    raise PortableFault(1, None)
                value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
                value_12 = value_11 == "light"
                value_9 = value_12
            value_13 = value_9
            if not value_9:
                value_14 = local_t2p_l4_683efe3e44_0
                if value_14.tag != 4:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                value_16 = value_15 == "dark"
                value_13 = value_16
            value_5 = value_13
        if value_5:
            value_17 = local_t2p_l4_683efe3e44_0
            if value_17.tag != 4:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            return value_18
        else:
            pass
        value_19 = local_t2p_l4_683efe3e44_0
        value_20 = value_19.tag
        value_21 = value_20 == 4
        if value_21:
            value_23 = local_t2p_l4_683efe3e44_0
            if value_23.tag != 4:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_22 = value_24
        else:
            value_25 = local_t2p_l4_683efe3e44_0
            value_26 = value_25.tag
            value_27 = value_26 == 1
            if value_27:
                value_28 = "null"
            else:
                value_29 = local_t2p_l4_683efe3e44_0
                value_30 = value_29.tag
                value_31 = value_30 == 0
                if value_31:
                    value_32 = "undefined"
                else:
                    value_32 = ""
                value_28 = value_32
            value_22 = value_28
        local_t2p_l5_b0cb50bf84_32 = value_22
        value_34 = local_t2p_l5_b0cb50bf84_32
        value_35 = "Error processing argument at index 0, conversion failure from " + value_34
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = False
def fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
    global _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = True
    try:
        value_3 = local_t2p_l6_67104717c4_0
        value_4 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_3, True)
        value_5 = local_t2p_l6_67104717c4_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l7_cf2c831fd4_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        local_t2p_l8_73d7c64049_11 = value_11
        value_13 = local_t2p_l7_cf2c831fd4_1
        value_14 = value_13 == "themeSource"
        if value_14:
            value_15 = local_t2p_l8_73d7c64049_11
            value_16 = value_15.tag
            value_17 = value_16 == 4
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l8_73d7c64049_11
                if value_19.tag != 4:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                value_21 = value_20 == "system"
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l8_73d7c64049_11
                    if value_23.tag != 4:
                        raise PortableFault(1, None)
                    value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
                    value_25 = value_24 == "light"
                    value_22 = value_25
                value_26 = value_22
                if not value_22:
                    value_27 = local_t2p_l8_73d7c64049_11
                    if value_27.tag != 4:
                        raise PortableFault(1, None)
                    value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                    value_29 = value_28 == "dark"
                    value_26 = value_29
                value_18 = value_26
            if value_18:
                value_30 = local_t2p_l8_73d7c64049_11
                return value_30
            else:
                pass
        else:
            value_31 = local_t2p_l8_73d7c64049_11
            value_32 = value_31.tag
            value_33 = value_32 == 2
            if value_33:
                value_34 = local_t2p_l8_73d7c64049_11
                return value_34
            else:
                pass
        value_35 = local_t2p_l7_cf2c831fd4_1
        value_36 = "t2p: native appearance host returned an invalid " + value_35
        value_37 = value_36 + " value"
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_37, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = False
def fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    global _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
        local_t2p_l11_3de17e38ad_6 = value_6
        local_t2p_l12_ce5cecb714_7 = 0.0
        while True:
            value_9 = local_t2p_l12_ce5cecb714_7
            value_10 = local_t2p_l9_48b1474cb7_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l9_48b1474cb7_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l12_ce5cecb714_7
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
                local_t2p_l13_7c5e0b83ce_26 = value_26
                value_28 = local_t2p_l11_3de17e38ad_6
                value_29 = local_t2p_l13_7c5e0b83ce_26
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                value_32 = local_t2p_l13_7c5e0b83ce_26
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                value_35 = local_t2p_l13_7c5e0b83ce_26
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                value_38 = local_t2p_l13_7c5e0b83ce_26
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                value_41 = local_t2p_l13_7c5e0b83ce_26
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
                value_44 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_28, value_31, value_34, value_37, value_40, value_43, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l12_ce5cecb714_7
                value_46 = value_45 + 1.0
                local_t2p_l12_ce5cecb714_7 = value_46
            except _Continue:
                continue
            except _Break:
                break
        value_47 = local_t2p_l11_3de17e38ad_6
        value_48 = value_47.tag
        value_49 = value_48 == 7
        if value_49:
            value_50 = None
            try:
                value_52 = local_t2p_l11_3de17e38ad_6
                if value_52.tag != 7:
                    raise PortableFault(1, None)
                value_53 = (value_52._payload[0] if type(value_52._payload) is tuple else value_52._payload[0].get())
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_51 = value_54
            except PortableFault as value_55:
                value_50 = value_55
                value_51 = None
            if value_50 is not None:
                raise value_50
            value_51._cell(10).value = True
        else:
            pass
        value_56 = local_t2p_l11_3de17e38ad_6
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_8214ab73f18b, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c:
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = True
    try:
        value_5 = local_t2p_l14_1e0578a88a_0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l18_8601e4b9fd_8 = value_8
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_12 = local_t2p_l18_8601e4b9fd_8
        value_13 = local_t2p_l17_abcbcd630c_3
        value_14 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_14 = _Cell(value_14)
        value_16 = local_t2p_l19_4c1a73dcb3_14
        value_17 = value_16
        value_18 = local_t2p_l15_c11a0aeb31_1
        value_19 = local_t2p_l16_0ee134e0ea_2
        value_20 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
        value_21 = Type_t2p_rt_electron_theme_ts_JsElectronTheme_dd14f9e278(value_10, value_11, value_12, value_13, value_17, value_18, value_19, value_20, 0.0, False, True)
        local_t2p_l20_414de710bd_21 = _Cell(value_21)
        value_23 = local_t2p_l20_414de710bd_21
        value_24 = value_23
        local_t2p_l21_5df930dc86_24 = value_24
        value_26 = None
        try:
            value_28 = local_t2p_l21_5df930dc86_24
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_27 = value_29
        except PortableFault as value_30:
            value_26 = value_30
            value_27 = None
        value_31 = local_t2p_l18_8601e4b9fd_8
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l21_5df930dc86_24
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                return value_35(value_38, value_40)
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3), (state, capture0, capture1,))
        value_41 = value_35(value_32, value_34)
        value_42 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, "NativeTheme", value_41, True)
        if value_26 is not None:
            raise value_26
        value_27._cell(1).value = value_42
        value_43 = local_t2p_l21_5df930dc86_24
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
        value_46 = local_t2p_l18_8601e4b9fd_8
        value_47 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_45, "prototype", value_46, False, True, False, True)
        value_48 = local_t2p_l18_8601e4b9fd_8
        value_49 = local_t2p_l21_5df930dc86_24
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
        value_52 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_48, "constructor", value_51, False, True, True, True)
        value_53 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
        local_t2p_l22_ac72df1520_53 = value_53
        local_t2p_l23_70c7383ef8_54 = 0.0
        while True:
            value_56 = local_t2p_l23_70c7383ef8_54
            value_57 = local_t2p_l22_ac72df1520_53
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = len(value_58.cells)
            value_60 = int(value_59) & ((1 << 64) - 1)
            value_61 = float(value_60)
            value_62 = value_56 < value_61
            value_63 = value_62
            if not value_63:
                break
            try:
                value_64 = local_t2p_l22_ac72df1520_53
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = local_t2p_l23_70c7383ef8_54
                value_67 = value_66
                if math.isnan(value_67):
                    value_67 = 0
                elif math.isinf(value_67):
                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                else:
                    value_67 = int(value_67)
                value_68 = int(value_67) & ((1 << 64) - 1)
                if value_68 < 0 or value_68 >= len(value_65.cells):
                    raise PortableFault(1, None)
                value_69 = value_65.cells[value_68]
                value_69 = value_69._value if not value_69._state else value_69.get()
                local_t2p_l24_80c640f929_69 = value_69
                value_71 = local_t2p_l24_80c640f929_69
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                value_74 = value_73 != "NativeTheme.instance"
                if value_74:
                    raise _Continue()
                else:
                    pass
                value_75 = local_t2p_l24_80c640f929_69
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                local_t2p_l25_e68f9c066f_77 = value_77
                value_79 = local_t2p_l25_e68f9c066f_77
                value_80 = "NativeTheme.instance." + value_79
                value_81 = value_80 + ".get"
                value_82 = local_t2p_l21_5df930dc86_24
                value_83 = _Cell(value_82)
                value_84 = local_t2p_l25_e68f9c066f_77
                value_85 = _Cell(value_84)
                def value_86(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_87 = capture0._value if not capture0._state else capture0.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture1._value if not capture1._state else capture1.get()
                        value_90 = _Cell(value_89)
                        return value_86(value_88, value_90)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16), (state, capture0, capture1,))
                value_91 = value_86(value_83, value_85)
                value_92 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_81, value_91, True)
                local_t2p_l26_3953cfda15_92 = value_92
                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                local_t2p_l27_bbe1d21ecf_94 = _Cell(value_94)
                value_96 = local_t2p_l25_e68f9c066f_77
                value_97 = value_96 == "themeSource"
                if value_97:
                    value_98 = local_t2p_l21_5df930dc86_24
                    value_99 = _Cell(value_98)
                    def value_100(capture0):
                        def invoke(argument1, argument2, argument3, argument4):
                            return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_101 = capture0._value if not capture0._state else capture0.get()
                            value_102 = _Cell(value_101)
                            return value_100(value_102)
                        return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5), (state, capture0,))
                    value_103 = value_100(value_99)
                    value_104 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, "NativeTheme.instance.themeSource.set", value_103, True)
                    local_t2p_l27_bbe1d21ecf_94._value = value_104
                    local_t2p_l27_bbe1d21ecf_94._state = 0
                else:
                    pass
                value_105 = local_t2p_l21_5df930dc86_24
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = local_t2p_l25_e68f9c066f_77
                value_110 = local_t2p_l26_3953cfda15_92
                value_111 = local_t2p_l27_bbe1d21ecf_94._value if not local_t2p_l27_bbe1d21ecf_94._state else local_t2p_l27_bbe1d21ecf_94.get()
                value_112 = local_t2p_l24_80c640f929_69
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
                value_115 = local_t2p_l24_80c640f929_69
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115._value if not value_115._state else value_115.get()
                value_117 = (value_116._fields[3].get() if value_116._addressed & (1 << 3) else value_116._fields[3])
                value_118 = Type_t2p_rt_electron_theme_ts_JsThemeMember_6_3cd084343b(value_109, value_110, value_111, value_114, value_117)
                local_t2p_l28_fa5f01525c_118 = _Cell(value_118)
                value_120 = local_t2p_l28_fa5f01525c_118
                value_121 = value_120
                value_122 = value_108.capacity
                try:
                    value_108.cells.append(_Cell(value_121))
                    value_123 = len(value_108.cells)
                    value_108.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                    if value_108.capacity != value_122:
                        value_108.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_124 = local_t2p_l23_70c7383ef8_54
                value_125 = value_124 + 1.0
                local_t2p_l23_70c7383ef8_54 = value_125
            except _Continue:
                continue
            except _Break:
                break
        value_126 = None
        try:
            value_128 = local_t2p_l21_5df930dc86_24
            if value_128 is None:
                raise PortableFault(1, None)
            value_129 = value_128._value if not value_128._state else value_128.get()
            value_127 = value_129
        except PortableFault as value_130:
            value_126 = value_130
            value_127 = None
        value_131 = local_t2p_l21_5df930dc86_24
        value_132 = local_t2p_l18_8601e4b9fd_8
        value_133 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_131, value_132, True)
        if value_126 is not None:
            raise value_126
        value_127._cell(0).value = value_133
        value_134 = local_t2p_l21_5df930dc86_24
        return value_134
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
    try:
        value_3 = local_t2p_l29_4c5d1997b2_0
        value_4 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l29_4c5d1997b2_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l30_f4b3324412_1
        if value_5 is not None:
            raise value_5
        value_6._cell(7).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8(state, local_t2p_l31_c45a39a612_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = True
    try:
        value_2 = local_t2p_l31_c45a39a612_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        if value_4:
            value_5 = local_t2p_l31_c45a39a612_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
            value_8 = value_7 >= 1048576.0
            if value_8:
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native theme notification resource limit", True)
            else:
                pass
            value_10 = None
            try:
                value_12 = local_t2p_l31_c45a39a612_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_11 = value_13
            except PortableFault as value_14:
                value_10 = value_14
                value_11 = None
            value_15 = local_t2p_l31_c45a39a612_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[8].get() if value_16._addressed & (1 << 8) else value_16._fields[8])
            value_18 = value_17 + 1.0
            if value_10 is not None:
                raise value_10
            value_11._cell(8).value = value_18
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2(state, local_t2p_l32_adacdc6612_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2, unit_4d89f1d7a209, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = True
    try:
        value_2 = local_t2p_l32_adacdc6612_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l32_adacdc6612_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
            value_6 = value_9
        value_10 = value_6
        if not value_6:
            value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state)
            value_10 = value_11
        value_12 = value_10
        if not value_10:
            value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739(state)
            value_12 = value_13
        value_14 = value_12
        if not value_12:
            value_15 = local_t2p_l32_adacdc6612_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[8].get() if value_16._addressed & (1 << 8) else value_16._fields[8])
            value_18 = value_17 == 0.0
            value_14 = value_18
        if value_14:
            raise _Return(False)
        else:
            pass
        value_19 = None
        try:
            value_21 = local_t2p_l32_adacdc6612_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l32_adacdc6612_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[8].get() if value_25._addressed & (1 << 8) else value_25._fields[8])
        value_27 = value_26 - 1.0
        if value_19 is not None:
            raise value_19
        value_20._cell(8).value = value_27
        value_28 = None
        try:
            value_30 = local_t2p_l32_adacdc6612_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_29 = value_31
        except PortableFault as value_32:
            value_28 = value_32
            value_29 = None
        if value_28 is not None:
            raise value_28
        value_29._cell(9).value = True
        value_33 = None
        try:
            try:
                value_35 = local_t2p_l32_adacdc6612_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = local_t2p_l32_adacdc6612_0
                value_41 = _Cell(value_40)
                def value_42(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521(state, capture0)
                    def clone():
                        value_43 = capture0._value if not capture0._state else capture0.get()
                        value_44 = _Cell(value_43)
                        return value_42(value_44)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521), (state, capture0,))
                value_45 = value_42(value_41)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_46 = value_39.invoke(value_45)
                raise _Return(True)
            except _Thrown as value_34:
                raise
        except BaseException as value_34:
            value_33 = value_34
        if not isinstance(value_33, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_33):
                    value_47 = None
                    try:
                        value_49 = local_t2p_l32_adacdc6612_0
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_48 = value_50
                    except PortableFault as value_51:
                        value_47 = value_51
                        value_48 = None
                    if value_47 is not None:
                        raise value_47
                    value_48._cell(9).value = False
            except BaseException as value_34:
                value_33 = value_34
        if value_33 is not None:
            raise value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa(state, local_t2p_l33_2273933e52_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
    try:
        value_2 = local_t2p_l33_2273933e52_0
        value_3 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_2, "shouldUseDarkColors", True)
        local_t2p_l34_ff37ecc8ca_3 = value_3
        value_5 = local_t2p_l34_ff37ecc8ca_3
        value_6 = value_5.tag
        value_7 = value_6 == 2
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l34_ff37ecc8ca_3
            if value_9.tag != 2:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_8 = value_10
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, local_t2p_l35_b2aa569bbd_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    try:
        value_2 = local_t2p_l35_b2aa569bbd_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l35_b2aa569bbd_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(10).value = False
        value_13 = None
        try:
            value_15 = local_t2p_l35_b2aa569bbd_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(8).value = 0.0
        value_18 = local_t2p_l35_b2aa569bbd_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
        local_t2p_l36_817f2a98e4_20 = value_20
        value_22 = None
        try:
            value_24 = local_t2p_l35_b2aa569bbd_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_23 = value_25
        except PortableFault as value_26:
            value_22 = value_26
            value_23 = None
        value_27 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
        if value_22 is not None:
            raise value_22
        value_23._cell(7).value = value_27
        value_28 = local_t2p_l36_817f2a98e4_20
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke():
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0(state, capture0)
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0), (state, capture0,))
        value_33 = value_30(value_29)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b(state, local_t2p_l37_91a9f6584d_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b"
    try:
        value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f(state, local_t2p_l38_1ba6fabe56_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f"
    try:
        value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, local_t2p_l44_98e87f3811_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, unit_6ec0dbd18efc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = True
    try:
        value_7 = local_t2p_l42_cf6373f4d7_3
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_11 = local_t2p_l43_afdf41e8b9_4
            value_12 = local_t2p_l40_8779ef86a9_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_11, value_14, True)
            value_10 = value_15
        else:
            value_16 = local_t2p_l40_8779ef86a9_1
            value_17 = local_t2p_l42_cf6373f4d7_3
            value_18 = local_t2p_l41_2e65edf862_2
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
            value_20 = not (value_19)
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l43_afdf41e8b9_4
                value_23 = value_22.tag
                value_24 = value_23 == 7
                value_21 = value_24
            if value_21:
                value_26 = local_t2p_l43_afdf41e8b9_4
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_25 = value_29
            else:
                value_30 = local_t2p_l39_f5e4bdac94_0
                value_25 = value_30
            value_31 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_16, value_25, True)
            value_10 = value_31
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
    try:
        value_7 = local_t2p_l45_43479e4ff3_0
        value_8 = local_t2p_l49_dfa465f779_4
        value_9 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_7, value_8, True)
        value_10 = local_t2p_l45_43479e4ff3_0
        value_11 = local_t2p_l46_1d7e83e9bb_1
        value_12 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_10, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l54_0591951947_3 = local_t2p_l54_0591951947_3._value if not local_t2p_l54_0591951947_3._state else local_t2p_l54_0591951947_3.get()
        local_t2p_l55_88de113ff7_4 = local_t2p_l55_88de113ff7_4._value if not local_t2p_l55_88de113ff7_4._state else local_t2p_l55_88de113ff7_4.get()
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = True
    try:
        value_6 = local_t2p_l51_495981ac44_0
        value_7 = local_t2p_l54_0591951947_3
        value_8 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_6, value_7, True)
        value_9 = local_t2p_l51_495981ac44_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[7].get() if value_10._addressed & (1 << 7) else value_10._fields[7])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = local_t2p_l55_88de113ff7_4
        value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_14, 0.0, True)
        value_16 = fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, value_15, True)
        if value_13 is None:
            raise PortableFault(1, None)
        value_17 = value_13.invoke(value_16)
        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59(state, local_t2p_l56_3eec12e389_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59, unit_8214ab73f18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = True
    try:
        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "updated", True)
        value_3 = _Cell(value_2)
        value_4 = local_t2p_l56_3eec12e389_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        value_7 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_3, value_8], 2)
        local_t2p_l57_b6d032597d_9 = _Cell(value_9)
        value_11 = local_t2p_l57_b6d032597d_9
        value_12 = value_11
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521(state, local_t2p_l58_6c79e4146d_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = True
    try:
        value_2 = local_t2p_l58_6c79e4146d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = local_t2p_l58_6c79e4146d_0
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke():
                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59(state, capture0)
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                return value_7(value_9)
            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59), (state, capture0,))
        value_10 = value_7(value_6)
        value_11 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_4, "emit", value_10, "nativeTheme.emit", True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0(state, local_t2p_l59_1390630493_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
    try:
        value_2 = local_t2p_l59_1390630493_0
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
