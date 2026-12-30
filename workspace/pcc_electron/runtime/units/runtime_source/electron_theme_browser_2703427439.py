# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_theme_browser_ts_JsTheme_d638a2d8af(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7468656d655f62726f777365725f7473_s4a735468656d6542726f777365725f333935"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_theme_3cb8201e7f(self):
        return self._cell(0)

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5 = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5, unit_0b3ca18efdac, unit_978244ecfe9e, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5 = True
    try:
        value_5 = local_t2p_l0_f2d30b3280_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: appearance owner has retired", True)
        else:
            pass
        value_10 = local_t2p_l0_f2d30b3280_0
        value_11 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa(state, value_10, True)
        local_t2p_l4_683efe3e44_11 = value_11
        value_13 = local_t2p_l1_135d58562b_1
        value_14 = local_t2p_l2_2f5406a576_2
        value_15 = local_t2p_l4_683efe3e44_11
        value_16 = local_t2p_l3_4724bf89c3_3
        value_17 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_30342e36f3(state, value_13, value_14, value_15, value_16, True)
        local_t2p_l5_b0cb50bf84_17 = value_17
        value_19 = local_t2p_l0_f2d30b3280_0
        value_20 = local_t2p_l5_b0cb50bf84_17
        value_21 = Type_t2p_rt_electron_theme_browser_ts_JsTheme_d638a2d8af(value_19, value_20, True)
        local_t2p_l6_67104717c4_21 = _Cell(value_21)
        value_23 = local_t2p_l6_67104717c4_21
        value_24 = value_23
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f:
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l7_cf2c831fd4_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l7_cf2c831fd4_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            value_15 = local_t2p_l8_73d7c64049_1
            value_16 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d(state, value_14, value_15, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b(state, local_t2p_l9_48b1474cb7_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b:
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = not (value_4)
        if value_5:
            return None
        else:
            pass
        value_6 = None
        try:
            value_8 = local_t2p_l9_48b1474cb7_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(2).value = False
        value_11 = local_t2p_l9_48b1474cb7_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be(state, value_13, True)
        return None
    except _Return as returned:
        return returned.value
