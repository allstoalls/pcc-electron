# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_tray_ts_JsTrayHost_1070__813d8d73bf(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a7354726179486f73745f31303730"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(1)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(2)

    @property
    def _slot_destroy_6f61ec5c7a(self):
        return self._cell(3)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(4)

class Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a7354726179536c6f745f31323339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_handle_c2a116aa91(self):
        return self._cell(1)

    @property
    def _slot_destroyed_9cff331d66(self):
        return self._cell(2)

    @property
    def _slot_menu_398991009d(self):
        return self._cell(3)

class Type_t2p_rt_electron_tray_ts_JsElectronTray_1_8f2cac13c2(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a73456c656374726f6e547261795f31333239"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_images_21b2eed1e3(self):
        return self._cell(2)

    @property
    def _slot_menus_9045d6f05c(self):
        return self._cell(3)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(4)

    @property
    def _slot_brands_388c1058bd(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(7)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(8)

_linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7 = False
def fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7"
    global _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Tray requires its native status-item host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56"
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke():
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2(state)
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0, argument1, argument2):
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0):
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91), (state, ))
        value_8 = value_7()
        def value_9():
            def invoke():
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092(state)
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092), (state, ))
        value_10 = value_9()
        value_11 = Type_t2p_rt_electron_tray_ts_JsTrayHost_1070__813d8d73bf(value_2, value_4, value_6, value_8, value_10)
        local_t2p_l0_f2d30b3280_11 = _Cell(value_11)
        value_13 = local_t2p_l0_f2d30b3280_11
        value_14 = value_13
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7 = False
def fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Tray owner has retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = False
def fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = True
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

_linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = False
def fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    global _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = True
    try:
        value_3 = local_t2p_l3_4724bf89c3_0
        value_4 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_3, True)
        value_5 = local_t2p_l4_683efe3e44_1
        value_6 = value_5.tag
        value_7 = value_6 == 7
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l3_4724bf89c3_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
            value_12 = local_t2p_l4_683efe3e44_1
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if not isinstance(value_11, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
            value_14 = id(value_13) in value_11.entries
            value_8 = value_14
        if value_8:
            value_15 = local_t2p_l3_4724bf89c3_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
            value_18 = local_t2p_l4_683efe3e44_1
            if value_18.tag != 7:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_23 = Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_20, value_21, True, value_22)
            local_t2p_l5_b0cb50bf84_23 = _Cell(value_23)
            value_25 = local_t2p_l5_b0cb50bf84_23
            value_26 = value_25
            if not isinstance(value_17, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
            value_27 = value_17.entries.get(id(value_19))
            if value_27 is None:
                value_28 = value_26
            else:
                value_28 = value_27[1]
            value_29 = value_28
            return value_29
        else:
            pass
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation: Function must be called on an object of type Tray", True)
        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_34 = Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_31, value_32, True, value_33)
        local_t2p_l6_67104717c4_34 = _Cell(value_34)
        value_36 = local_t2p_l6_67104717c4_34
        value_37 = value_36
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987 = False
def fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
        local_t2p_l10_bfb1783f2d_3 = local_t2p_l10_bfb1783f2d_3._value if not local_t2p_l10_bfb1783f2d_3._state else local_t2p_l10_bfb1783f2d_3.get()
    global _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_94fcf8ebe408, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987 = True
    try:
        value_5 = local_t2p_l7_cf2c831fd4_0
        value_6 = local_t2p_l8_73d7c64049_1
        value_7 = fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, value_5, value_6, True)
        local_t2p_l11_3de17e38ad_7 = value_7
        value_9 = local_t2p_l9_48b1474cb7_2
        value_10 = value_9 == "isDestroyed"
        if value_10:
            value_11 = local_t2p_l11_3de17e38ad_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
            value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_13, True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l9_48b1474cb7_2
        value_16 = value_15 == "destroy"
        if value_16:
            value_17 = local_t2p_l11_3de17e38ad_7
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
            value_20 = not (value_19)
            if value_20:
                value_21 = None
                try:
                    value_23 = local_t2p_l11_3de17e38ad_7
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23._value if not value_23._state else value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                if value_21 is not None:
                    raise value_21
                value_22._cell(2).value = True
                value_26 = None
                try:
                    value_28 = local_t2p_l11_3de17e38ad_7
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                if value_26 is not None:
                    raise value_26
                value_27._cell(3).value = value_31
                local_t2p_l12_ce5cecb714_31 = 0.0
                while True:
                    value_33 = local_t2p_l12_ce5cecb714_31
                    value_34 = local_t2p_l7_cf2c831fd4_0
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = len(value_37.cells)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    value_40 = float(value_39)
                    value_41 = value_33 < value_40
                    value_42 = value_41
                    if not value_42:
                        break
                    try:
                        value_43 = local_t2p_l7_cf2c831fd4_0
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = local_t2p_l12_ce5cecb714_31
                        value_48 = value_47
                        if math.isnan(value_48):
                            value_48 = 0
                        elif math.isinf(value_48):
                            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                        else:
                            value_48 = int(value_48)
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        if value_49 < 0 or value_49 >= len(value_46.cells):
                            raise PortableFault(1, None)
                        value_50 = value_46.cells[value_49]
                        value_50 = value_50._value if not value_50._state else value_50.get()
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                        value_53 = local_t2p_l8_73d7c64049_1
                        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_52, value_53, True)
                        if value_54:
                            value_55 = local_t2p_l12_ce5cecb714_31
                            local_t2p_l13_7c5e0b83ce_55 = value_55
                            while True:
                                value_57 = local_t2p_l13_7c5e0b83ce_55
                                value_58 = value_57 + 1.0
                                value_59 = local_t2p_l7_cf2c831fd4_0
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59._value if not value_59._state else value_59.get()
                                value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61._value if not value_61._state else value_61.get()
                                value_63 = len(value_62.cells)
                                value_64 = int(value_63) & ((1 << 64) - 1)
                                value_65 = float(value_64)
                                value_66 = value_58 < value_65
                                value_67 = value_66
                                if not value_67:
                                    break
                                try:
                                    def value_68():
                                        nonlocal local_t2p_l10_bfb1783f2d_3, local_t2p_l12_ce5cecb714_31, local_t2p_l13_7c5e0b83ce_55, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2
                                        value_69 = None
                                        try:
                                            value_71 = local_t2p_l7_cf2c831fd4_0
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71._value if not value_71._state else value_71.get()
                                            value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
                                            if value_73 is None:
                                                raise PortableFault(1, None)
                                            value_74 = value_73._value if not value_73._state else value_73.get()
                                            value_70 = value_74
                                        except PortableFault as value_75:
                                            value_69 = value_75
                                            value_70 = None
                                        value_76 = local_t2p_l13_7c5e0b83ce_55
                                        value_77 = value_76
                                        if math.isnan(value_77):
                                            value_77 = 0
                                        elif math.isinf(value_77):
                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                        else:
                                            value_77 = int(value_77)
                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                        value_79 = local_t2p_l7_cf2c831fd4_0
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79._value if not value_79._state else value_79.get()
                                        value_81 = (value_80._fields[4].get() if value_80._addressed & (1 << 4) else value_80._fields[4])
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81._value if not value_81._state else value_81.get()
                                        value_83 = local_t2p_l13_7c5e0b83ce_55
                                        value_84 = value_83 + 1.0
                                        value_85 = value_84
                                        if math.isnan(value_85):
                                            value_85 = 0
                                        elif math.isinf(value_85):
                                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                        else:
                                            value_85 = int(value_85)
                                        value_86 = int(value_85) & ((1 << 64) - 1)
                                        if value_86 < 0 or value_86 >= len(value_82.cells):
                                            raise PortableFault(1, None)
                                        value_87 = value_82.cells[value_86]
                                        value_87 = value_87._value if not value_87._state else value_87.get()
                                        if value_69 is not None:
                                            raise value_69
                                        if value_78 < 0 or value_78 >= len(value_70.cells):
                                            raise PortableFault(1, None)
                                        value_70.cells[value_78].value = value_87
                                    value_68()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    def value_88():
                                        nonlocal local_t2p_l10_bfb1783f2d_3, local_t2p_l12_ce5cecb714_31, local_t2p_l13_7c5e0b83ce_55, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2
                                        value_89 = local_t2p_l13_7c5e0b83ce_55
                                        value_90 = value_89 + 1.0
                                        local_t2p_l13_7c5e0b83ce_55 = value_90
                                    value_88()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                            value_91 = local_t2p_l7_cf2c831fd4_0
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91._value if not value_91._state else value_91.get()
                            value_93 = (value_92._fields[4].get() if value_92._addressed & (1 << 4) else value_92._fields[4])
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93._value if not value_93._state else value_93.get()
                            value_95 = len(value_94.cells)
                            value_96 = int(value_95) & ((1 << 64) - 1)
                            value_97 = value_96 > 0
                            if value_97:
                                value_98 = local_t2p_l7_cf2c831fd4_0
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98._value if not value_98._state else value_98.get()
                                value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
                                value_101 = local_t2p_l7_cf2c831fd4_0
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101._value if not value_101._state else value_101.get()
                                value_103 = (value_102._fields[4].get() if value_102._addressed & (1 << 4) else value_102._fields[4])
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103._value if not value_103._state else value_103.get()
                                value_105 = len(value_104.cells)
                                value_106 = int(value_105) & ((1 << 64) - 1)
                                value_107 = value_106 - 1
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_100._value if not value_100._state else value_100.get()
                                if value_108 < 0 or value_108 > len(value_109.cells):
                                    raise PortableFault(1, None)
                                for value_110 in value_109.cells[value_108:]:
                                    value_110.clear()
                                del value_109.cells[value_108:]
                            else:
                                pass
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_111 = local_t2p_l12_ce5cecb714_31
                        value_112 = value_111 + 1.0
                        local_t2p_l12_ce5cecb714_31 = value_112
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_113 = local_t2p_l7_cf2c831fd4_0
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = (value_114._fields[6].get() if value_114._addressed & (1 << 6) else value_114._fields[6])
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115._value if not value_115._state else value_115.get()
                value_117 = (value_116._fields[3].get() if value_116._addressed & (1 << 3) else value_116._fields[3])
                value_118 = local_t2p_l11_3de17e38ad_7
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                if value_117 is None:
                    raise PortableFault(1, None)
                value_121 = value_117.invoke(value_120)
            else:
                pass
            value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_122
        else:
            pass
        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l14_1e0578a88a_123 = _Cell(value_123)
        value_125 = local_t2p_l9_48b1474cb7_2
        value_126 = value_125 == "setToolTip"
        if value_126:
            value_127 = local_t2p_l10_bfb1783f2d_3
            value_128 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_127, 0.0, True)
            value_129 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_128, False, True)
            value_130 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_129, True)
            local_t2p_l14_1e0578a88a_123._value = value_130
            local_t2p_l14_1e0578a88a_123._state = 0
        else:
            value_131 = local_t2p_l9_48b1474cb7_2
            value_132 = value_131 == "setImage"
            value_133 = value_132
            if not value_132:
                value_134 = local_t2p_l9_48b1474cb7_2
                value_135 = value_134 == "setContextMenu"
                value_133 = value_135
            if value_133:
                value_136 = local_t2p_l10_bfb1783f2d_3
                value_137 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_136, 0.0, True)
                local_t2p_l14_1e0578a88a_123._value = value_137
                local_t2p_l14_1e0578a88a_123._state = 0
            else:
                pass
        value_138 = local_t2p_l11_3de17e38ad_7
        if value_138 is None:
            raise PortableFault(1, None)
        value_139 = value_138._value if not value_138._state else value_138.get()
        value_140 = (value_139._fields[2].get() if value_139._addressed & (1 << 2) else value_139._fields[2])
        if value_140:
            value_141 = fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, "Tray is destroyed", True)
            return value_141
        else:
            pass
        value_142 = local_t2p_l9_48b1474cb7_2
        value_143 = value_142 == "setImage"
        if value_143:
            value_144 = local_t2p_l7_cf2c831fd4_0
            if value_144 is None:
                raise PortableFault(1, None)
            value_145 = value_144._value if not value_144._state else value_144.get()
            value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
            value_147 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
            value_148 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_146, value_147, True)
            local_t2p_l15_c11a0aeb31_148 = value_148
            value_150 = local_t2p_l7_cf2c831fd4_0
            if value_150 is None:
                raise PortableFault(1, None)
            value_151 = value_150._value if not value_150._state else value_150.get()
            value_152 = (value_151._fields[6].get() if value_151._addressed & (1 << 6) else value_151._fields[6])
            if value_152 is None:
                raise PortableFault(1, None)
            value_153 = value_152._value if not value_152._state else value_152.get()
            value_154 = (value_153._fields[2].get() if value_153._addressed & (1 << 2) else value_153._fields[2])
            value_155 = local_t2p_l9_48b1474cb7_2
            value_156 = local_t2p_l11_3de17e38ad_7
            if value_156 is None:
                raise PortableFault(1, None)
            value_157 = value_156._value if not value_156._state else value_156.get()
            value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
            value_159 = local_t2p_l7_cf2c831fd4_0
            if value_159 is None:
                raise PortableFault(1, None)
            value_160 = value_159._value if not value_159._state else value_159.get()
            value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
            value_162 = local_t2p_l15_c11a0aeb31_148
            value_163 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_161, value_162, True)
            value_164 = _Cell(value_163)
            value_165 = _Vector([value_164], 1)
            local_t2p_l16_0ee134e0ea_165 = _Cell(value_165)
            value_167 = local_t2p_l16_0ee134e0ea_165
            value_168 = value_167
            if value_154 is None:
                raise PortableFault(1, None)
            value_169 = value_154.invoke(value_155, value_158, value_168)
            value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_170
        else:
            pass
        value_171 = local_t2p_l9_48b1474cb7_2
        value_172 = value_171 == "setToolTip"
        if value_172:
            value_173 = local_t2p_l7_cf2c831fd4_0
            if value_173 is None:
                raise PortableFault(1, None)
            value_174 = value_173._value if not value_173._state else value_173.get()
            value_175 = (value_174._fields[6].get() if value_174._addressed & (1 << 6) else value_174._fields[6])
            if value_175 is None:
                raise PortableFault(1, None)
            value_176 = value_175._value if not value_175._state else value_175.get()
            value_177 = (value_176._fields[2].get() if value_176._addressed & (1 << 2) else value_176._fields[2])
            value_178 = local_t2p_l9_48b1474cb7_2
            value_179 = local_t2p_l11_3de17e38ad_7
            if value_179 is None:
                raise PortableFault(1, None)
            value_180 = value_179._value if not value_179._state else value_179.get()
            value_181 = (value_180._fields[1].get() if value_180._addressed & (1 << 1) else value_180._fields[1])
            value_182 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
            value_183 = _Cell(value_182)
            value_184 = _Vector([value_183], 1)
            local_t2p_l17_abcbcd630c_184 = _Cell(value_184)
            value_186 = local_t2p_l17_abcbcd630c_184
            value_187 = value_186
            if value_177 is None:
                raise PortableFault(1, None)
            value_188 = value_177.invoke(value_178, value_181, value_187)
            value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_189
        else:
            pass
        value_190 = local_t2p_l9_48b1474cb7_2
        value_191 = value_190 == "setContextMenu"
        if value_191:
            value_192 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
            value_193 = value_192.tag
            value_194 = value_193 != 1
            value_195 = value_194
            if value_194:
                value_196 = local_t2p_l7_cf2c831fd4_0
                if value_196 is None:
                    raise PortableFault(1, None)
                value_197 = value_196._value if not value_196._state else value_196.get()
                value_198 = (value_197._fields[3].get() if value_197._addressed & (1 << 3) else value_197._fields[3])
                value_199 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
                value_200 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, value_198, value_199, True)
                value_201 = not (value_200)
                value_195 = value_201
            if value_195:
                value_202 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Must pass Menu or null", True)
                return value_202
            else:
                pass
            value_203 = local_t2p_l7_cf2c831fd4_0
            if value_203 is None:
                raise PortableFault(1, None)
            value_204 = value_203._value if not value_203._state else value_203.get()
            value_205 = (value_204._fields[6].get() if value_204._addressed & (1 << 6) else value_204._fields[6])
            if value_205 is None:
                raise PortableFault(1, None)
            value_206 = value_205._value if not value_205._state else value_205.get()
            value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
            value_208 = local_t2p_l9_48b1474cb7_2
            value_209 = local_t2p_l11_3de17e38ad_7
            if value_209 is None:
                raise PortableFault(1, None)
            value_210 = value_209._value if not value_209._state else value_209.get()
            value_211 = (value_210._fields[1].get() if value_210._addressed & (1 << 1) else value_210._fields[1])
            value_212 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
            value_213 = _Cell(value_212)
            value_214 = _Vector([value_213], 1)
            local_t2p_l18_8601e4b9fd_214 = _Cell(value_214)
            value_216 = local_t2p_l18_8601e4b9fd_214
            value_217 = value_216
            if value_207 is None:
                raise PortableFault(1, None)
            value_218 = value_207.invoke(value_208, value_211, value_217)
            value_219 = None
            try:
                value_221 = local_t2p_l11_3de17e38ad_7
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221._value if not value_221._state else value_221.get()
                value_220 = value_222
            except PortableFault as value_223:
                value_219 = value_223
                value_220 = None
            value_224 = local_t2p_l14_1e0578a88a_123._value if not local_t2p_l14_1e0578a88a_123._state else local_t2p_l14_1e0578a88a_123.get()
            if value_219 is not None:
                raise value_219
            value_220._cell(3).value = value_224
            value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_225
        else:
            pass
        value_226 = local_t2p_l9_48b1474cb7_2
        value_227 = value_226 == "getBounds"
        if value_227:
            value_228 = local_t2p_l7_cf2c831fd4_0
            if value_228 is None:
                raise PortableFault(1, None)
            value_229 = value_228._value if not value_228._state else value_228.get()
            value_230 = (value_229._fields[6].get() if value_229._addressed & (1 << 6) else value_229._fields[6])
            if value_230 is None:
                raise PortableFault(1, None)
            value_231 = value_230._value if not value_230._state else value_230.get()
            value_232 = (value_231._fields[2].get() if value_231._addressed & (1 << 2) else value_231._fields[2])
            value_233 = local_t2p_l9_48b1474cb7_2
            value_234 = local_t2p_l11_3de17e38ad_7
            if value_234 is None:
                raise PortableFault(1, None)
            value_235 = value_234._value if not value_234._state else value_234.get()
            value_236 = (value_235._fields[1].get() if value_235._addressed & (1 << 1) else value_235._fields[1])
            value_237 = _Vector([], 0)
            local_t2p_l19_4c1a73dcb3_237 = _Cell(value_237)
            value_239 = local_t2p_l19_4c1a73dcb3_237
            value_240 = value_239
            if value_232 is None:
                raise PortableFault(1, None)
            value_241 = value_232.invoke(value_233, value_236, value_240)
            return value_241
        else:
            pass
        value_242 = local_t2p_l9_48b1474cb7_2
        value_243 = value_242 == "getGUID"
        if value_243:
            value_244 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_244
        else:
            pass
        value_245 = local_t2p_l9_48b1474cb7_2
        value_246 = "t2p: Tray." + value_245
        value_247 = value_246 + " requires its original native value protocol"
        value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_247, True)
        return value_248
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c = False
def fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l21_5df930dc86_1 = local_t2p_l21_5df930dc86_1._value if not local_t2p_l21_5df930dc86_1._state else local_t2p_l21_5df930dc86_1.get()
        local_t2p_l22_ac72df1520_2 = local_t2p_l22_ac72df1520_2._value if not local_t2p_l22_ac72df1520_2._state else local_t2p_l22_ac72df1520_2.get()
        local_t2p_l23_70c7383ef8_3 = local_t2p_l23_70c7383ef8_3._value if not local_t2p_l23_70c7383ef8_3._state else local_t2p_l23_70c7383ef8_3.get()
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c = True
    try:
        value_5 = local_t2p_l22_ac72df1520_2
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l24_80c640f929_8 = value_8
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_11 = local_t2p_l24_80c640f929_8
        value_12 = local_t2p_l20_414de710bd_0
        value_13 = local_t2p_l21_5df930dc86_1
        value_14 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_14 = _Cell(value_14)
        value_16 = local_t2p_l25_e68f9c066f_14
        value_17 = value_16
        value_18 = _WeakMap(state._heap)
        value_19 = fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state)
        value_20 = local_t2p_l23_70c7383ef8_3
        value_21 = Type_t2p_rt_electron_tray_ts_JsElectronTray_1_8f2cac13c2(value_10, value_11, value_12, value_13, value_17, value_18, value_19, value_20, True)
        local_t2p_l26_3953cfda15_21 = _Cell(value_21)
        value_23 = local_t2p_l26_3953cfda15_21
        value_24 = value_23
        local_t2p_l27_bbe1d21ecf_24 = value_24
        value_26 = None
        try:
            value_28 = local_t2p_l27_bbe1d21ecf_24
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_27 = value_29
        except PortableFault as value_30:
            value_26 = value_30
            value_27 = None
        value_31 = local_t2p_l20_414de710bd_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l24_80c640f929_8
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l27_bbe1d21ecf_24
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_37(value_39, value_42, value_44)
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03), (state, capture0, capture1, capture2,))
        value_45 = value_37(value_32, value_34, value_36)
        value_46 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, "Tray", value_45, True)
        if value_26 is not None:
            raise value_26
        value_27._cell(0).value = value_46
        value_47 = local_t2p_l27_bbe1d21ecf_24
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
        value_50 = local_t2p_l24_80c640f929_8
        value_51 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_49, "prototype", value_50, False, True, False, True)
        value_52 = local_t2p_l24_80c640f929_8
        value_53 = local_t2p_l27_bbe1d21ecf_24
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, capture0, _Cell(argument1))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                return value_55(value_57)
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144), (state, capture0,))
        value_58 = value_55(value_54)
        value_59 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_52, "Tray.prototype", value_58, True)
        value_60 = local_t2p_l27_bbe1d21ecf_24
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    try:
        value_3 = local_t2p_l28_fa5f01525c_0
        value_4 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_3, True)
        value_5 = None
        try:
            value_7 = local_t2p_l28_fa5f01525c_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l29_4c5d1997b2_1
        if value_5 is not None:
            raise value_5
        value_6._cell(6).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e = False
def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l32_adacdc6612_2 = local_t2p_l32_adacdc6612_2._value if not local_t2p_l32_adacdc6612_2._state else local_t2p_l32_adacdc6612_2.get()
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e = True
    try:
        value_4 = local_t2p_l30_f4b3324412_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_8
        else:
            pass
        local_t2p_l33_2273933e52_8 = 0.0
        while True:
            value_10 = local_t2p_l33_2273933e52_8
            value_11 = local_t2p_l30_f4b3324412_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_10 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l30_f4b3324412_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l33_2273933e52_8
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l34_ff37ecc8ca_27 = value_27
                value_29 = local_t2p_l34_ff37ecc8ca_27
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                value_32 = local_t2p_l31_c45a39a612_1
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_31, value_32, True)
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l34_ff37ecc8ca_27
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                    value_38 = not (value_37)
                    value_34 = value_38
                if value_34:
                    value_39 = local_t2p_l30_f4b3324412_0
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                    value_44 = local_t2p_l32_adacdc6612_2
                    value_45 = _Cell(value_44)
                    value_46 = local_t2p_l34_ff37ecc8ca_27
                    value_47 = _Cell(value_46)
                    def value_48(capture0, capture1):
                        def invoke():
                            return fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, capture0, capture1)
                        def clone():
                            value_49 = capture0._value if not capture0._state else capture0.get()
                            value_50 = _Cell(value_49)
                            value_51 = capture1._value if not capture1._state else capture1.get()
                            value_52 = _Cell(value_51)
                            return value_48(value_50, value_52)
                        return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc), (state, capture0, capture1,))
                    value_53 = value_48(value_45, value_47)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_54 = value_43.invoke(value_53)
                    return value_54
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l33_2273933e52_8
                value_56 = value_55 + 1.0
                local_t2p_l33_2273933e52_8 = value_56
            except _Continue:
                continue
            except _Break:
                break
        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, local_t2p_l35_b2aa569bbd_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    try:
        value_2 = local_t2p_l35_b2aa569bbd_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3), (state, ))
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
        value_9._cell(8).value = False
        value_13 = local_t2p_l35_b2aa569bbd_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
        local_t2p_l36_817f2a98e4_15 = value_15
        value_17 = None
        try:
            value_19 = local_t2p_l35_b2aa569bbd_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state)
        if value_17 is not None:
            raise value_17
        value_18._cell(6).value = value_22
        value_23 = None
        try:
            value_25 = local_t2p_l35_b2aa569bbd_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        value_28 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_28 = _Cell(value_28)
        value_30 = local_t2p_l37_91a9f6584d_28
        value_31 = value_30
        if value_23 is not None:
            raise value_23
        value_24._cell(4).value = value_31
        value_32 = None
        try:
            value_34 = local_t2p_l35_b2aa569bbd_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_33 = value_35
        except PortableFault as value_36:
            value_32 = value_36
            value_33 = None
        value_37 = _WeakMap(state._heap)
        if value_32 is not None:
            raise value_32
        value_33._cell(5).value = value_37
        value_38 = local_t2p_l36_817f2a98e4_15
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke():
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5(state, capture0)
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5), (state, capture0,))
        value_43 = value_40(value_39)
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53(state, local_t2p_l38_1ba6fabe56_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    try:
        value_2 = local_t2p_l38_1ba6fabe56_0
        value_3 = fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_2, True)
        local_t2p_l39_f5e4bdac94_3 = value_3
        value_5 = local_t2p_l39_f5e4bdac94_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d(state) -> bool:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d"
    try:
        value_1 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2"
    try:
        value_1 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb"
    try:
        value_4 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91(state, local_t2p_l43_afdf41e8b9_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91"
    try:
        value_2 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092(state) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03 = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
        local_t2p_l48_6e13c3f6c3_4 = local_t2p_l48_6e13c3f6c3_4._value if not local_t2p_l48_6e13c3f6c3_4._state else local_t2p_l48_6e13c3f6c3_4.get()
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03 = True
    try:
        value_6 = local_t2p_l46_1d7e83e9bb_2
        value_7 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_6, True)
        value_8 = local_t2p_l48_6e13c3f6c3_4
        value_9 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_8, 0.0, True)
        local_t2p_l49_dfa465f779_9 = value_9
        value_11 = local_t2p_l46_1d7e83e9bb_2
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15.invoke()
        value_17 = not (value_16)
        if value_17:
            value_18 = fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, "Cannot create Tray before app is ready", True)
            raise _Return(value_18)
        else:
            pass
        value_19 = local_t2p_l48_6e13c3f6c3_4
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = len(value_20.cells)
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = float(value_22)
        value_24 = value_23 > 1.0
        if value_24:
            value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Tray GUID construction needs its original GUID protocol", True)
            raise _Return(value_25)
        else:
            pass
        value_26 = local_t2p_l46_1d7e83e9bb_2
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30.invoke()
        local_t2p_l50_a93244f920_31 = value_31
        local_t2p_l51_495981ac44_32 = False
        value_34 = None
        try:
            try:
                value_36 = local_t2p_l44_98e87f3811_0
                value_37 = local_t2p_l49_dfa465f779_9
                value_38 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_36, value_37, True)
                local_t2p_l52_4223434bf1_38 = value_38
                value_40 = local_t2p_l46_1d7e83e9bb_2
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                value_45 = local_t2p_l50_a93244f920_31
                value_46 = local_t2p_l44_98e87f3811_0
                value_47 = local_t2p_l52_4223434bf1_38
                value_48 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_46, value_47, True)
                value_49 = _Cell(value_48)
                value_50 = _Vector([value_49], 1)
                local_t2p_l53_5fc9cb59f5_50 = _Cell(value_50)
                value_52 = local_t2p_l53_5fc9cb59f5_50
                value_53 = value_52
                if value_44 is None:
                    raise PortableFault(1, None)
                value_54 = value_44.invoke("setImage", value_45, value_53)
                value_55 = local_t2p_l45_43479e4ff3_1
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_55, value_56, True)
                value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_57, True)
                local_t2p_l54_0591951947_58 = value_58
                value_60 = local_t2p_l54_0591951947_58
                value_61 = value_60.tag
                value_62 = value_61 == 7
                if value_62:
                    value_63 = None
                    try:
                        value_65 = local_t2p_l54_0591951947_58
                        if value_65.tag != 7:
                            raise PortableFault(1, None)
                        value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66._value if not value_66._state else value_66.get()
                        value_64 = value_67
                    except PortableFault as value_68:
                        value_63 = value_68
                        value_64 = None
                    if value_63 is not None:
                        raise value_63
                    value_64._cell(10).value = True
                else:
                    pass
                value_69 = local_t2p_l54_0591951947_58
                value_70 = local_t2p_l50_a93244f920_31
                value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_72 = Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_69, value_70, False, value_71)
                local_t2p_l55_88de113ff7_72 = _Cell(value_72)
                value_74 = local_t2p_l55_88de113ff7_72
                value_75 = value_74
                local_t2p_l56_3eec12e389_75 = value_75
                value_77 = local_t2p_l46_1d7e83e9bb_2
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[4].get() if value_78._addressed & (1 << 4) else value_78._fields[4])
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l56_3eec12e389_75
                value_82 = value_80.capacity
                try:
                    value_80.cells.append(_Cell(value_81))
                    value_83 = len(value_80.cells)
                    value_80.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                    if value_80.capacity != value_82:
                        value_80.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_84 = local_t2p_l54_0591951947_58
                value_85 = value_84.tag
                value_86 = value_85 == 7
                if value_86:
                    value_87 = local_t2p_l46_1d7e83e9bb_2
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                    value_90 = local_t2p_l54_0591951947_58
                    if value_90.tag != 7:
                        raise PortableFault(1, None)
                    value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
                    value_92 = local_t2p_l56_3eec12e389_75
                    if not isinstance(value_89, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_89.check(state._heap, value_91, 1, "t2p: invalid weak-table handle")
                    value_89.set_entry(value_91, value_92)
                else:
                    pass
                local_t2p_l51_495981ac44_32 = True
                value_93 = local_t2p_l54_0591951947_58
                raise _Return(value_93)
            except _Thrown as value_35:
                raise
        except BaseException as value_35:
            value_34 = value_35
        if not isinstance(value_34, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_34):
                    value_94 = local_t2p_l51_495981ac44_32
                    value_95 = not (value_94)
                    if value_95:
                        value_96 = local_t2p_l46_1d7e83e9bb_2
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96._value if not value_96._state else value_96.get()
                        value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98._value if not value_98._state else value_98.get()
                        value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                        value_101 = local_t2p_l50_a93244f920_31
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_102 = value_100.invoke(value_101)
                    else:
                        pass
            except BaseException as value_35:
                value_34 = value_35
        if value_34 is not None:
            raise value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1"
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
        value_9 = fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = True
    try:
        value_3 = local_t2p_l62_b3013a9588_1
        value_4 = value_3 == "constructor"
        if value_4:
            value_6 = local_t2p_l61_2f58a2b6a6_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            value_5 = value_8
        else:
            value_9 = local_t2p_l62_b3013a9588_1
            value_10 = "Tray.prototype." + value_9
            value_11 = local_t2p_l61_2f58a2b6a6_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l62_b3013a9588_1
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1):
                def invoke(argument2, argument3):
                    return fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    return value_15(value_17, value_19)
                return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1), (state, capture0, capture1,))
            value_20 = value_15(value_12, value_14)
            value_21 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_10, value_20, True)
            value_5 = value_21
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, local_t2p_l63_db453540ac_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
    _leaf_result = None
    value_2 = local_t2p_l63_db453540ac_0
    _leaf_result = value_2
    return _leaf_result

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = True
    try:
        value_3 = local_t2p_l65_f9c133897b_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l64_adcd6ff785_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke():
                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, capture0)
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_5, "emit", value_11, "native tray.emit", True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3(state) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5(state, local_t2p_l66_5e235f308e_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
    try:
        value_2 = local_t2p_l66_5e235f308e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4.invoke()
        return None
    except _Return as returned:
        return returned.value
