# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_program_ts_ScriptResource_4080780aa6(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s5363726970745265736f757263655f34393035"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_url_28e5ebabd9(self):
        return self._cell(0)

    @property
    def _slot_module_120970d812(self):
        return self._cell(1)

class Type_t2p_rt_browser_program_ts_JsBrowserProgr_d0f13ed9fb(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s4a7342726f7773657250726f6772616d5f37373130"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(1)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(2)

class Type_t2p_rt_browser_program_ts_JsDesktopReply_5006b4c6aa(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s4a734465736b746f705265706c795f3137333037"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

class Type_t2p_rt_browser_program_ts_DocumentTransp_f0e5a8191f(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e745472616e73706f72745f3137333538"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_exchange_ab27b729d9(self):
        return self._cell(0)

class Type_t2p_rt_browser_program_ts_DocumentSocket_4872ba8f11(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e74536f636b65745f3138323130"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_state_4ba69735ca(self):
        return self._cell(1)

    @property
    def _slot_id_a56145270c(self):
        return self._cell(2)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(3)

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(4)

    @property
    def _slot_connected_12a7bd86e0(self):
        return self._cell(5)

class Type_t2p_rt_browser_program_ts_DocumentReques_1eb87b9f78(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726f6772616d5f7473_s446f63756d656e74526571756573745f3234383736"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_result_f6a214f7a5(self):
        return self._cell(0)

    @property
    def _slot_signal_d041924c15(self):
        return self._cell(1)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(2)

    @property
    def _slot_body_230d8358dc(self):
        return self._cell(3)

def fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l2_2f5406a576_3 = _Cell(value_3)
        value_5 = local_t2p_l2_2f5406a576_3
        value_6 = value_5
        local_t2p_l3_4724bf89c3_6 = value_6
        value_8 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l0_f2d30b3280_0
        value_10 = local_t2p_l3_4724bf89c3_6
        if not isinstance(value_8, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
        value_11 = value_8.entries.get(id(value_9))
        if value_11 is None:
            value_12 = value_10
        else:
            value_12 = value_11[1]
        value_13 = value_12
        local_t2p_l4_683efe3e44_13 = value_13
        value_15 = local_t2p_l4_683efe3e44_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = local_t2p_l1_135d58562b_1
        value_18 = value_16.capacity
        try:
            value_16.cells.append(_Cell(value_17))
            value_19 = len(value_16.cells)
            value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
            if value_16.capacity != value_18:
                value_16.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_20 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l0_f2d30b3280_0
        value_22 = local_t2p_l4_683efe3e44_13
        if not isinstance(value_20, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_20.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
        value_20.set_entry(value_21, value_22)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9 = False
def fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9, unit_0e067794d24b, unit_683cb9785c52, unit_79b938eedb28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l8_73d7c64049_4 = _Cell(value_4)
        value_6 = local_t2p_l8_73d7c64049_4
        value_7 = value_6
        local_t2p_l9_48b1474cb7_7 = value_7
        value_9 = state.global_t2p_rt_browser_program_ts_authorSheets_3_d879428121
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l6_67104717c4_1
        value_11 = local_t2p_l9_48b1474cb7_7
        if not isinstance(value_9, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
        value_12 = value_9.entries.get(id(value_10))
        if value_12 is None:
            value_13 = value_11
        else:
            value_13 = value_12[1]
        value_14 = value_13
        local_t2p_l10_bfb1783f2d_14 = value_14
        value_16 = local_t2p_l10_bfb1783f2d_14
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 == 0.0
        if value_21:
            return None
        else:
            pass
        value_22 = local_t2p_l5_b0cb50bf84_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[12].get() if value_23._addressed & (1 << 12) else value_23._fields[12])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_28 != 0.0
        if value_29:
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: mixed linked and bundled CSS needs a single source order", True)
            return None
        else:
            pass
        value_31 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_31 = _Cell(value_31)
        value_33 = local_t2p_l11_3de17e38ad_31
        value_34 = value_33
        local_t2p_l12_ce5cecb714_34 = value_34
        local_t2p_l13_7c5e0b83ce_35 = 0.0
        while True:
            value_37 = local_t2p_l13_7c5e0b83ce_35
            value_38 = local_t2p_l10_bfb1783f2d_14
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = len(value_39.cells)
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = float(value_41)
            value_43 = value_37 < value_42
            value_44 = value_43
            if not value_44:
                break
            try:
                value_45 = local_t2p_l12_ce5cecb714_34
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = local_t2p_l10_bfb1783f2d_14
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l13_7c5e0b83ce_35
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
                value_53 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_52, 0.0, "path", True)
                value_54 = value_46.capacity
                try:
                    value_46.cells.append(_Cell(value_53))
                    value_55 = len(value_46.cells)
                    value_46.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                    if value_46.capacity != value_54:
                        value_46.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l13_7c5e0b83ce_35
                value_57 = value_56 + 1.0
                local_t2p_l13_7c5e0b83ce_35 = value_57
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l10_bfb1783f2d_14
        value_59 = local_t2p_l12_ce5cecb714_34
        value_60 = unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(value_58, value_59)
        local_t2p_l14_1e0578a88a_60 = _Cell(value_60)
        value_62 = local_t2p_l14_1e0578a88a_60
        value_63 = value_62
        local_t2p_l15_c11a0aeb31_63 = value_63
        value_65 = local_t2p_l5_b0cb50bf84_0
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = (value_66._fields[12].get() if value_66._addressed & (1 << 12) else value_66._fields[12])
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = local_t2p_l5_b0cb50bf84_0
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[11].get() if value_70._addressed & (1 << 11) else value_70._fields[11])
        value_72 = local_t2p_l15_c11a0aeb31_63
        value_73 = local_t2p_l7_cf2c831fd4_2
        value_74 = -(1.0)
        value_75 = -(1.0)
        value_76 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_73, False, value_74, value_75)
        local_t2p_l16_0ee134e0ea_76 = _Cell(value_76)
        value_78 = local_t2p_l16_0ee134e0ea_76
        value_79 = value_78
        def value_80():
            def invoke():
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4(state)
            def clone():
                return value_80()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4), (state, ))
        value_81 = value_80()
        value_82 = unit_683cb9785c52.fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, value_71, value_72, value_79, value_81, True)
        value_83 = value_68.capacity
        try:
            value_68.cells.append(_Cell(value_82))
            value_84 = len(value_68.cells)
            value_68.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
            if value_68.capacity != value_83:
                value_68.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_3 = _Cell(value_3)
        value_5 = local_t2p_l19_4c1a73dcb3_3
        value_6 = value_5
        local_t2p_l20_414de710bd_6 = value_6
        value_8 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l17_abcbcd630c_0
        value_10 = local_t2p_l20_414de710bd_6
        if not isinstance(value_8, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
        value_11 = value_8.entries.get(id(value_9))
        if value_11 is None:
            value_12 = value_10
        else:
            value_12 = value_11[1]
        value_13 = value_12
        local_t2p_l21_5df930dc86_13 = value_13
        value_15 = local_t2p_l21_5df930dc86_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = local_t2p_l18_8601e4b9fd_1
        value_18 = value_16.capacity
        try:
            value_16.cells.append(_Cell(value_17))
            value_19 = len(value_16.cells)
            value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
            if value_16.capacity != value_18:
                value_16.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_20 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l17_abcbcd630c_0
        value_22 = local_t2p_l21_5df930dc86_13
        if not isinstance(value_20, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_20.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
        value_20.set_entry(value_21, value_22)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60 = False
def fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60(state, local_t2p_l22_ac72df1520_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60, unit_5f1acd6a945c, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_2 = _Cell(value_2)
        value_4 = local_t2p_l23_70c7383ef8_2
        value_5 = value_4
        local_t2p_l24_80c640f929_5 = value_5
        value_7 = state.global_t2p_rt_browser_program_ts_indexScripts_4_575ec554ae
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l22_ac72df1520_0
        value_9 = local_t2p_l24_80c640f929_5
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
        value_10 = value_7.entries.get(id(value_8))
        if value_10 is None:
            value_11 = value_9
        else:
            value_11 = value_10[1]
        value_12 = value_11
        local_t2p_l25_e68f9c066f_12 = value_12
        local_t2p_l26_3953cfda15_13 = 0.0
        while True:
            value_15 = local_t2p_l26_3953cfda15_13
            value_16 = local_t2p_l25_e68f9c066f_12
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l25_e68f9c066f_12
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l26_3953cfda15_13
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                local_t2p_l27_bbe1d21ecf_28 = value_28
                value_30 = local_t2p_l27_bbe1d21ecf_28
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                if value_32:
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: asynchronous index scripts require a document loading policy", True)
                    return None
                else:
                    pass
                value_34 = local_t2p_l27_bbe1d21ecf_28
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_34, True)
                value_36 = local_t2p_l27_bbe1d21ecf_28
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_36, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_38 = local_t2p_l26_3953cfda15_13
                value_39 = value_38 + 1.0
                local_t2p_l26_3953cfda15_13 = value_39
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l31_c45a39a612_4 = _Cell(value_4)
        value_6 = local_t2p_l31_c45a39a612_4
        value_7 = value_6
        local_t2p_l32_adacdc6612_7 = value_7
        value_9 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l28_fa5f01525c_0
        value_11 = local_t2p_l32_adacdc6612_7
        if not isinstance(value_9, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
        value_12 = value_9.entries.get(id(value_10))
        if value_12 is None:
            value_13 = value_11
        else:
            value_13 = value_12[1]
        value_14 = value_13
        local_t2p_l33_2273933e52_14 = value_14
        local_t2p_l34_ff37ecc8ca_15 = 0.0
        while True:
            value_17 = local_t2p_l34_ff37ecc8ca_15
            value_18 = local_t2p_l33_2273933e52_14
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
                value_25 = local_t2p_l33_2273933e52_14
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l34_ff37ecc8ca_15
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
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = local_t2p_l30_f4b3324412_2
                value_34 = value_32 == value_33
                if value_34:
                    value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: duplicate document script URL", True)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l34_ff37ecc8ca_15
                value_37 = value_36 + 1.0
                local_t2p_l34_ff37ecc8ca_15 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l30_f4b3324412_2
        value_39 = value_38 == ""
        value_40 = value_39
        if not value_39:
            value_41 = local_t2p_l29_4c5d1997b2_1
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
            value_40 = value_43
        if value_40:
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: expected a synchronous linked script resource", True)
            return None
        else:
            pass
        value_45 = local_t2p_l33_2273933e52_14
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = local_t2p_l30_f4b3324412_2
        value_48 = local_t2p_l29_4c5d1997b2_1
        value_49 = Type_t2p_rt_browser_program_ts_ScriptResource_4080780aa6(value_47, value_48)
        local_t2p_l35_b2aa569bbd_49 = _Cell(value_49)
        value_51 = local_t2p_l35_b2aa569bbd_49
        value_52 = value_51
        value_53 = value_46.capacity
        try:
            value_46.cells.append(_Cell(value_52))
            value_54 = len(value_46.cells)
            value_46.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
            if value_46.capacity != value_53:
                value_46.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_55 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = local_t2p_l28_fa5f01525c_0
        value_57 = local_t2p_l33_2273933e52_14
        if not isinstance(value_55, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_55.check(state._heap, value_56, 1, "t2p: invalid weak-table handle")
        value_55.set_entry(value_56, value_57)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41 = False
def fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41, unit_5194114b9483, unit_63336971e538, unit_6ffdcae5cc9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l38_1ba6fabe56_3 = _Cell(value_3)
        value_5 = local_t2p_l38_1ba6fabe56_3
        value_6 = value_5
        local_t2p_l39_f5e4bdac94_6 = value_6
        value_8 = state.global_t2p_rt_browser_program_ts_scriptResource_d3d461a589
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l37_91a9f6584d_1
        value_10 = local_t2p_l39_f5e4bdac94_6
        if not isinstance(value_8, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_8.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
        value_11 = value_8.entries.get(id(value_9))
        if value_11 is None:
            value_12 = value_10
        else:
            value_12 = value_11[1]
        value_13 = value_12
        local_t2p_l40_8779ef86a9_13 = value_13
        value_15 = local_t2p_l40_8779ef86a9_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 > 0.0
        if value_20:
            value_21 = local_t2p_l36_817f2a98e4_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
            value_24 = local_t2p_l36_817f2a98e4_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
            value_27 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd(state, value_23, value_26, "workspace.invalid", True)
            value_28 = local_t2p_l36_817f2a98e4_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
            value_31 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119(state, value_30, True)
            value_32 = local_t2p_l36_817f2a98e4_0
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
            value_35 = local_t2p_l36_817f2a98e4_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
            value_38 = local_t2p_l36_817f2a98e4_0
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
            value_41 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a(state, value_34, value_37, value_40, True)
            value_42 = local_t2p_l36_817f2a98e4_0
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
            value_45 = unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, value_44, True)
            value_46 = local_t2p_l36_817f2a98e4_0
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[10].get() if value_47._addressed & (1 << 10) else value_47._fields[10])
            value_49 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764(state, value_48, True)
            value_50 = local_t2p_l36_817f2a98e4_0
            value_51 = fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310(state, value_50, True)
        else:
            pass
        value_52 = local_t2p_l36_817f2a98e4_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
        local_t2p_l41_2e65edf862_56 = value_56
        value_58 = local_t2p_l41_2e65edf862_56
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = len(value_61.cells)
        value_63 = int(value_62) & ((1 << 64) - 1)
        value_64 = float(value_63)
        local_t2p_l42_cf6373f4d7_64 = value_64
        value_66 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_66 = _Cell(value_66)
        value_68 = local_t2p_l43_afdf41e8b9_66
        value_69 = value_68
        local_t2p_l44_98e87f3811_69 = value_69
        value_71 = _Vector([], 0)
        local_t2p_l45_43479e4ff3_71 = _Cell(value_71)
        value_73 = local_t2p_l45_43479e4ff3_71
        value_74 = value_73
        local_t2p_l46_1d7e83e9bb_74 = value_74
        value_76 = local_t2p_l36_817f2a98e4_0
        value_77 = _Cell(value_76)
        value_78 = local_t2p_l40_8779ef86a9_13
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l41_2e65edf862_56
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l42_cf6373f4d7_64
        value_83 = _Cell(value_82)
        value_84 = local_t2p_l44_98e87f3811_69
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l46_1d7e83e9bb_74
        value_87 = _Cell(value_86)
        def value_88(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke():
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02(state, capture0, capture1, capture2, capture3, capture4, capture5)
            def clone():
                value_89 = capture0._value if not capture0._state else capture0.get()
                value_90 = _Cell(value_89)
                value_91 = capture1._value if not capture1._state else capture1.get()
                value_92 = _Cell(value_91)
                value_93 = capture2._value if not capture2._state else capture2.get()
                value_94 = _Cell(value_93)
                value_95 = capture3._value if not capture3._state else capture3.get()
                value_96 = _Cell(value_95)
                value_97 = capture4._value if not capture4._state else capture4.get()
                value_98 = _Cell(value_97)
                value_99 = capture5._value if not capture5._state else capture5.get()
                value_100 = _Cell(value_99)
                return value_88(value_90, value_92, value_94, value_96, value_98, value_100)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_101 = value_88(value_77, value_79, value_81, value_83, value_85, value_87)
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7 = False
def fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7(state, local_t2p_l47_e24738c294_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7 = True
    try:
        value_2 = local_t2p_l47_e24738c294_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l47_e24738c294_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l47_e24738c294_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
        value_12 = value_11 == 12
        if value_12:
            value_13 = local_t2p_l47_e24738c294_0
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
            local_t2p_l48_6e13c3f6c3_16 = value_16
            local_t2p_l49_dfa465f779_17 = 0.0
            while True:
                value_19 = local_t2p_l49_dfa465f779_17
                value_20 = local_t2p_l48_6e13c3f6c3_16
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_19 < value_24
                value_26 = value_25
                if not value_26:
                    break
                try:
                    value_27 = local_t2p_l48_6e13c3f6c3_16
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l49_dfa465f779_17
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
                    local_t2p_l50_a93244f920_32 = value_32
                    value_34 = local_t2p_l50_a93244f920_32
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                    value_37 = value_36.tag
                    value_38 = value_37 == 4
                    value_39 = value_38
                    if value_38:
                        value_40 = local_t2p_l50_a93244f920_32
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        if value_42.tag != 4:
                            raise PortableFault(1, None)
                        value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
                        value_44 = value_43 == "message"
                        value_39 = value_44
                    value_45 = value_39
                    if value_39:
                        value_46 = local_t2p_l50_a93244f920_32
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                        value_49 = not (value_48)
                        value_45 = value_49
                    value_50 = value_45
                    if value_45:
                        value_51 = local_t2p_l50_a93244f920_32
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                        value_54 = value_53.tag
                        value_55 = value_54 == 4
                        value_50 = value_55
                    if value_50:
                        value_56 = local_t2p_l50_a93244f920_32
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                        if value_58.tag != 4:
                            raise PortableFault(1, None)
                        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                        value_60 = "Error: " + value_59
                        return value_60
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_61 = local_t2p_l49_dfa465f779_17
                    value_62 = value_61 + 1.0
                    local_t2p_l49_dfa465f779_17 = value_62
                except _Continue:
                    continue
                except _Break:
                    break
            return "Error"
        else:
            pass
        return "[object]"
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a = False
def fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a(state):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_2 = _Cell("error")
        value_3 = _Vector([value_2], 1)
        local_t2p_l51_495981ac44_3 = _Cell(value_3)
        value_5 = local_t2p_l51_495981ac44_3
        value_6 = value_5
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_1, "browser console", value_6, False, True)
        local_t2p_l52_4223434bf1_7 = value_7
        value_9 = local_t2p_l52_4223434bf1_7
        def value_10():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_10()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9), (state, ))
        value_11 = value_10()
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "error", 0.0, value_11, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "error", value_12, True)
        value_14 = local_t2p_l52_4223434bf1_7
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f = False
def fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f(state, local_t2p_l53_5fc9cb59f5_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f, unit_7687066f878b, unit_978244ecfe9e, unit_cda52676dcd1
    if not _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f:
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import node_web_crypto_59afb58d5e as unit_cda52676dcd1
        _linked_fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f = True
    try:
        value_2 = local_t2p_l53_5fc9cb59f5_0
        value_3 = value_2 == "console"
        if value_3:
            value_4 = fn_t2p_rt_browser_program_ts_jsBrowserDiagn_deb1d1557a(state)
            return value_4
        else:
            pass
        value_5 = local_t2p_l53_5fc9cb59f5_0
        value_6 = value_5 == "URL"
        if value_6:
            value_7 = fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l53_5fc9cb59f5_0
        value_9 = value_8 == "DataView"
        if value_9:
            value_10 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f(state)
            return value_10
        else:
            pass
        value_11 = local_t2p_l53_5fc9cb59f5_0
        value_12 = value_11 == "Uint8Array"
        if value_12:
            value_13 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeUint8Arr_1a7deb9ec8(state)
            return value_13
        else:
            pass
        value_14 = local_t2p_l53_5fc9cb59f5_0
        value_15 = value_14 == "Int32Array"
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l53_5fc9cb59f5_0
            value_18 = value_17 == "Uint32Array"
            value_16 = value_18
        value_19 = value_16
        if not value_16:
            value_20 = local_t2p_l53_5fc9cb59f5_0
            value_21 = value_20 == "Float64Array"
            value_19 = value_21
        if value_19:
            value_22 = local_t2p_l53_5fc9cb59f5_0
            value_23 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeWideArra_4a9159dd55(state, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l53_5fc9cb59f5_0
        value_25 = value_24 == "ArrayBuffer"
        if value_25:
            value_26 = unit_cda52676dcd1.fn_t2p_rt_node_web_crypto_ts_jsNodeBufferCl_2da0db9a83(state, False, True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l53_5fc9cb59f5_0
        value_28 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_27, True)
        local_t2p_l54_0591951947_28 = value_28
        value_30 = local_t2p_l54_0591951947_28
        value_31 = value_30.tag
        value_32 = value_31 == 0
        if value_32:
            value_34 = local_t2p_l53_5fc9cb59f5_0
            value_35 = "t2p: source browser global needs its original provider: " + value_34
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35, True)
            value_33 = value_36
        else:
            value_37 = local_t2p_l54_0591951947_28
            value_33 = value_37
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_30342e36f3(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_30342e36f3"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
        local_t2p_l56_3eec12e389_1 = local_t2p_l56_3eec12e389_1._value if not local_t2p_l56_3eec12e389_1._state else local_t2p_l56_3eec12e389_1.get()
        local_t2p_l57_b6d032597d_2 = local_t2p_l57_b6d032597d_2._value if not local_t2p_l57_b6d032597d_2._state else local_t2p_l57_b6d032597d_2.get()
        local_t2p_l58_6c79e4146d_3 = local_t2p_l58_6c79e4146d_3._value if not local_t2p_l58_6c79e4146d_3._state else local_t2p_l58_6c79e4146d_3.get()
    try:
        value_5 = local_t2p_l55_88de113ff7_0
        value_6 = local_t2p_l56_3eec12e389_1
        value_7 = local_t2p_l57_b6d032597d_2
        value_8 = local_t2p_l58_6c79e4146d_3
        def value_9():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0), (state, ))
        value_10 = value_9()
        value_11 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2(state, value_5, value_6, value_7, value_8, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_f0faf70be2"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
        local_t2p_l62_b3013a9588_3 = local_t2p_l62_b3013a9588_3._value if not local_t2p_l62_b3013a9588_3._state else local_t2p_l62_b3013a9588_3.get()
        local_t2p_l63_db453540ac_4 = local_t2p_l63_db453540ac_4._value if not local_t2p_l63_db453540ac_4._state else local_t2p_l63_db453540ac_4.get()
    try:
        value_6 = local_t2p_l59_1390630493_0
        value_7 = local_t2p_l60_9f8a8b22eb_1
        value_8 = local_t2p_l61_2f58a2b6a6_2
        value_9 = local_t2p_l62_b3013a9588_3
        value_10 = local_t2p_l63_db453540ac_4
        def value_11():
            def invoke(argument0):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56), (state, ))
        value_12 = value_11()
        value_13 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, value_6, value_7, value_8, value_9, value_10, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3, local_t2p_l68_7c1e8a52bd_4, local_t2p_l69_b7c6e616fa_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
        local_t2p_l66_5e235f308e_2 = local_t2p_l66_5e235f308e_2._value if not local_t2p_l66_5e235f308e_2._state else local_t2p_l66_5e235f308e_2.get()
        local_t2p_l67_c324e1f797_3 = local_t2p_l67_c324e1f797_3._value if not local_t2p_l67_c324e1f797_3._state else local_t2p_l67_c324e1f797_3.get()
        local_t2p_l68_7c1e8a52bd_4 = local_t2p_l68_7c1e8a52bd_4._value if not local_t2p_l68_7c1e8a52bd_4._state else local_t2p_l68_7c1e8a52bd_4.get()
        local_t2p_l69_b7c6e616fa_5 = local_t2p_l69_b7c6e616fa_5._value if not local_t2p_l69_b7c6e616fa_5._state else local_t2p_l69_b7c6e616fa_5.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b, unit_09f79c5009ca, unit_1724ceb56ad6, unit_9cf40e83cb9a, unit_e5b6bd546569
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b = True
    try:
        value_7 = local_t2p_l64_adcd6ff785_0
        value_8 = local_t2p_l67_c324e1f797_3
        def value_9():
            def invoke(argument0):
                return fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_standard_8816__a97b6a700f), (state, ))
        value_10 = value_9()
        value_11 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, value_7, value_8, value_10, True)
        local_t2p_l70_df915044d4_11 = value_11
        value_13 = local_t2p_l70_df915044d4_11
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        local_t2p_l71_410ee583b3_17 = value_17
        value_19 = local_t2p_l70_df915044d4_11
        value_20 = local_t2p_l66_5e235f308e_2
        value_21 = unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83(state, value_19, value_20, True)
        local_t2p_l72_8a8b358134_21 = value_21
        value_23 = None
        try:
            value_25 = local_t2p_l70_df915044d4_11
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_24 = value_28
        except PortableFault as value_29:
            value_23 = value_29
            value_24 = None
        value_30 = local_t2p_l68_7c1e8a52bd_4
        if value_23 is not None:
            raise value_23
        value_24._cell(1).value = value_30
        value_31 = None
        try:
            value_33 = local_t2p_l70_df915044d4_11
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[3].get() if value_34._addressed & (1 << 3) else value_34._fields[3])
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_32 = value_36
        except PortableFault as value_37:
            value_31 = value_37
            value_32 = None
        value_38 = local_t2p_l71_410ee583b3_17
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94(state, capture0, _Cell(argument1))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                return value_40(value_43)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94), (state, capture0,))
        value_44 = value_40(value_39)
        if value_31 is not None:
            raise value_31
        value_32._cell(6).value = value_44
        value_45 = None
        try:
            try:
                value_47 = local_t2p_l69_b7c6e616fa_5
                value_48 = local_t2p_l70_df915044d4_11
                if value_47 is None:
                    raise PortableFault(1, None)
                value_49 = value_47.invoke(value_48)
                value_50 = local_t2p_l70_df915044d4_11
                value_51 = local_t2p_l65_f9c133897b_1
                value_52 = local_t2p_l66_5e235f308e_2
                value_53 = fn_t2p_rt_browser_program_ts_attachSheets_3_490d7eb7d9(state, value_50, value_51, value_52, True)
                value_54 = local_t2p_l70_df915044d4_11
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                value_57 = local_t2p_l70_df915044d4_11
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[11].get() if value_58._addressed & (1 << 11) else value_58._fields[11])
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.invoke()
                value_63 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_56, value_62, True)
                value_64 = local_t2p_l71_410ee583b3_17
                value_65 = local_t2p_l65_f9c133897b_1
                value_66 = _Cell(value_65)
                def value_67(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb(state, capture0)
                    def clone():
                        value_68 = capture0._value if not capture0._state else capture0.get()
                        value_69 = _Cell(value_68)
                        return value_67(value_69)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb), (state, capture0,))
                value_70 = value_67(value_66)
                value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_bf518388ca(state, value_64, value_70, True)
                local_t2p_l73_0c46b7f83c_71 = value_71
                value_73 = local_t2p_l70_df915044d4_11
                value_74 = local_t2p_l72_8a8b358134_21
                value_75 = local_t2p_l73_0c46b7f83c_71
                value_76 = Type_t2p_rt_browser_program_ts_JsBrowserProgr_d0f13ed9fb(value_73, value_74, value_75)
                local_t2p_l74_dfd2936577_76 = _Cell(value_76)
                value_78 = local_t2p_l74_dfd2936577_76
                value_79 = value_78
                raise _Return(value_79)
            except _Thrown as value_46:
                if value_46.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l75_8904cfc5f1_79 = _Cell(value_46.value)
                    value_81 = local_t2p_l70_df915044d4_11
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81._value if not value_81._state else value_81.get()
                    value_83 = (value_82._fields[16].get() if value_82._addressed & (1 << 16) else value_82._fields[16])
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83.invoke()
                    value_85 = local_t2p_l75_8904cfc5f1_79._value if not local_t2p_l75_8904cfc5f1_79._state else local_t2p_l75_8904cfc5f1_79.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_85, True)
                else:
                    raise
        except BaseException as value_46:
            value_45 = value_46
        if not isinstance(value_45, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_45):
                    pass
            except BaseException as value_46:
                value_45 = value_46
        if value_45 is not None:
            raise value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_a774da3b03(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_a774da3b03"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
        local_t2p_l78_74f2c69a00_2 = local_t2p_l78_74f2c69a00_2._value if not local_t2p_l78_74f2c69a00_2._state else local_t2p_l78_74f2c69a00_2.get()
    try:
        value_4 = local_t2p_l76_7abea40ec6_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = local_t2p_l76_7abea40ec6_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l77_93acd82ba8_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l78_74f2c69a00_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932(state, capture0, capture1, capture2)
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_17(value_19, value_21, value_23)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932), (state, capture0, capture1, capture2,))
        value_24 = value_17(value_12, value_14, value_16)
        if value_10 is None:
            raise PortableFault(1, None)
        value_25 = value_10.invoke(value_24)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d, unit_4e0e3de72375
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_e1836ab28d = True
    try:
        local_t2p_l81_ac80d6242e_2 = 0.0
        while True:
            value_4 = local_t2p_l81_ac80d6242e_2
            value_5 = local_t2p_l79_e582939d8a_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_4 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l79_e582939d8a_0
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = (value_21._fields[12].get() if value_21._addressed & (1 << 12) else value_21._fields[12])
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l81_ac80d6242e_2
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
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_17 = value_30
                except PortableFault as value_31:
                    value_16 = value_31
                    value_17 = None
                value_32 = local_t2p_l80_57d75c6e32_1
                if value_16 is not None:
                    raise value_16
                value_17._cell(0).value = value_32
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_33 = local_t2p_l81_ac80d6242e_2
                value_34 = value_33 + 1.0
                local_t2p_l81_ac80d6242e_2 = value_34
            except _Continue:
                continue
            except _Break:
                break
        value_35 = local_t2p_l79_e582939d8a_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
        value_38 = local_t2p_l80_57d75c6e32_1
        value_39 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, value_37, value_38, True)
        value_40 = local_t2p_l79_e582939d8a_0
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
        value_43 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0(state, local_t2p_l82_620cd159b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d4c15a97a0 = True
    try:
        value_2 = local_t2p_l82_620cd159b2_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_6, "Event", "pagehide", False, False, False, False, True)
        local_t2p_l83_8862fa430a_7 = value_7
        value_9 = local_t2p_l82_620cd159b2_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
        value_16 = local_t2p_l82_620cd159b2_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l83_8862fa430a_7
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d(state, capture0, capture1)
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                return value_20(value_22, value_24)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d), (state, capture0, capture1,))
        value_25 = value_20(value_17, value_19)
        if value_15 is None:
            raise PortableFault(1, None)
        value_26 = value_15.invoke(value_25)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be(state, local_t2p_l84_b80febd6a6_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
    try:
        value_2 = local_t2p_l84_b80febd6a6_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[16].get() if value_5._addressed & (1 << 16) else value_5._fields[16])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6.invoke()
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, local_t2p_l85_d19e62c43f_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b, unit_e90ebee151f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b:
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b = True
    try:
        value_2 = local_t2p_l85_d19e62c43f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        value_7 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f(state, value_6, True)
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l85_d19e62c43f_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
            value_12 = fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8(state, value_11, True)
            value_8 = value_12
        value_13 = value_8
        if not value_8:
            value_14 = local_t2p_l85_d19e62c43f_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_17 = fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7(state, value_16, True)
            value_13 = value_17
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, local_t2p_l86_e42fdd540d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316, unit_58fc1b143dd3
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316:
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316 = True
    try:
        value_2 = local_t2p_l86_e42fdd540d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
        value_7 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab = False
def fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l88_53a4f681e3_1 = local_t2p_l88_53a4f681e3_1._value if not local_t2p_l88_53a4f681e3_1._state else local_t2p_l88_53a4f681e3_1.get()
        local_t2p_l89_8ab40717a2_2 = local_t2p_l89_8ab40717a2_2._value if not local_t2p_l89_8ab40717a2_2._state else local_t2p_l89_8ab40717a2_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab, unit_244ecdbd82c0, unit_7449eb4eecac, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_node_runtime.runtime.units.runtime_source import node_file_location_ca40e09c15 as unit_7449eb4eecac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab = True
    try:
        value_4 = local_t2p_l88_53a4f681e3_1
        value_5 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_4, True, True)
        local_t2p_l90_7eadb0def4_5 = value_5
        value_7 = local_t2p_l89_8ab40717a2_2
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l90_7eadb0def4_5
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            value_12 = value_11 == ""
            value_8 = value_12
        if value_8:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'URL': Invalid base URL", True)
        else:
            pass
        value_14 = local_t2p_l87_b8501ed3b0_0
        value_15 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_14, True, True)
        local_t2p_l91_73f9084c56_15 = value_15
        value_17 = local_t2p_l91_73f9084c56_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l89_8ab40717a2_2
            value_22 = not (value_21)
            value_20 = value_22
        if value_20:
            value_23 = local_t2p_l91_73f9084c56_15
            return value_23
        else:
            pass
        value_24 = local_t2p_l90_7eadb0def4_5
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
        value_27 = value_26 != ""
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l90_7eadb0def4_5
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[7].get() if value_30._addressed & (1 << 7) else value_30._fields[7])
            value_32 = value_31 != ""
            value_28 = value_32
        if value_28:
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: credential-bearing browser base is not selected", True)
        else:
            pass
        value_34 = local_t2p_l87_b8501ed3b0_0
        value_35 = unit_7449eb4eecac.fn_t2p_rt_node_file_location_ts_urlInputUni_a4d770f6da(state, value_34, True)
        local_t2p_l92_887e886a3b_35 = value_35
        value_37 = local_t2p_l92_887e886a3b_35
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
        value_41 = local_t2p_l92_887e886a3b_35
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
        local_t2p_l93_bae8f70828_52 = value_52
        value_54 = local_t2p_l92_887e886a3b_35
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = len(value_55.cells)
        value_57 = int(value_56) & ((1 << 64) - 1)
        value_58 = float(value_57)
        value_59 = value_58 == 0.0
        if value_59:
            value_61 = -(1.0)
            value_60 = value_61
        else:
            value_62 = local_t2p_l92_887e886a3b_35
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = 0.0
            if math.isnan(value_64):
                value_64 = 0
            elif math.isinf(value_64):
                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
            else:
                value_64 = int(value_64)
            value_65 = int(value_64) & ((1 << 64) - 1)
            if value_65 < 0 or value_65 >= len(value_63.cells):
                raise PortableFault(1, None)
            value_66 = value_63.cells[value_65]
            value_66 = value_66._value if not value_66._state else value_66.get()
            value_60 = value_66
        local_t2p_l94_457d2acd90_66 = value_60
        value_68 = local_t2p_l94_457d2acd90_66
        value_69 = value_68 == 47.0
        value_70 = value_69
        if not value_69:
            value_71 = local_t2p_l94_457d2acd90_66
            value_72 = value_71 == 92.0
            value_70 = value_72
        if value_70:
            value_73 = local_t2p_l92_887e886a3b_35
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = len(value_74.cells)
            value_76 = int(value_75) & ((1 << 64) - 1)
            value_77 = float(value_76)
            value_78 = value_77 > 1.0
            value_79 = value_78
            if value_78:
                value_80 = local_t2p_l92_887e886a3b_35
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = 1.0
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_84 = value_81.cells[value_83]
                value_84 = value_84._value if not value_84._state else value_84.get()
                value_85 = value_84 == 47.0
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l92_887e886a3b_35
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = 1.0
                    if math.isnan(value_89):
                        value_89 = 0
                    elif math.isinf(value_89):
                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                    else:
                        value_89 = int(value_89)
                    value_90 = int(value_89) & ((1 << 64) - 1)
                    if value_90 < 0 or value_90 >= len(value_88.cells):
                        raise PortableFault(1, None)
                    value_91 = value_88.cells[value_90]
                    value_91 = value_91._value if not value_91._state else value_91.get()
                    value_92 = value_91 == 92.0
                    value_86 = value_92
                value_79 = value_86
            if value_79:
                value_93 = local_t2p_l90_7eadb0def4_5
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                value_96 = local_t2p_l93_bae8f70828_52
                value_97 = value_95 + value_96
                value_98 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_97, True, True)
                return value_98
            else:
                pass
            value_99 = local_t2p_l90_7eadb0def4_5
            if value_99 is None:
                raise PortableFault(1, None)
            value_100 = value_99._value if not value_99._state else value_99.get()
            value_101 = (value_100._fields[11].get() if value_100._addressed & (1 << 11) else value_100._fields[11])
            value_102 = local_t2p_l93_bae8f70828_52
            value_103 = value_101 + value_102
            value_104 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_103, True, True)
            return value_104
        else:
            pass
        value_105 = local_t2p_l92_887e886a3b_35
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = len(value_106.cells)
        value_108 = int(value_107) & ((1 << 64) - 1)
        value_109 = float(value_108)
        value_110 = value_109 == 0.0
        value_111 = value_110
        if not value_110:
            value_112 = local_t2p_l94_457d2acd90_66
            value_113 = value_112 == 35.0
            value_111 = value_113
        if value_111:
            value_114 = local_t2p_l90_7eadb0def4_5
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = (value_115._fields[11].get() if value_115._addressed & (1 << 11) else value_115._fields[11])
            value_117 = local_t2p_l90_7eadb0def4_5
            if value_117 is None:
                raise PortableFault(1, None)
            value_118 = value_117._value if not value_117._state else value_117.get()
            value_119 = (value_118._fields[8].get() if value_118._addressed & (1 << 8) else value_118._fields[8])
            value_120 = value_116 + value_119
            value_121 = local_t2p_l90_7eadb0def4_5
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = (value_122._fields[9].get() if value_122._addressed & (1 << 9) else value_122._fields[9])
            value_124 = value_120 + value_123
            value_125 = local_t2p_l93_bae8f70828_52
            value_126 = value_124 + value_125
            value_127 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_126, True, True)
            return value_127
        else:
            pass
        value_128 = local_t2p_l94_457d2acd90_66
        value_129 = value_128 == 63.0
        if value_129:
            value_130 = local_t2p_l90_7eadb0def4_5
            if value_130 is None:
                raise PortableFault(1, None)
            value_131 = value_130._value if not value_130._state else value_130.get()
            value_132 = (value_131._fields[11].get() if value_131._addressed & (1 << 11) else value_131._fields[11])
            value_133 = local_t2p_l90_7eadb0def4_5
            if value_133 is None:
                raise PortableFault(1, None)
            value_134 = value_133._value if not value_133._state else value_133.get()
            value_135 = (value_134._fields[8].get() if value_134._addressed & (1 << 8) else value_134._fields[8])
            value_136 = value_132 + value_135
            value_137 = local_t2p_l93_bae8f70828_52
            value_138 = value_136 + value_137
            value_139 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_138, True, True)
            return value_139
        else:
            pass
        local_t2p_l95_83189293b8_139 = 0.0
        while True:
            value_141 = local_t2p_l95_83189293b8_139
            value_142 = local_t2p_l92_887e886a3b_35
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_144 = len(value_143.cells)
            value_145 = int(value_144) & ((1 << 64) - 1)
            value_146 = float(value_145)
            value_147 = value_141 < value_146
            value_148 = value_147
            if not value_148:
                break
            try:
                value_149 = local_t2p_l92_887e886a3b_35
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = local_t2p_l95_83189293b8_139
                value_152 = value_151
                if math.isnan(value_152):
                    value_152 = 0
                elif math.isinf(value_152):
                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                else:
                    value_152 = int(value_152)
                value_153 = int(value_152) & ((1 << 64) - 1)
                if value_153 < 0 or value_153 >= len(value_150.cells):
                    raise PortableFault(1, None)
                value_154 = value_150.cells[value_153]
                value_154 = value_154._value if not value_154._state else value_154.get()
                value_155 = value_154 == 47.0
                value_156 = value_155
                if not value_155:
                    value_157 = local_t2p_l92_887e886a3b_35
                    if value_157 is None:
                        raise PortableFault(1, None)
                    value_158 = value_157._value if not value_157._state else value_157.get()
                    value_159 = local_t2p_l95_83189293b8_139
                    value_160 = value_159
                    if math.isnan(value_160):
                        value_160 = 0
                    elif math.isinf(value_160):
                        value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                    else:
                        value_160 = int(value_160)
                    value_161 = int(value_160) & ((1 << 64) - 1)
                    if value_161 < 0 or value_161 >= len(value_158.cells):
                        raise PortableFault(1, None)
                    value_162 = value_158.cells[value_161]
                    value_162 = value_162._value if not value_162._state else value_162.get()
                    value_163 = value_162 == 92.0
                    value_156 = value_163
                value_164 = value_156
                if not value_156:
                    value_165 = local_t2p_l92_887e886a3b_35
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165._value if not value_165._state else value_165.get()
                    value_167 = local_t2p_l95_83189293b8_139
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
                    value_171 = value_170 == 35.0
                    value_164 = value_171
                value_172 = value_164
                if not value_164:
                    value_173 = local_t2p_l92_887e886a3b_35
                    if value_173 is None:
                        raise PortableFault(1, None)
                    value_174 = value_173._value if not value_173._state else value_173.get()
                    value_175 = local_t2p_l95_83189293b8_139
                    value_176 = value_175
                    if math.isnan(value_176):
                        value_176 = 0
                    elif math.isinf(value_176):
                        value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                    else:
                        value_176 = int(value_176)
                    value_177 = int(value_176) & ((1 << 64) - 1)
                    if value_177 < 0 or value_177 >= len(value_174.cells):
                        raise PortableFault(1, None)
                    value_178 = value_174.cells[value_177]
                    value_178 = value_178._value if not value_178._state else value_178.get()
                    value_179 = value_178 == 63.0
                    value_172 = value_179
                if value_172:
                    raise _Break()
                else:
                    pass
                value_180 = local_t2p_l92_887e886a3b_35
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180._value if not value_180._state else value_180.get()
                value_182 = local_t2p_l95_83189293b8_139
                value_183 = value_182
                if math.isnan(value_183):
                    value_183 = 0
                elif math.isinf(value_183):
                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                else:
                    value_183 = int(value_183)
                value_184 = int(value_183) & ((1 << 64) - 1)
                if value_184 < 0 or value_184 >= len(value_181.cells):
                    raise PortableFault(1, None)
                value_185 = value_181.cells[value_184]
                value_185 = value_185._value if not value_185._state else value_185.get()
                value_186 = value_185 == 58.0
                if value_186:
                    value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-network URL scheme needs its own parser", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_188 = local_t2p_l95_83189293b8_139
                value_189 = value_188 + 1.0
                local_t2p_l95_83189293b8_139 = value_189
            except _Continue:
                continue
            except _Break:
                break
        value_190 = local_t2p_l90_7eadb0def4_5
        if value_190 is None:
            raise PortableFault(1, None)
        value_191 = value_190._value if not value_190._state else value_190.get()
        value_192 = (value_191._fields[8].get() if value_191._addressed & (1 << 8) else value_191._fields[8])
        value_193 = value_192.encode('utf-16-le')
        def value_194(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_195 = value_194(value_193)
        local_t2p_l96_15cb31a92e_195 = _Cell(value_195)
        value_197 = local_t2p_l96_15cb31a92e_195
        value_198 = value_197
        local_t2p_l97_710aa6b62f_198 = value_198
        value_200 = local_t2p_l97_710aa6b62f_198
        if value_200 is None:
            raise PortableFault(1, None)
        value_201 = value_200._value if not value_200._state else value_200.get()
        value_202 = len(value_201.cells)
        value_203 = int(value_202) & ((1 << 64) - 1)
        value_204 = float(value_203)
        local_t2p_l98_fb80d8a83a_204 = value_204
        while True:
            value_206 = local_t2p_l98_fb80d8a83a_204
            value_207 = value_206 > 0.0
            value_208 = value_207
            if value_207:
                value_209 = local_t2p_l97_710aa6b62f_198
                if value_209 is None:
                    raise PortableFault(1, None)
                value_210 = value_209._value if not value_209._state else value_209.get()
                value_211 = local_t2p_l98_fb80d8a83a_204
                value_212 = value_211 - 1.0
                value_213 = value_212
                if math.isnan(value_213):
                    value_213 = 0
                elif math.isinf(value_213):
                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                else:
                    value_213 = int(value_213)
                value_214 = int(value_213) & ((1 << 64) - 1)
                if value_214 < 0 or value_214 >= len(value_210.cells):
                    raise PortableFault(1, None)
                value_215 = value_210.cells[value_214]
                value_215 = value_215._value if not value_215._state else value_215.get()
                value_216 = value_215 != 47.0
                value_208 = value_216
            value_217 = value_208
            if not value_217:
                break
            try:
                value_218 = local_t2p_l98_fb80d8a83a_204
                value_219 = value_218 - 1.0
                local_t2p_l98_fb80d8a83a_204 = value_219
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
        value_220 = local_t2p_l90_7eadb0def4_5
        if value_220 is None:
            raise PortableFault(1, None)
        value_221 = value_220._value if not value_220._state else value_220.get()
        value_222 = (value_221._fields[11].get() if value_221._addressed & (1 << 11) else value_221._fields[11])
        value_223 = local_t2p_l97_710aa6b62f_198
        if value_223 is None:
            raise PortableFault(1, None)
        value_224 = value_223._value if not value_223._state else value_223.get()
        value_225 = 0.0
        if math.isnan(value_225):
            value_225 = 0
        elif math.isinf(value_225):
            value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
        else:
            value_225 = int(value_225)
        value_226 = int(value_225) & ((1 << 64) - 1)
        value_227 = local_t2p_l98_fb80d8a83a_204
        value_228 = value_227
        if math.isnan(value_228):
            value_228 = 0
        elif math.isinf(value_228):
            value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
        else:
            value_228 = int(value_228)
        value_229 = int(value_228) & ((1 << 64) - 1)
        if value_226 < 0 or value_229 < value_226 or value_229 > len(value_224.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_230 = bytearray()
        for value_231 in range(value_226, value_229):
            value_232 = value_224.cells[value_231]
            value_232 = value_232._value if not value_232._state else value_232.get()
            if not (0 <= value_232 <= 65535) or int(value_232) != value_232:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_233 = int(value_232)
            value_230.append(value_233 & 255)
            value_230.append(value_233 >> 8)
        try:
            value_234 = value_230.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_235 = value_222 + value_234
        value_236 = local_t2p_l93_bae8f70828_52
        value_237 = value_235 + value_236
        value_238 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_237, True, True)
        return value_238
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518 = False
def fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518(state):
    "Generated function: fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518"
    global _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_browserEndpoin_2b82a49518 = True
    try:
        value_1 = _WeakMap(state._heap)
        local_t2p_l99_92f082e013_1 = value_1
        value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3, True)
        value_5 = _Cell("searchParams")
        value_6 = _Vector([value_5], 1)
        local_t2p_l100_b145b592de_6 = _Cell(value_6)
        value_8 = local_t2p_l100_b145b592de_6
        value_9 = value_8
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_4, "URL.prototype", value_9, True)
        local_t2p_l101_11840e347f_10 = value_10
        def value_12():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_12()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534), (state, ))
        value_13 = value_12()
        value_14 = local_t2p_l99_92f082e013_1
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                return value_16(value_18)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289), (state, capture0,))
        value_19 = value_16(value_15)
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "URL", 1.0, value_13, value_19, "function URL() { [native code] }", True)
        local_t2p_l102_cfdbf1cea5_20 = value_20
        value_22 = local_t2p_l102_cfdbf1cea5_20
        value_23 = value_22.tag
        value_24 = value_23 != 7
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l101_11840e347f_10
            value_27 = value_26.tag
            value_28 = value_27 != 7
            value_25 = value_28
        if value_25:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing URL prototype", True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l102_cfdbf1cea5_20
        if value_30.tag != 7:
            raise PortableFault(1, None)
        value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
        value_32 = local_t2p_l101_11840e347f_10
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_31, "prototype", value_32, False, False, False, True)
        value_34 = local_t2p_l101_11840e347f_10
        if value_34.tag != 7:
            raise PortableFault(1, None)
        value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
        value_36 = local_t2p_l102_cfdbf1cea5_20
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, "constructor", value_36, False, True, True, True)
        value_38 = local_t2p_l101_11840e347f_10
        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_40 = _Cell(value_39)
        value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_40, value_42], 2)
        local_t2p_l103_c6600a5705_43 = _Cell(value_43)
        value_45 = local_t2p_l103_c6600a5705_43
        value_46 = value_45
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_38, value_46, True)
        value_48 = local_t2p_l101_11840e347f_10
        if value_48.tag != 7:
            raise PortableFault(1, None)
        value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
        value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "URL", True)
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_49, value_50, value_51, False, False, True, True)
        value_53 = local_t2p_l99_92f082e013_1
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365(state, capture0, _Cell(argument1))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                return value_55(value_57)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365), (state, capture0,))
        value_58 = value_55(value_54)
        local_t2p_l104_7e36effbcb_58 = value_58
        value_60 = [_Cell(item) for item in ("href", "origin", "protocol", "username", "password", "host", "hostname", "port", "pathname", "search", "hash",)]
        value_61 = _Vector(value_60, 11)
        local_t2p_l105_94afa48e74_61 = _Cell(value_61)
        value_63 = local_t2p_l105_94afa48e74_61
        value_64 = value_63
        local_t2p_l106_ce297db04e_64 = value_64
        local_t2p_l107_4e12ac27c8_65 = 0.0
        while True:
            value_67 = local_t2p_l107_4e12ac27c8_65
            value_68 = local_t2p_l106_ce297db04e_64
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = value_67 < value_72
            value_74 = value_73
            if not value_74:
                break
            try:
                value_75 = local_t2p_l106_ce297db04e_64
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l107_4e12ac27c8_65
                value_78 = value_77
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_76.cells):
                    raise PortableFault(1, None)
                value_80 = value_76.cells[value_79]
                value_80 = value_80._value if not value_80._state else value_80.get()
                local_t2p_l108_d9cd7b3475_80 = value_80
                value_82 = local_t2p_l108_d9cd7b3475_80
                value_83 = "get " + value_82
                value_84 = local_t2p_l104_7e36effbcb_58
                value_85 = _Cell(value_84)
                value_86 = local_t2p_l108_d9cd7b3475_80
                value_87 = _Cell(value_86)
                def value_88(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_89 = capture0._value if not capture0._state else capture0.get()
                        value_90 = value_89.clone() if value_89 is not None else None
                        value_91 = _Cell(value_90)
                        value_92 = capture1._value if not capture1._state else capture1.get()
                        value_93 = _Cell(value_92)
                        return value_88(value_91, value_93)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e), (state, capture0, capture1,))
                value_94 = value_88(value_85, value_87)
                value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_83, 0.0, value_94, True)
                local_t2p_l109_9cb708f1bd_95 = value_95
                value_97 = local_t2p_l108_d9cd7b3475_80
                value_98 = value_97 == "origin"
                if value_98:
                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_99 = value_100
                else:
                    value_101 = local_t2p_l108_d9cd7b3475_80
                    value_102 = "set " + value_101
                    value_103 = local_t2p_l104_7e36effbcb_58
                    value_104 = _Cell(value_103)
                    value_105 = local_t2p_l108_d9cd7b3475_80
                    value_106 = _Cell(value_105)
                    def value_107(capture0, capture1):
                        def invoke(argument2, argument3):
                            return fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_108 = capture0._value if not capture0._state else capture0.get()
                            value_109 = value_108.clone() if value_108 is not None else None
                            value_110 = _Cell(value_109)
                            value_111 = capture1._value if not capture1._state else capture1.get()
                            value_112 = _Cell(value_111)
                            return value_107(value_110, value_112)
                        return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14), (state, capture0, capture1,))
                    value_113 = value_107(value_104, value_106)
                    value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_102, 1.0, value_113, True)
                    value_99 = value_114
                local_t2p_l110_ea352cdc7a_114 = value_99
                value_116 = local_t2p_l101_11840e347f_10
                if value_116.tag != 7:
                    raise PortableFault(1, None)
                value_117 = (value_116._payload[0] if type(value_116._payload) is tuple else value_116._payload[0].get())
                value_118 = local_t2p_l108_d9cd7b3475_80
                value_119 = local_t2p_l109_9cb708f1bd_95
                value_120 = local_t2p_l110_ea352cdc7a_114
                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_117, value_118, value_119, value_120, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_122 = local_t2p_l107_4e12ac27c8_65
                value_123 = value_122 + 1.0
                local_t2p_l107_4e12ac27c8_65 = value_123
            except _Continue:
                continue
            except _Break:
                break
        value_124 = local_t2p_l104_7e36effbcb_58
        value_125 = _Cell(value_124)
        def value_126(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = value_127.clone() if value_127 is not None else None
                value_129 = _Cell(value_128)
                return value_126(value_129)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f), (state, capture0,))
        value_130 = value_126(value_125)
        local_t2p_l111_90fcc95819_130 = value_130
        value_132 = local_t2p_l101_11840e347f_10
        if value_132.tag != 7:
            raise PortableFault(1, None)
        value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
        value_134 = local_t2p_l111_90fcc95819_130
        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_134, True)
        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_133, "toString", value_135, True, True, True, True)
        value_137 = local_t2p_l101_11840e347f_10
        if value_137.tag != 7:
            raise PortableFault(1, None)
        value_138 = (value_137._payload[0] if type(value_137._payload) is tuple else value_137._payload[0].get())
        value_139 = local_t2p_l111_90fcc95819_130
        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toJSON", 0.0, value_139, True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_138, "toJSON", value_140, True, True, True, True)
        value_142 = local_t2p_l102_cfdbf1cea5_20
        return value_142
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, local_t2p_l112_d2555c70f0_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_transports_175_7518afdddd"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l113_2af19f2002_2 = _Cell(value_2)
        value_4 = local_t2p_l113_2af19f2002_2
        value_5 = value_4
        local_t2p_l114_c1b047f1d0_5 = value_5
        value_7 = state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l112_d2555c70f0_0
        value_9 = local_t2p_l114_c1b047f1d0_5
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
        value_10 = value_7.entries.get(id(value_8))
        if value_10 is None:
            value_11 = value_9
        else:
            value_11 = value_10[1]
        value_12 = value_11
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697 = False
def fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697 = True
    try:
        value_3 = local_t2p_l115_7d3eede67d_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[13].get() if value_4._addressed & (1 << 13) else value_4._fields[13])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l115_7d3eede67d_0
            value_10 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_9, True)
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_14 != 0.0
            value_8 = value_15
        if value_8:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document transport already attached or retired", True)
            return None
        else:
            pass
        value_17 = local_t2p_l116_1b5eaeac14_1
        value_18 = Type_t2p_rt_browser_program_ts_DocumentTransp_f0e5a8191f(value_17)
        local_t2p_l117_eddef7ff3e_18 = _Cell(value_18)
        value_20 = local_t2p_l117_eddef7ff3e_18
        value_21 = value_20
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l118_0f6ac37989_23 = _Cell(value_23)
        value_25 = local_t2p_l118_0f6ac37989_23
        value_26 = value_25
        local_t2p_l119_ee62bc8e3f_26 = value_26
        value_28 = state.global_t2p_rt_browser_program_ts_channels_17458_00bc3fc568
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = local_t2p_l115_7d3eede67d_0
        value_30 = local_t2p_l119_ee62bc8e3f_26
        if not isinstance(value_28, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_28.check(state._heap, value_29, 1, "t2p: invalid weak-table handle")
        value_28.set_entry(value_29, value_30)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310 = False
def fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310(state, local_t2p_l120_83e9545801_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_installDocumen_40bdf4f310 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l121_e79894b9e9_2 = _Cell(value_2)
        value_4 = local_t2p_l121_e79894b9e9_2
        value_5 = value_4
        local_t2p_l122_6062ad4e09_5 = value_5
        value_7 = local_t2p_l120_83e9545801_0
        value_8 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_7, True)
        local_t2p_l123_b768544202_8 = value_8
        local_t2p_l124_90f030d837_9 = _Cell(0.0)
        value_11 = state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = local_t2p_l120_83e9545801_0
        value_13 = local_t2p_l122_6062ad4e09_5
        if not isinstance(value_11, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_11.check(state._heap, value_12, 1, "t2p: invalid weak-table handle")
        value_11.set_entry(value_12, value_13)
        value_14 = _WeakMap(state._heap)
        local_t2p_l125_dfc203f750_14 = value_14
        value_16 = local_t2p_l125_dfc203f750_14
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4), (state, capture0,))
        value_21 = value_18(value_17)
        local_t2p_l126_a538c967b7_21 = value_21
        value_23 = local_t2p_l120_83e9545801_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
        value_26 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_25, "EventTarget", True, True)
        value_27 = [_Cell(item) for item in ("protocol", "extensions", "binaryType", "bufferedAmount", "onopen", "onerror", "onclose", "onmessage",)]
        value_28 = _Vector(value_27, 8)
        local_t2p_l127_ca7e0756c7_28 = _Cell(value_28)
        value_30 = local_t2p_l127_ca7e0756c7_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_26, "WebSocket.prototype", value_31, True)
        local_t2p_l128_3a025aedb1_32 = value_32
        def value_34():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_34()
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05), (state, ))
        value_35 = value_34()
        value_36 = local_t2p_l120_83e9545801_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l122_6062ad4e09_5
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l124_90f030d837_9
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l125_dfc203f750_14
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                value_51 = capture3._value if not capture3._state else capture3.get()
                value_52 = _Cell(value_51)
                return value_44(value_46, value_48, value_50, value_52)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9), (state, capture0, capture1, capture2, capture3,))
        value_53 = value_44(value_37, value_39, value_41, value_43)
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "WebSocket", 1.0, value_35, value_53, "function WebSocket() { [native code] }", True)
        local_t2p_l129_56603719a4_54 = value_54
        value_56 = local_t2p_l129_56603719a4_54
        value_57 = value_56.tag
        value_58 = value_57 != 7
        value_59 = value_58
        if not value_58:
            value_60 = local_t2p_l128_3a025aedb1_32
            value_61 = value_60.tag
            value_62 = value_61 != 7
            value_59 = value_62
        if value_59:
            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing WebSocket prototype", True)
            return None
        else:
            pass
        value_64 = local_t2p_l129_56603719a4_54
        if value_64.tag != 7:
            raise PortableFault(1, None)
        value_65 = (value_64._payload[0] if type(value_64._payload) is tuple else value_64._payload[0].get())
        value_66 = local_t2p_l128_3a025aedb1_32
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_65, "prototype", value_66, False, False, False, True)
        value_68 = local_t2p_l128_3a025aedb1_32
        if value_68.tag != 7:
            raise PortableFault(1, None)
        value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
        value_70 = local_t2p_l129_56603719a4_54
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_69, "constructor", value_70, False, True, True, True)
        value_72 = [_Cell(item) for item in ("CONNECTING", "OPEN", "CLOSING", "CLOSED",)]
        value_73 = _Vector(value_72, 4)
        local_t2p_l130_57da4bd172_73 = _Cell(value_73)
        value_75 = local_t2p_l130_57da4bd172_73
        value_76 = value_75
        local_t2p_l131_8161343142_76 = value_76
        local_t2p_l132_5f21fb8a24_77 = 0.0
        while True:
            value_79 = local_t2p_l132_5f21fb8a24_77
            value_80 = local_t2p_l131_8161343142_76
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = len(value_81.cells)
            value_83 = int(value_82) & ((1 << 64) - 1)
            value_84 = float(value_83)
            value_85 = value_79 < value_84
            value_86 = value_85
            if not value_86:
                break
            try:
                value_87 = local_t2p_l129_56603719a4_54
                if value_87.tag != 7:
                    raise PortableFault(1, None)
                value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                value_89 = local_t2p_l131_8161343142_76
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = local_t2p_l132_5f21fb8a24_77
                value_92 = value_91
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_93 < 0 or value_93 >= len(value_90.cells):
                    raise PortableFault(1, None)
                value_94 = value_90.cells[value_93]
                value_94 = value_94._value if not value_94._state else value_94.get()
                value_95 = local_t2p_l132_5f21fb8a24_77
                value_96 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_95, True)
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_88, value_94, value_96, True, False, False, True)
                value_98 = local_t2p_l128_3a025aedb1_32
                if value_98.tag != 7:
                    raise PortableFault(1, None)
                value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
                value_100 = local_t2p_l131_8161343142_76
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l132_5f21fb8a24_77
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                value_106 = local_t2p_l132_5f21fb8a24_77
                value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_106, True)
                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_99, value_105, value_107, True, False, False, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l132_5f21fb8a24_77
                value_110 = value_109 + 1.0
                local_t2p_l132_5f21fb8a24_77 = value_110
            except _Continue:
                continue
            except _Break:
                break
        value_111 = local_t2p_l128_3a025aedb1_32
        if value_111.tag != 7:
            raise PortableFault(1, None)
        value_112 = (value_111._payload[0] if type(value_111._payload) is tuple else value_111._payload[0].get())
        value_113 = local_t2p_l126_a538c967b7_21
        value_114 = _Cell(value_113)
        def value_115(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_116 = capture0._value if not capture0._state else capture0.get()
                value_117 = value_116.clone() if value_116 is not None else None
                value_118 = _Cell(value_117)
                return value_115(value_118)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e), (state, capture0,))
        value_119 = value_115(value_114)
        value_120 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get readyState", 0.0, value_119, True)
        value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_112, "readyState", value_120, value_121, True, True)
        value_123 = local_t2p_l128_3a025aedb1_32
        if value_123.tag != 7:
            raise PortableFault(1, None)
        value_124 = (value_123._payload[0] if type(value_123._payload) is tuple else value_123._payload[0].get())
        value_125 = local_t2p_l120_83e9545801_0
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l123_b768544202_8
        value_128 = _Cell(value_127)
        value_129 = local_t2p_l126_a538c967b7_21
        value_130 = _Cell(value_129)
        def value_131(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_132 = capture0._value if not capture0._state else capture0.get()
                value_133 = _Cell(value_132)
                value_134 = capture1._value if not capture1._state else capture1.get()
                value_135 = _Cell(value_134)
                value_136 = capture2._value if not capture2._state else capture2.get()
                value_137 = value_136.clone() if value_136 is not None else None
                value_138 = _Cell(value_137)
                return value_131(value_133, value_135, value_138)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2), (state, capture0, capture1, capture2,))
        value_139 = value_131(value_126, value_128, value_130)
        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "send", 1.0, value_139, True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_124, "send", value_140, True, True, True, True)
        value_142 = local_t2p_l128_3a025aedb1_32
        if value_142.tag != 7:
            raise PortableFault(1, None)
        value_143 = (value_142._payload[0] if type(value_142._payload) is tuple else value_142._payload[0].get())
        value_144 = local_t2p_l126_a538c967b7_21
        value_145 = _Cell(value_144)
        def value_146(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_147 = capture0._value if not capture0._state else capture0.get()
                value_148 = value_147.clone() if value_147 is not None else None
                value_149 = _Cell(value_148)
                return value_146(value_149)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e), (state, capture0,))
        value_150 = value_146(value_145)
        value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "close", 0.0, value_150, True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_143, "close", value_151, True, True, True, True)
        local_t2p_l133_93c8fd8dd5_152 = False
        local_t2p_l134_a802cd0be7_153 = False
        value_155 = local_t2p_l120_83e9545801_0
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
        if value_157 is None:
            raise PortableFault(1, None)
        value_158 = value_157._value if not value_157._state else value_157.get()
        value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
        local_t2p_l135_096085a258_159 = value_159
        value_161 = local_t2p_l135_096085a258_159
        value_162 = value_161.tag
        value_163 = value_162 == 7
        if value_163:
            local_t2p_l136_ae846fa7aa_163 = 0.0
            while True:
                value_165 = local_t2p_l136_ae846fa7aa_163
                value_166 = local_t2p_l135_096085a258_159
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
                    value_176 = local_t2p_l135_096085a258_159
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
                    value_181 = local_t2p_l136_ae846fa7aa_163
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
                    local_t2p_l137_81d478ef98_184 = value_184
                    value_186 = local_t2p_l137_81d478ef98_184
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                    value_189 = value_188.tag
                    value_190 = value_189 == 4
                    value_191 = value_190
                    if value_190:
                        value_192 = local_t2p_l137_81d478ef98_184
                        if value_192 is None:
                            raise PortableFault(1, None)
                        value_193 = value_192._value if not value_192._state else value_192.get()
                        value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                        if value_194.tag != 4:
                            raise PortableFault(1, None)
                        value_195 = (value_194._payload[0] if type(value_194._payload) is tuple else value_194._payload[0].get())
                        value_196 = value_195 == "fetch"
                        value_191 = value_196
                    value_197 = value_191
                    if value_191:
                        value_198 = local_t2p_l137_81d478ef98_184
                        if value_198 is None:
                            raise PortableFault(1, None)
                        value_199 = value_198._value if not value_198._state else value_198.get()
                        value_200 = (value_199._fields[4].get() if value_199._addressed & (1 << 4) else value_199._fields[4])
                        value_201 = not (value_200)
                        value_197 = value_201
                    value_202 = value_197
                    if value_197:
                        value_203 = local_t2p_l137_81d478ef98_184
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203._value if not value_203._state else value_203.get()
                        value_205 = (value_204._fields[8].get() if value_204._addressed & (1 << 8) else value_204._fields[8])
                        value_206 = value_205 != ""
                        value_202 = value_206
                    if value_202:
                        value_207 = None
                        try:
                            value_209 = local_t2p_l137_81d478ef98_184
                            if value_209 is None:
                                raise PortableFault(1, None)
                            value_210 = value_209._value if not value_209._state else value_209.get()
                            value_208 = value_210
                        except PortableFault as value_211:
                            value_207 = value_211
                            value_208 = None
                        value_212 = local_t2p_l120_83e9545801_0
                        value_213 = _Cell(value_212)
                        def value_214(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_215 = capture0._value if not capture0._state else capture0.get()
                                value_216 = _Cell(value_215)
                                return value_214(value_216)
                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c), (state, capture0,))
                        value_217 = value_214(value_213)
                        value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fetch", 1.0, "function fetch() { [native code] }", False, True, value_217, True)
                        if value_207 is not None:
                            raise value_207
                        value_208._cell(1).value = value_218
                        value_219 = None
                        try:
                            value_221 = local_t2p_l137_81d478ef98_184
                            if value_221 is None:
                                raise PortableFault(1, None)
                            value_222 = value_221._value if not value_221._state else value_221.get()
                            value_220 = value_222
                        except PortableFault as value_223:
                            value_219 = value_223
                            value_220 = None
                        if value_219 is not None:
                            raise value_219
                        value_220._cell(8).value = ""
                        local_t2p_l134_a802cd0be7_153 = True
                    else:
                        pass
                    value_224 = local_t2p_l137_81d478ef98_184
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224._value if not value_224._state else value_224.get()
                    value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                    value_227 = value_226.tag
                    value_228 = value_227 == 4
                    value_229 = value_228
                    if value_228:
                        value_230 = local_t2p_l137_81d478ef98_184
                        if value_230 is None:
                            raise PortableFault(1, None)
                        value_231 = value_230._value if not value_230._state else value_230.get()
                        value_232 = (value_231._fields[0].get() if value_231._addressed & (1 << 0) else value_231._fields[0])
                        if value_232.tag != 4:
                            raise PortableFault(1, None)
                        value_233 = (value_232._payload[0] if type(value_232._payload) is tuple else value_232._payload[0].get())
                        value_234 = value_233 == "WebSocket"
                        value_229 = value_234
                    value_235 = value_229
                    if value_229:
                        value_236 = local_t2p_l137_81d478ef98_184
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236._value if not value_236._state else value_236.get()
                        value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                        value_239 = not (value_238)
                        value_235 = value_239
                    value_240 = value_235
                    if value_235:
                        value_241 = local_t2p_l137_81d478ef98_184
                        if value_241 is None:
                            raise PortableFault(1, None)
                        value_242 = value_241._value if not value_241._state else value_241.get()
                        value_243 = (value_242._fields[8].get() if value_242._addressed & (1 << 8) else value_242._fields[8])
                        value_244 = value_243 != ""
                        value_240 = value_244
                    if value_240:
                        value_245 = None
                        try:
                            value_247 = local_t2p_l137_81d478ef98_184
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247._value if not value_247._state else value_247.get()
                            value_246 = value_248
                        except PortableFault as value_249:
                            value_245 = value_249
                            value_246 = None
                        value_250 = local_t2p_l129_56603719a4_54
                        if value_245 is not None:
                            raise value_245
                        value_246._cell(1).value = value_250
                        value_251 = None
                        try:
                            value_253 = local_t2p_l137_81d478ef98_184
                            if value_253 is None:
                                raise PortableFault(1, None)
                            value_254 = value_253._value if not value_253._state else value_253.get()
                            value_252 = value_254
                        except PortableFault as value_255:
                            value_251 = value_255
                            value_252 = None
                        if value_251 is not None:
                            raise value_251
                        value_252._cell(8).value = ""
                        local_t2p_l133_93c8fd8dd5_152 = True
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_256 = local_t2p_l136_ae846fa7aa_163
                    value_257 = value_256 + 1.0
                    local_t2p_l136_ae846fa7aa_163 = value_257
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_258 = local_t2p_l134_a802cd0be7_153
        value_259 = not (value_258)
        value_260 = value_259
        if not value_259:
            value_261 = local_t2p_l133_93c8fd8dd5_152
            value_262 = not (value_261)
            value_260 = value_262
        if value_260:
            value_263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: expected unbound browser transport descriptors", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7 = False
def fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7(state, local_t2p_l138_ca7e7b6362_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_documentSocket_c8f3a82ee7 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l139_5521bc3a57_2 = _Cell(value_2)
        value_4 = local_t2p_l139_5521bc3a57_2
        value_5 = value_4
        local_t2p_l140_e536a2cffc_5 = value_5
        value_7 = state.global_t2p_rt_browser_program_ts_documentSocket_9f3c7f87b2
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l138_ca7e7b6362_0
        value_9 = local_t2p_l140_e536a2cffc_5
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
        value_10 = value_7.entries.get(id(value_8))
        if value_10 is None:
            value_11 = value_9
        else:
            value_11 = value_10[1]
        value_12 = value_11
        local_t2p_l141_870182163f_12 = value_12
        value_14 = local_t2p_l141_870182163f_12
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 == 0.0
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l138_ca7e7b6362_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[13].get() if value_22._addressed & (1 << 13) else value_22._fields[13])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
            value_20 = value_25
        if value_20:
            return False
        else:
            pass
        value_26 = local_t2p_l138_ca7e7b6362_0
        value_27 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_26, True)
        local_t2p_l142_7614050236_27 = value_27
        value_29 = local_t2p_l141_870182163f_12
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = len(value_30.cells)
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        local_t2p_l143_6d81c35155_33 = value_33
        local_t2p_l144_afba9a0f90_34 = 0.0
        while True:
            value_36 = local_t2p_l144_afba9a0f90_34
            value_37 = local_t2p_l143_6d81c35155_33
            value_38 = value_36 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l141_870182163f_12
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
                if value_43 < 0 or value_43 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_44 = value_41.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                local_t2p_l145_0cd52f4c23_44 = value_44
                local_t2p_l146_e0c98ecf34_45 = 1.0
                while True:
                    value_47 = local_t2p_l146_e0c98ecf34_45
                    value_48 = local_t2p_l141_870182163f_12
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_47 < value_52
                    value_54 = value_53
                    if not value_54:
                        break
                    try:
                        value_55 = None
                        try:
                            value_57 = local_t2p_l141_870182163f_12
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57._value if not value_57._state else value_57.get()
                            value_56 = value_58
                        except PortableFault as value_59:
                            value_55 = value_59
                            value_56 = None
                        value_60 = local_t2p_l146_e0c98ecf34_45
                        value_61 = value_60 - 1.0
                        value_62 = value_61
                        if math.isnan(value_62):
                            value_62 = 0
                        elif math.isinf(value_62):
                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                        else:
                            value_62 = int(value_62)
                        value_63 = int(value_62) & ((1 << 64) - 1)
                        value_64 = local_t2p_l141_870182163f_12
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64._value if not value_64._state else value_64.get()
                        value_66 = local_t2p_l146_e0c98ecf34_45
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
                        if value_55 is not None:
                            raise value_55
                        if value_63 < 0 or value_63 >= len(value_56.cells):
                            raise PortableFault(1, None)
                        value_56.cells[value_63].value = value_69
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_70 = local_t2p_l146_e0c98ecf34_45
                        value_71 = value_70 + 1.0
                        local_t2p_l146_e0c98ecf34_45 = value_71
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_72 = local_t2p_l141_870182163f_12
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = value_75 > 0
                if value_76:
                    value_77 = local_t2p_l141_870182163f_12
                    value_78 = local_t2p_l141_870182163f_12
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = len(value_79.cells)
                    value_81 = int(value_80) & ((1 << 64) - 1)
                    value_82 = value_81 - 1
                    value_83 = int(value_82) & ((1 << 64) - 1)
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_84 = value_77._value if not value_77._state else value_77.get()
                    if value_83 < 0 or value_83 > len(value_84.cells):
                        raise PortableFault(1, None)
                    for value_85 in value_84.cells[value_83:]:
                        value_85.clear()
                    del value_84.cells[value_83:]
                else:
                    pass
                local_t2p_l147_f90dc91665_85 = _Cell("error")
                local_t2p_l148_6d4368a803_86 = _Cell("")
                value_88 = local_t2p_l142_7614050236_27
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = len(value_89.cells)
                value_91 = int(value_90) & ((1 << 64) - 1)
                value_92 = float(value_91)
                value_93 = value_92 != 0.0
                if value_93:
                    value_94 = local_t2p_l145_0cd52f4c23_44
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94._value if not value_94._state else value_94.get()
                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                    value_97 = value_96 == 0.0
                    if value_97:
                        value_98 = local_t2p_l142_7614050236_27
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98._value if not value_98._state else value_98.get()
                        value_100 = 0.0
                        if math.isnan(value_100):
                            value_100 = 0
                        elif math.isinf(value_100):
                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                        else:
                            value_100 = int(value_100)
                        value_101 = int(value_100) & ((1 << 64) - 1)
                        if value_101 < 0 or value_101 >= len(value_99.cells):
                            raise PortableFault(1, None)
                        value_102 = value_99.cells[value_101]
                        value_102 = value_102._value if not value_102._state else value_102.get()
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102._value if not value_102._state else value_102.get()
                        value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                        value_105 = local_t2p_l145_0cd52f4c23_44
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = (value_106._fields[2].get() if value_106._addressed & (1 << 2) else value_106._fields[2])
                        value_108 = local_t2p_l145_0cd52f4c23_44
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108._value if not value_108._state else value_108.get()
                        value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_111 = value_104.invoke(2.0, value_107, value_110, "")
                        local_t2p_l149_a3697c3e83_111 = value_111
                        value_113 = local_t2p_l149_a3697c3e83_111
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                        value_116 = value_115 == 1.0
                        if value_116:
                            value_117 = None
                            try:
                                value_119 = local_t2p_l145_0cd52f4c23_44
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119._value if not value_119._state else value_119.get()
                                value_118 = value_120
                            except PortableFault as value_121:
                                value_117 = value_121
                                value_118 = None
                            if value_117 is not None:
                                raise value_117
                            value_118._cell(5).value = True
                            value_122 = None
                            try:
                                value_124 = local_t2p_l145_0cd52f4c23_44
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124._value if not value_124._state else value_124.get()
                                value_123 = value_125
                            except PortableFault as value_126:
                                value_122 = value_126
                                value_123 = None
                            if value_122 is not None:
                                raise value_122
                            value_123._cell(1).value = 1.0
                            local_t2p_l147_f90dc91665_85._value = "open"
                            local_t2p_l147_f90dc91665_85._state = 0
                        else:
                            pass
                    else:
                        value_127 = local_t2p_l145_0cd52f4c23_44
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                        value_130 = value_129 == 1.0
                        if value_130:
                            value_131 = local_t2p_l142_7614050236_27
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131._value if not value_131._state else value_131.get()
                            value_133 = 0.0
                            if math.isnan(value_133):
                                value_133 = 0
                            elif math.isinf(value_133):
                                value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                            else:
                                value_133 = int(value_133)
                            value_134 = int(value_133) & ((1 << 64) - 1)
                            if value_134 < 0 or value_134 >= len(value_132.cells):
                                raise PortableFault(1, None)
                            value_135 = value_132.cells[value_134]
                            value_135 = value_135._value if not value_135._state else value_135.get()
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135._value if not value_135._state else value_135.get()
                            value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                            value_138 = local_t2p_l145_0cd52f4c23_44
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138._value if not value_138._state else value_138.get()
                            value_140 = (value_139._fields[2].get() if value_139._addressed & (1 << 2) else value_139._fields[2])
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_141 = value_137.invoke(4.0, value_140, "", "")
                            local_t2p_l150_e87f8ce08f_141 = value_141
                            value_143 = local_t2p_l150_e87f8ce08f_141
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143._value if not value_143._state else value_143.get()
                            value_145 = (value_144._fields[0].get() if value_144._addressed & (1 << 0) else value_144._fields[0])
                            value_146 = value_145 == 0.0
                            if value_146:
                                def value_147():
                                    nonlocal local_t2p_l138_ca7e7b6362_0, local_t2p_l143_6d81c35155_33, local_t2p_l144_afba9a0f90_34
                                    value_148 = local_t2p_l141_870182163f_12
                                    if value_148 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_148._value if not value_148._state else value_148.get()
                                    value_150 = local_t2p_l145_0cd52f4c23_44
                                    value_151 = value_149.capacity
                                    try:
                                        value_149.cells.append(_Cell(value_150))
                                        value_152 = len(value_149.cells)
                                        value_149.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                        if value_149.capacity != value_151:
                                            value_149.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                    raise _Continue()
                                value_147()
                            else:
                                pass
                            value_153 = local_t2p_l150_e87f8ce08f_141
                            if value_153 is None:
                                raise PortableFault(1, None)
                            value_154 = value_153._value if not value_153._state else value_153.get()
                            value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
                            value_156 = value_155 == 1.0
                            if value_156:
                                def value_157():
                                    nonlocal local_t2p_l138_ca7e7b6362_0, local_t2p_l143_6d81c35155_33, local_t2p_l144_afba9a0f90_34
                                    local_t2p_l147_f90dc91665_85._value = "message"
                                    local_t2p_l147_f90dc91665_85._state = 0
                                    value_158 = local_t2p_l150_e87f8ce08f_141
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158._value if not value_158._state else value_158.get()
                                    value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                    local_t2p_l148_6d4368a803_86._value = value_160
                                    local_t2p_l148_6d4368a803_86._state = 0
                                value_157()
                            else:
                                pass
                            value_161 = local_t2p_l150_e87f8ce08f_141
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161._value if not value_161._state else value_161.get()
                            value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                            value_164 = value_163 == 3.0
                            if value_164:
                                def value_165():
                                    nonlocal local_t2p_l138_ca7e7b6362_0, local_t2p_l143_6d81c35155_33, local_t2p_l144_afba9a0f90_34
                                    local_t2p_l147_f90dc91665_85._value = "close"
                                    local_t2p_l147_f90dc91665_85._state = 0
                                value_165()
                            else:
                                pass
                        else:
                            value_166 = local_t2p_l145_0cd52f4c23_44
                            if value_166 is None:
                                raise PortableFault(1, None)
                            value_167 = value_166._value if not value_166._state else value_166.get()
                            value_168 = (value_167._fields[5].get() if value_167._addressed & (1 << 5) else value_167._fields[5])
                            if value_168:
                                def value_169():
                                    nonlocal local_t2p_l138_ca7e7b6362_0, local_t2p_l143_6d81c35155_33, local_t2p_l144_afba9a0f90_34
                                    value_170 = local_t2p_l142_7614050236_27
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170._value if not value_170._state else value_170.get()
                                    value_172 = 0.0
                                    if math.isnan(value_172):
                                        value_172 = 0
                                    elif math.isinf(value_172):
                                        value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                    else:
                                        value_172 = int(value_172)
                                    value_173 = int(value_172) & ((1 << 64) - 1)
                                    if value_173 < 0 or value_173 >= len(value_171.cells):
                                        raise PortableFault(1, None)
                                    value_174 = value_171.cells[value_173]
                                    value_174 = value_174._value if not value_174._state else value_174.get()
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174._value if not value_174._state else value_174.get()
                                    value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                    value_177 = local_t2p_l145_0cd52f4c23_44
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177._value if not value_177._state else value_177.get()
                                    value_179 = (value_178._fields[2].get() if value_178._addressed & (1 << 2) else value_178._fields[2])
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_176.invoke(5.0, value_179, "", "")
                                    local_t2p_l147_f90dc91665_85._value = "close"
                                    local_t2p_l147_f90dc91665_85._state = 0
                                value_169()
                            else:
                                pass
                else:
                    pass
                value_181 = local_t2p_l138_ca7e7b6362_0
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181._value if not value_181._state else value_181.get()
                value_183 = (value_182._fields[3].get() if value_182._addressed & (1 << 3) else value_182._fields[3])
                value_184 = local_t2p_l145_0cd52f4c23_44
                if value_184 is None:
                    raise PortableFault(1, None)
                value_185 = value_184._value if not value_184._state else value_184.get()
                value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                value_187 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_183, value_186, True)
                local_t2p_l151_9fc4f6207a_187 = value_187
                value_189 = local_t2p_l147_f90dc91665_85._value if not local_t2p_l147_f90dc91665_85._state else local_t2p_l147_f90dc91665_85.get()
                value_190 = value_189 == "open"
                value_191 = value_190
                if not value_190:
                    value_192 = local_t2p_l147_f90dc91665_85._value if not local_t2p_l147_f90dc91665_85._state else local_t2p_l147_f90dc91665_85.get()
                    value_193 = value_192 == "message"
                    value_191 = value_193
                if value_191:
                    value_194 = local_t2p_l141_870182163f_12
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = local_t2p_l145_0cd52f4c23_44
                    value_197 = value_195.capacity
                    try:
                        value_195.cells.append(_Cell(value_196))
                        value_198 = len(value_195.cells)
                        value_195.capacity = value_197 if value_198 <= value_197 else max(value_198, max(1, value_197 * 2))
                        if value_195.capacity != value_197:
                            value_195.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_199 = None
                    try:
                        value_201 = local_t2p_l145_0cd52f4c23_44
                        if value_201 is None:
                            raise PortableFault(1, None)
                        value_202 = value_201._value if not value_201._state else value_201.get()
                        value_200 = value_202
                    except PortableFault as value_203:
                        value_199 = value_203
                        value_200 = None
                    if value_199 is not None:
                        raise value_199
                    value_200._cell(1).value = 3.0
                value_204 = local_t2p_l138_ca7e7b6362_0
                if value_204 is None:
                    raise PortableFault(1, None)
                value_205 = value_204._value if not value_204._state else value_204.get()
                value_206 = (value_205._fields[3].get() if value_205._addressed & (1 << 3) else value_205._fields[3])
                if value_206 is None:
                    raise PortableFault(1, None)
                value_207 = value_206._value if not value_206._state else value_206.get()
                value_208 = (value_207._fields[6].get() if value_207._addressed & (1 << 6) else value_207._fields[6])
                value_209 = local_t2p_l138_ca7e7b6362_0
                value_210 = _Cell(value_209)
                value_211 = local_t2p_l145_0cd52f4c23_44
                value_212 = _Cell(value_211)
                value_213 = local_t2p_l147_f90dc91665_85
                value_214 = _Cell(value_213)
                value_215 = local_t2p_l148_6d4368a803_86
                value_216 = _Cell(value_215)
                value_217 = local_t2p_l151_9fc4f6207a_187
                value_218 = _Cell(value_217)
                def value_219(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_220 = capture0._value if not capture0._state else capture0.get()
                        value_221 = _Cell(value_220)
                        value_222 = capture1._value if not capture1._state else capture1.get()
                        value_223 = _Cell(value_222)
                        value_224 = capture2._value if not capture2._state else capture2.get()
                        value_225 = _Cell(value_224)
                        value_226 = capture3._value if not capture3._state else capture3.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture4._value if not capture4._state else capture4.get()
                        value_229 = _Cell(value_228)
                        return value_219(value_221, value_223, value_225, value_227, value_229)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75), (state, capture0, capture1, capture2, capture3, capture4,))
                value_230 = value_219(value_210, value_212, value_214, value_216, value_218)
                if value_208 is None:
                    raise PortableFault(1, None)
                value_231 = value_208.invoke(value_230)
                return True
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_232 = local_t2p_l144_afba9a0f90_34
                value_233 = value_232 + 1.0
                local_t2p_l144_afba9a0f90_34 = value_233
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13 = False
def fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
        local_t2p_l154_d6377fcd0c_2 = local_t2p_l154_d6377fcd0c_2._value if not local_t2p_l154_d6377fcd0c_2._state else local_t2p_l154_d6377fcd0c_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13, unit_276a81d31fb4, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13 = True
    try:
        value_4 = local_t2p_l152_3241db987f_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "location", True)
        local_t2p_l155_a896252f35_7 = value_7
        value_9 = local_t2p_l153_32630c5be0_1
        value_10 = local_t2p_l155_a896252f35_7
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "href", True)
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11, True)
        value_13 = fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, value_9, value_12, True, True)
        local_t2p_l156_cfe87aebb9_13 = value_13
        value_15 = local_t2p_l156_cfe87aebb9_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[11].get() if value_16._addressed & (1 << 11) else value_16._fields[11])
        value_18 = local_t2p_l155_a896252f35_7
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "origin", True)
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19, True)
        value_21 = value_17 != value_20
        value_22 = value_21
        if not value_21:
            value_23 = local_t2p_l156_cfe87aebb9_13
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
            value_26 = value_25 != ""
            value_22 = value_26
        value_27 = value_22
        if not value_22:
            value_28 = local_t2p_l156_cfe87aebb9_13
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
            value_31 = value_30 != ""
            value_27 = value_31
        if value_27:
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser fetch outside the selected asset origin needs a real transport", True)
            return value_32
        else:
            pass
        value_33 = local_t2p_l154_d6377fcd0c_2
        value_34 = value_33.tag
        value_35 = value_34 != 7
        value_36 = value_35
        if not value_35:
            value_37 = local_t2p_l154_d6377fcd0c_2
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "method", True)
            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38, True)
            value_40 = value_39 != "POST"
            value_36 = value_40
        if value_36:
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document channel only admits POST requests", True)
            return value_41
        else:
            pass
        value_42 = local_t2p_l154_d6377fcd0c_2
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "signal", True)
        local_t2p_l157_50fb04dc1b_43 = value_43
        value_45 = local_t2p_l157_50fb04dc1b_43
        value_46 = value_45.tag
        value_47 = value_46 != 0
        value_48 = value_47
        if value_47:
            value_49 = local_t2p_l157_50fb04dc1b_43
            value_50 = value_49.tag
            value_51 = value_50 != 1
            value_48 = value_51
        if value_48:
            value_52 = local_t2p_l152_3241db987f_0
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[7].get() if value_55._addressed & (1 << 7) else value_55._fields[7])
            value_57 = local_t2p_l157_50fb04dc1b_43
            if value_56 is None:
                raise PortableFault(1, None)
            value_58 = value_56.invoke(value_57, "Failed to execute 'fetch' on 'Window': ")
        else:
            pass
        value_59 = _Vector([], 0)
        local_t2p_l158_d72a5b5a82_59 = _Cell(value_59)
        value_61 = local_t2p_l158_d72a5b5a82_59
        value_62 = value_61
        local_t2p_l159_6525af1b89_62 = value_62
        value_64 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = local_t2p_l152_3241db987f_0
        value_66 = local_t2p_l159_6525af1b89_62
        if not isinstance(value_64, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_64.check(state._heap, value_65, 1, "t2p: invalid weak-table handle")
        value_67 = value_64.entries.get(id(value_65))
        if value_67 is None:
            value_68 = value_66
        else:
            value_68 = value_67[1]
        value_69 = value_68
        local_t2p_l160_dba3228c45_69 = value_69
        value_71 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l161_56399994a4_71 = value_71
        value_73 = local_t2p_l154_d6377fcd0c_2
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "body", True)
        local_t2p_l162_8080691cd2_74 = value_74
        value_76 = local_t2p_l162_8080691cd2_74
        value_77 = value_76.tag
        value_78 = value_77 != 4
        value_79 = value_78
        if not value_78:
            value_80 = local_t2p_l156_cfe87aebb9_13
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[9].get() if value_81._addressed & (1 << 9) else value_81._fields[9])
            value_83 = value_82 != ""
            value_79 = value_83
        value_84 = value_79
        if not value_79:
            value_85 = local_t2p_l156_cfe87aebb9_13
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = (value_86._fields[10].get() if value_86._addressed & (1 << 10) else value_86._fields[10])
            value_88 = value_87 != ""
            value_84 = value_88
        if value_84:
            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document RPC requires a plain path and a text payload", True)
            return value_89
        else:
            pass
        value_90 = local_t2p_l160_dba3228c45_69
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = local_t2p_l161_56399994a4_71
        value_93 = local_t2p_l157_50fb04dc1b_43
        value_94 = local_t2p_l156_cfe87aebb9_13
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94._value if not value_94._state else value_94.get()
        value_96 = (value_95._fields[8].get() if value_95._addressed & (1 << 8) else value_95._fields[8])
        value_97 = local_t2p_l162_8080691cd2_74
        if value_97.tag != 4:
            raise PortableFault(1, None)
        value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
        value_99 = Type_t2p_rt_browser_program_ts_DocumentReques_1eb87b9f78(value_92, value_93, value_96, value_98)
        local_t2p_l163_2b47db7f96_99 = _Cell(value_99)
        value_101 = local_t2p_l163_2b47db7f96_99
        value_102 = value_101
        value_103 = value_91.capacity
        try:
            value_91.cells.append(_Cell(value_102))
            value_104 = len(value_91.cells)
            value_91.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
            if value_91.capacity != value_103:
                value_91.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_105 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0
        value_105 = value_105._value if not value_105._state else value_105.get()
        value_106 = local_t2p_l152_3241db987f_0
        value_107 = local_t2p_l160_dba3228c45_69
        if not isinstance(value_105, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_105.check(state._heap, value_106, 1, "t2p: invalid weak-table handle")
        value_105.set_entry(value_106, value_107)
        value_108 = local_t2p_l161_56399994a4_71
        if value_108 is None:
            raise PortableFault(1, None)
        value_109 = value_108._value if not value_108._state else value_108.get()
        value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
        return value_110
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8(state, local_t2p_l164_eedf7b2887_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_documentRespon_c3c5ae6ec8"
    if not _by_value:
        local_t2p_l164_eedf7b2887_0 = local_t2p_l164_eedf7b2887_0._value if not local_t2p_l164_eedf7b2887_0._state else local_t2p_l164_eedf7b2887_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l165_e9f40e69ab_2 = _Cell(value_2)
        value_4 = local_t2p_l165_e9f40e69ab_2
        value_5 = value_4
        local_t2p_l166_17780fbaaa_5 = value_5
        value_7 = state.global_t2p_rt_browser_program_ts_documentReques_5390871ca0
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l164_eedf7b2887_0
        value_9 = local_t2p_l166_17780fbaaa_5
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
        value_10 = value_7.entries.get(id(value_8))
        if value_10 is None:
            value_11 = value_9
        else:
            value_11 = value_10[1]
        value_12 = value_11
        local_t2p_l167_539316a31d_12 = value_12
        value_14 = local_t2p_l164_eedf7b2887_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[13].get() if value_15._addressed & (1 << 13) else value_15._fields[13])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l167_539316a31d_12
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_24 == 0.0
            value_19 = value_25
        if value_19:
            return False
        else:
            pass
        value_26 = local_t2p_l167_539316a31d_12
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = 0.0
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        if value_29 < 0 or value_29 >= len(value_27.cells):
            raise PortableFault(1, None)
        value_30 = value_27.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        local_t2p_l168_b0cb593167_30 = value_30
        local_t2p_l169_cfb1510321_31 = 1.0
        while True:
            value_33 = local_t2p_l169_cfb1510321_31
            value_34 = local_t2p_l167_539316a31d_12
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 < value_38
            value_40 = value_39
            if not value_40:
                break
            try:
                value_41 = None
                try:
                    value_43 = local_t2p_l167_539316a31d_12
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_42 = value_44
                except PortableFault as value_45:
                    value_41 = value_45
                    value_42 = None
                value_46 = local_t2p_l169_cfb1510321_31
                value_47 = value_46 - 1.0
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = local_t2p_l167_539316a31d_12
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = local_t2p_l169_cfb1510321_31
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
                if value_41 is not None:
                    raise value_41
                if value_49 < 0 or value_49 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_42.cells[value_49].value = value_55
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l169_cfb1510321_31
                value_57 = value_56 + 1.0
                local_t2p_l169_cfb1510321_31 = value_57
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l167_539316a31d_12
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = len(value_59.cells)
        value_61 = int(value_60) & ((1 << 64) - 1)
        value_62 = value_61 > 0
        if value_62:
            value_63 = local_t2p_l167_539316a31d_12
            value_64 = local_t2p_l167_539316a31d_12
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = len(value_65.cells)
            value_67 = int(value_66) & ((1 << 64) - 1)
            value_68 = value_67 - 1
            value_69 = int(value_68) & ((1 << 64) - 1)
            if value_63 is None:
                raise PortableFault(1, None)
            value_70 = value_63._value if not value_63._state else value_63.get()
            if value_69 < 0 or value_69 > len(value_70.cells):
                raise PortableFault(1, None)
            for value_71 in value_70.cells[value_69:]:
                value_71.clear()
            del value_70.cells[value_69:]
        else:
            pass
        value_72 = local_t2p_l164_eedf7b2887_0
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
        value_77 = local_t2p_l164_eedf7b2887_0
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l168_b0cb593167_30
        value_80 = _Cell(value_79)
        def value_81(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d(state, capture0, capture1)
            def clone():
                value_82 = capture0._value if not capture0._state else capture0.get()
                value_83 = _Cell(value_82)
                value_84 = capture1._value if not capture1._state else capture1.get()
                value_85 = _Cell(value_84)
                return value_81(value_83, value_85)
            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d), (state, capture0, capture1,))
        value_86 = value_81(value_78, value_80)
        if value_76 is None:
            raise PortableFault(1, None)
        value_87 = value_76.invoke(value_86)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4(state) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__1c0780f4f4"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93(state, local_t2p_l170_ee05324780_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93, unit_5f1acd6a945c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93 = True
    try:
        value_2 = local_t2p_l170_ee05324780_0
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_2, True)
        value_4 = local_t2p_l170_ee05324780_0
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_4, True)
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, local_t2p_l176_e12fe5541c_5, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l173_06567c6827_2 = local_t2p_l173_06567c6827_2._value if not local_t2p_l173_06567c6827_2._state else local_t2p_l173_06567c6827_2.get()
        local_t2p_l174_40543aba3e_3 = local_t2p_l174_40543aba3e_3._value if not local_t2p_l174_40543aba3e_3._state else local_t2p_l174_40543aba3e_3.get()
        local_t2p_l175_9a4619eb6b_4 = local_t2p_l175_9a4619eb6b_4._value if not local_t2p_l175_9a4619eb6b_4._state else local_t2p_l175_9a4619eb6b_4.get()
        local_t2p_l176_e12fe5541c_5 = local_t2p_l176_e12fe5541c_5._value if not local_t2p_l176_e12fe5541c_5._state else local_t2p_l176_e12fe5541c_5.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8330322f02 = True
    try:
        value_7 = local_t2p_l172_329f1406cf_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 == 0.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l171_a234491217_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[13].get() if value_15._addressed & (1 << 13) else value_15._fields[13])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
            value_13 = value_18
        if value_13:
            return False
        else:
            pass
        value_19 = local_t2p_l174_40543aba3e_3
        local_t2p_l177_6943ff4e80_19 = value_19
        while True:
            value_21 = local_t2p_l177_6943ff4e80_19
            value_22 = local_t2p_l173_06567c6827_2
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_21 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l173_06567c6827_2
                value_32 = local_t2p_l177_6943ff4e80_19
                value_33 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_31, value_32, True)
                local_t2p_l178_3fae759af4_33 = value_33
                value_35 = local_t2p_l178_3fae759af4_33
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                value_38 = value_37 != "script"
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l178_3fae759af4_33
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                    value_43 = value_42 != "http://www.w3.org/1999/xhtml"
                    value_39 = value_43
                if value_39:
                    raise _Continue()
                else:
                    pass
                local_t2p_l179_3f91bb9e57_43 = False
                local_t2p_l180_1b5db7117d_44 = 0.0
                while True:
                    value_46 = local_t2p_l180_1b5db7117d_44
                    value_47 = local_t2p_l175_9a4619eb6b_4
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = len(value_48.cells)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = float(value_50)
                    value_52 = value_46 < value_51
                    value_53 = value_52
                    if not value_53:
                        break
                    try:
                        value_54 = local_t2p_l175_9a4619eb6b_4
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = local_t2p_l180_1b5db7117d_44
                        value_57 = value_56
                        if math.isnan(value_57):
                            value_57 = 0
                        elif math.isinf(value_57):
                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                        else:
                            value_57 = int(value_57)
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        if value_58 < 0 or value_58 >= len(value_55.cells):
                            raise PortableFault(1, None)
                        value_59 = value_55.cells[value_58]
                        value_59 = value_59._value if not value_59._state else value_59.get()
                        value_60 = local_t2p_l177_6943ff4e80_19
                        value_61 = value_59 == value_60
                        if value_61:
                            local_t2p_l179_3f91bb9e57_43 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_62 = local_t2p_l180_1b5db7117d_44
                        value_63 = value_62 + 1.0
                        local_t2p_l180_1b5db7117d_44 = value_63
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_64 = local_t2p_l179_3f91bb9e57_43
                if value_64:
                    raise _Continue()
                else:
                    pass
                value_65 = local_t2p_l178_3fae759af4_33
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[5].get() if value_66._addressed & (1 << 5) else value_66._fields[5])
                local_t2p_l181_d33c509333_67 = value_67
                while True:
                    value_69 = local_t2p_l181_d33c509333_67
                    value_70 = value_69 > 0.0
                    value_71 = value_70
                    if not value_71:
                        break
                    try:
                        value_72 = local_t2p_l173_06567c6827_2
                        value_73 = local_t2p_l181_d33c509333_67
                        value_74 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_72, value_73, True)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                        local_t2p_l181_d33c509333_67 = value_76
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
                value_77 = local_t2p_l181_d33c509333_67
                value_78 = value_77 != 0.0
                if value_78:
                    raise _Continue()
                else:
                    pass
                value_79 = local_t2p_l173_06567c6827_2
                value_80 = local_t2p_l177_6943ff4e80_19
                value_81 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_79, value_80, "src", True)
                local_t2p_l182_cadb927072_81 = value_81
                value_83 = local_t2p_l173_06567c6827_2
                value_84 = local_t2p_l177_6943ff4e80_19
                value_85 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_83, value_84, "type", True)
                local_t2p_l183_c8ce4b4dfb_85 = value_85
                value_87 = local_t2p_l182_cadb927072_81
                value_88 = value_87.tag
                value_89 = value_88 != 4
                if value_89:
                    raise _Continue()
                else:
                    pass
                value_90 = local_t2p_l183_c8ce4b4dfb_85
                value_91 = value_90.tag
                value_92 = value_91 == 4
                value_93 = value_92
                if value_92:
                    value_94 = local_t2p_l183_c8ce4b4dfb_85
                    if value_94.tag != 4:
                        raise PortableFault(1, None)
                    value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
                    value_96 = value_95 != ""
                    value_93 = value_96
                value_97 = value_93
                if value_93:
                    value_98 = local_t2p_l183_c8ce4b4dfb_85
                    if value_98.tag != 4:
                        raise PortableFault(1, None)
                    value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
                    value_100 = value_99 != "text/javascript"
                    value_97 = value_100
                if value_97:
                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: script type requires its original loading policy", True)
                    return False
                else:
                    pass
                value_102 = local_t2p_l182_cadb927072_81
                if value_102.tag != 4:
                    raise PortableFault(1, None)
                value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
                local_t2p_l184_b59a86a168_103 = value_103
                value_105 = local_t2p_l175_9a4619eb6b_4
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_107 = local_t2p_l177_6943ff4e80_19
                value_108 = value_106.capacity
                try:
                    value_106.cells.append(_Cell(value_107))
                    value_109 = len(value_106.cells)
                    value_106.capacity = value_108 if value_109 <= value_108 else max(value_109, max(1, value_108 * 2))
                    if value_106.capacity != value_108:
                        value_106.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                local_t2p_l185_cf50a3ed13_109 = False
                local_t2p_l186_9ff616a9ae_110 = 0.0
                while True:
                    value_112 = local_t2p_l186_9ff616a9ae_110
                    value_113 = local_t2p_l172_329f1406cf_1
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
                        value_120 = local_t2p_l172_329f1406cf_1
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120._value if not value_120._state else value_120.get()
                        value_122 = local_t2p_l186_9ff616a9ae_110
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
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125._value if not value_125._state else value_125.get()
                        value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                        value_128 = local_t2p_l184_b59a86a168_103
                        value_129 = value_127 != value_128
                        if value_129:
                            raise _Continue()
                        else:
                            pass
                        local_t2p_l187_a8ac76b31e_129 = 0.0
                        while True:
                            value_131 = local_t2p_l187_a8ac76b31e_129
                            value_132 = local_t2p_l176_e12fe5541c_5
                            if value_132 is None:
                                raise PortableFault(1, None)
                            value_133 = value_132._value if not value_132._state else value_132.get()
                            value_134 = len(value_133.cells)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            value_136 = float(value_135)
                            value_137 = value_131 < value_136
                            value_138 = value_137
                            if not value_138:
                                break
                            try:
                                def value_139():
                                    nonlocal local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, local_t2p_l176_e12fe5541c_5, local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_43, local_t2p_l181_d33c509333_67, local_t2p_l184_b59a86a168_103, local_t2p_l185_cf50a3ed13_109, local_t2p_l186_9ff616a9ae_110, local_t2p_l187_a8ac76b31e_129
                                    value_140 = local_t2p_l176_e12fe5541c_5
                                    if value_140 is None:
                                        raise PortableFault(1, None)
                                    value_141 = value_140._value if not value_140._state else value_140.get()
                                    value_142 = local_t2p_l187_a8ac76b31e_129
                                    value_143 = value_142
                                    if math.isnan(value_143):
                                        value_143 = 0
                                    elif math.isinf(value_143):
                                        value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                    else:
                                        value_143 = int(value_143)
                                    value_144 = int(value_143) & ((1 << 64) - 1)
                                    if value_144 < 0 or value_144 >= len(value_141.cells):
                                        raise PortableFault(1, None)
                                    value_145 = value_141.cells[value_144]
                                    value_145 = value_145._value if not value_145._state else value_145.get()
                                    value_146 = local_t2p_l184_b59a86a168_103
                                    value_147 = value_145 == value_146
                                    if value_147:
                                        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: repeated script evaluation requires a fresh script instance", True)
                                        raise _Return(False)
                                    else:
                                        pass
                                value_139()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_149():
                                    nonlocal local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, local_t2p_l176_e12fe5541c_5, local_t2p_l177_6943ff4e80_19, local_t2p_l179_3f91bb9e57_43, local_t2p_l181_d33c509333_67, local_t2p_l184_b59a86a168_103, local_t2p_l185_cf50a3ed13_109, local_t2p_l186_9ff616a9ae_110, local_t2p_l187_a8ac76b31e_129
                                    value_150 = local_t2p_l187_a8ac76b31e_129
                                    value_151 = value_150 + 1.0
                                    local_t2p_l187_a8ac76b31e_129 = value_151
                                value_149()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_152 = local_t2p_l176_e12fe5541c_5
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_154 = local_t2p_l184_b59a86a168_103
                        value_155 = value_153.capacity
                        try:
                            value_153.cells.append(_Cell(value_154))
                            value_156 = len(value_153.cells)
                            value_153.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                            if value_153.capacity != value_155:
                                value_153.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_157 = local_t2p_l172_329f1406cf_1
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_159 = local_t2p_l186_9ff616a9ae_110
                        value_160 = value_159
                        if math.isnan(value_160):
                            value_160 = 0
                        elif math.isinf(value_160):
                            value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                        else:
                            value_160 = int(value_160)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        if value_161 < 0 or value_161 >= len(value_158.cells):
                            raise PortableFault(1, None)
                        value_162 = value_158.cells[value_161]
                        value_162 = value_162._value if not value_162._state else value_162.get()
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162._value if not value_162._state else value_162.get()
                        value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                        local_t2p_l188_42f5e9db0d_164 = value_164
                        value_166 = local_t2p_l171_a234491217_0
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166._value if not value_166._state else value_166.get()
                        value_168 = (value_167._fields[3].get() if value_167._addressed & (1 << 3) else value_167._fields[3])
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168._value if not value_168._state else value_168.get()
                        value_170 = (value_169._fields[6].get() if value_169._addressed & (1 << 6) else value_169._fields[6])
                        value_171 = local_t2p_l188_42f5e9db0d_164
                        value_172 = _Cell(value_171)
                        def value_173(capture0):
                            def invoke():
                                return fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93(state, capture0)
                            def clone():
                                value_174 = capture0._value if not capture0._state else capture0.get()
                                value_175 = _Cell(value_174)
                                return value_173(value_175)
                            return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__abe9b3dc93), (state, capture0,))
                        value_176 = value_173(value_172)
                        if value_170 is None:
                            raise PortableFault(1, None)
                        value_177 = value_170.invoke(value_176)
                        local_t2p_l185_cf50a3ed13_109 = True
                        raise _Break()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_178 = local_t2p_l186_9ff616a9ae_110
                        value_179 = value_178 + 1.0
                        local_t2p_l186_9ff616a9ae_110 = value_179
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_180 = local_t2p_l171_a234491217_0
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180._value if not value_180._state else value_180.get()
                value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                value_183 = local_t2p_l171_a234491217_0
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183._value if not value_183._state else value_183.get()
                value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                value_186 = local_t2p_l177_6943ff4e80_19
                value_187 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_185, value_186, True)
                value_188 = local_t2p_l185_cf50a3ed13_109
                if value_188:
                    value_189 = "load"
                else:
                    value_189 = "error"
                value_190 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_182, value_187, value_189, True)
                return True
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_191 = local_t2p_l177_6943ff4e80_19
                value_192 = value_191 + 1.0
                local_t2p_l177_6943ff4e80_19 = value_192
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_1 = local_t2p_l190_f685e4f0ec_1._value if not local_t2p_l190_f685e4f0ec_1._state else local_t2p_l190_f685e4f0ec_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9, unit_afafec92a2a5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7fb63740e9 = True
    try:
        local_t2p_l191_cb775d94fb_2 = ""
        local_t2p_l192_b4c235048b_3 = 0.0
        while True:
            value_5 = local_t2p_l192_b4c235048b_3
            value_6 = local_t2p_l190_f685e4f0ec_1
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_5 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l191_cb775d94fb_2
                value_14 = local_t2p_l192_b4c235048b_3
                value_15 = value_14 == 0.0
                if value_15:
                    value_16 = ""
                else:
                    value_16 = " "
                value_17 = local_t2p_l190_f685e4f0ec_1
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l192_b4c235048b_3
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
                value_23 = fn_t2p_rt_browser_program_ts_diagnostic_798_c407be94b7(state, value_22, True)
                value_24 = value_16 + value_23
                value_25 = value_13 + value_24
                local_t2p_l191_cb775d94fb_2 = value_25
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l192_b4c235048b_3
                value_27 = value_26 + 1.0
                local_t2p_l192_b4c235048b_3 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = local_t2p_l190_f685e4f0ec_1
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32 > 0.0
        if value_33:
            value_34 = local_t2p_l191_cb775d94fb_2
            value_35 = value_34 + "\n"
            value_36 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3(state, value_35, True)
        else:
            pass
        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__fc2d3cb3f0"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56(state, local_t2p_l195_c327a541d6_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__6242ef5e56"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94"
    if not _by_value:
        local_t2p_l196_c7afb23433_0 = local_t2p_l196_c7afb23433_0._value if not local_t2p_l196_c7afb23433_0._state else local_t2p_l196_c7afb23433_0.get()
        local_t2p_l197_205f8a75d2_1 = local_t2p_l197_205f8a75d2_1._value if not local_t2p_l197_205f8a75d2_1._state else local_t2p_l197_205f8a75d2_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__d702ec1d94 = True
    try:
        value_3 = local_t2p_l196_c7afb23433_0
        value_4 = local_t2p_l197_205f8a75d2_1
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_bf518388ca(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb(state, local_t2p_l198_da5bf2b888_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__52dfc8e9cb = True
    try:
        value_2 = local_t2p_l198_da5bf2b888_0
        value_3 = fn_t2p_rt_browser_program_ts_startIndexScri_4738b63e60(state, value_2, True)
        value_4 = local_t2p_l198_da5bf2b888_0
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_4, True)
        value_6 = local_t2p_l198_da5bf2b888_0
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_6, True)
        value_8 = local_t2p_l198_da5bf2b888_0
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
        local_t2p_l201_6cec617665_2 = local_t2p_l201_6cec617665_2._value if not local_t2p_l201_6cec617665_2._state else local_t2p_l201_6cec617665_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ebc01b8932 = True
    try:
        value_4 = local_t2p_l199_7c77063e68_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = local_t2p_l200_41909c15b8_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7, True)
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_10 = local_t2p_l201_6cec617665_2
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_9, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d"
    if not _by_value:
        local_t2p_l202_29620d5fd4_0 = local_t2p_l202_29620d5fd4_0._value if not local_t2p_l202_29620d5fd4_0._state else local_t2p_l202_29620d5fd4_0.get()
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d, unit_6ae9d39a37b1, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b2bc95ee0d = True
    try:
        value_3 = local_t2p_l202_29620d5fd4_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        value_8 = local_t2p_l202_29620d5fd4_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_7, value_14, True)
        value_16 = local_t2p_l203_4e0e49947a_1
        value_17 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_15, value_16, True)
        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__725aad7534 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'URL': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289"
    if not _by_value:
        local_t2p_l206_5d7f623191_0 = local_t2p_l206_5d7f623191_0._value if not local_t2p_l206_5d7f623191_0._state else local_t2p_l206_5d7f623191_0.get()
        local_t2p_l207_f203ca8f52_1 = local_t2p_l207_f203ca8f52_1._value if not local_t2p_l207_f203ca8f52_1._state else local_t2p_l207_f203ca8f52_1.get()
        local_t2p_l208_22c452a454_2 = local_t2p_l208_22c452a454_2._value if not local_t2p_l208_22c452a454_2._state else local_t2p_l208_22c452a454_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ac2c797289 = True
    try:
        value_4 = local_t2p_l207_f203ca8f52_1
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: URL receiver missing", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l208_22c452a454_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 == 0.0
        if value_13:
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'URL': 1 argument required, but only 0 present.", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l208_22c452a454_2
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = 0.0
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_18 < 0 or value_18 >= len(value_16.cells):
            raise PortableFault(1, None)
        value_19 = value_16.cells[value_18]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19, True)
        local_t2p_l209_724b6680cc_20 = value_20
        value_22 = local_t2p_l208_22c452a454_2
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 1.0, True)
        local_t2p_l210_0f00f135c2_23 = value_23
        value_25 = local_t2p_l209_724b6680cc_20
        value_26 = local_t2p_l210_0f00f135c2_23
        value_27 = value_26.tag
        value_28 = value_27 == 0
        if value_28:
            value_29 = ""
        else:
            value_30 = local_t2p_l210_0f00f135c2_23
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_30, True)
            value_29 = value_31
        value_32 = local_t2p_l210_0f00f135c2_23
        value_33 = value_32.tag
        value_34 = value_33 != 0
        value_35 = fn_t2p_rt_browser_program_ts_resolveEndpoin_6d53e7a2ab(state, value_25, value_29, value_34, True)
        local_t2p_l211_804722c2e7_35 = value_35
        value_37 = local_t2p_l211_804722c2e7_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
        value_40 = value_39 == ""
        if value_40:
            value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'URL': Invalid URL", True)
            return value_41
        else:
            pass
        value_42 = local_t2p_l211_804722c2e7_35
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l212_c44a312e45_44 = _Cell(value_44)
        value_46 = local_t2p_l212_c44a312e45_44
        value_47 = value_46
        local_t2p_l213_82c75efeee_47 = value_47
        value_49 = local_t2p_l206_5d7f623191_0
        value_50 = local_t2p_l207_f203ca8f52_1
        if value_50.tag != 7:
            raise PortableFault(1, None)
        value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
        value_52 = local_t2p_l213_82c75efeee_47
        if not isinstance(value_49, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_49.check(state._heap, value_51, 1, "t2p: invalid weak-table handle")
        value_49.set_entry(value_51, value_52)
        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365"
    if not _by_value:
        local_t2p_l214_0cab2ba1c0_0 = local_t2p_l214_0cab2ba1c0_0._value if not local_t2p_l214_0cab2ba1c0_0._state else local_t2p_l214_0cab2ba1c0_0.get()
        local_t2p_l215_d22d0faa12_1 = local_t2p_l215_d22d0faa12_1._value if not local_t2p_l215_d22d0faa12_1._state else local_t2p_l215_d22d0faa12_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__25eb89b365 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l216_8c17a7d239_3 = _Cell(value_3)
        value_5 = local_t2p_l216_8c17a7d239_3
        value_6 = value_5
        local_t2p_l217_b4ca42f6f8_6 = value_6
        value_8 = local_t2p_l215_d22d0faa12_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l214_0cab2ba1c0_0
            value_13 = local_t2p_l215_d22d0faa12_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l217_b4ca42f6f8_6
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_16 = value_12.entries.get(id(value_14))
            if value_16 is None:
                value_17 = value_15
            else:
                value_17 = value_16[1]
            value_18 = value_17
            value_11 = value_18
        else:
            value_19 = local_t2p_l217_b4ca42f6f8_6
            value_11 = value_19
        local_t2p_l218_d0778f7314_19 = value_11
        value_21 = local_t2p_l218_d0778f7314_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_28 = local_t2p_l218_d0778f7314_19
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
        local_t2p_l220_e44eb8cb0e_1 = local_t2p_l220_e44eb8cb0e_1._value if not local_t2p_l220_e44eb8cb0e_1._state else local_t2p_l220_e44eb8cb0e_1.get()
        local_t2p_l221_d6c300ab65_2 = local_t2p_l221_d6c300ab65_2._value if not local_t2p_l221_d6c300ab65_2._state else local_t2p_l221_d6c300ab65_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__ce78dbbd5e = True
    try:
        value_5 = local_t2p_l219_02df5149c4_0
        value_6 = local_t2p_l221_d6c300ab65_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = 0.0
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        if value_10 < 0 or value_10 >= len(value_8.cells):
            raise PortableFault(1, None)
        value_11 = value_8.cells[value_10]
        value_11 = value_11._value if not value_11._state else value_11.get()
        local_t2p_l223_5ab93ccfa9_11 = value_11
        value_13 = local_t2p_l220_e44eb8cb0e_1
        value_14 = value_13 == "href"
        if value_14:
            value_16 = local_t2p_l223_5ab93ccfa9_11
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_15 = value_18
        else:
            value_19 = local_t2p_l220_e44eb8cb0e_1
            value_20 = value_19 == "origin"
            if value_20:
                value_22 = local_t2p_l223_5ab93ccfa9_11
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
                value_21 = value_24
            else:
                value_25 = local_t2p_l220_e44eb8cb0e_1
                value_26 = value_25 == "protocol"
                if value_26:
                    value_28 = local_t2p_l223_5ab93ccfa9_11
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                    value_27 = value_30
                else:
                    value_31 = local_t2p_l220_e44eb8cb0e_1
                    value_32 = value_31 == "username"
                    if value_32:
                        value_34 = local_t2p_l223_5ab93ccfa9_11
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                        value_33 = value_36
                    else:
                        value_37 = local_t2p_l220_e44eb8cb0e_1
                        value_38 = value_37 == "password"
                        if value_38:
                            value_40 = local_t2p_l223_5ab93ccfa9_11
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40._value if not value_40._state else value_40.get()
                            value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
                            value_39 = value_42
                        else:
                            value_43 = local_t2p_l220_e44eb8cb0e_1
                            value_44 = value_43 == "host"
                            if value_44:
                                value_46 = local_t2p_l223_5ab93ccfa9_11
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46._value if not value_46._state else value_46.get()
                                value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                                value_45 = value_48
                            else:
                                value_49 = local_t2p_l220_e44eb8cb0e_1
                                value_50 = value_49 == "hostname"
                                if value_50:
                                    value_52 = local_t2p_l223_5ab93ccfa9_11
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._value if not value_52._state else value_52.get()
                                    value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                                    value_51 = value_54
                                else:
                                    value_55 = local_t2p_l220_e44eb8cb0e_1
                                    value_56 = value_55 == "port"
                                    if value_56:
                                        value_58 = local_t2p_l223_5ab93ccfa9_11
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58._value if not value_58._state else value_58.get()
                                        value_60 = (value_59._fields[5].get() if value_59._addressed & (1 << 5) else value_59._fields[5])
                                        value_57 = value_60
                                    else:
                                        value_61 = local_t2p_l220_e44eb8cb0e_1
                                        value_62 = value_61 == "pathname"
                                        if value_62:
                                            value_64 = local_t2p_l223_5ab93ccfa9_11
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64._value if not value_64._state else value_64.get()
                                            value_66 = (value_65._fields[8].get() if value_65._addressed & (1 << 8) else value_65._fields[8])
                                            value_63 = value_66
                                        else:
                                            value_67 = local_t2p_l220_e44eb8cb0e_1
                                            value_68 = value_67 == "search"
                                            if value_68:
                                                value_70 = local_t2p_l223_5ab93ccfa9_11
                                                if value_70 is None:
                                                    raise PortableFault(1, None)
                                                value_71 = value_70._value if not value_70._state else value_70.get()
                                                value_72 = (value_71._fields[9].get() if value_71._addressed & (1 << 9) else value_71._fields[9])
                                                value_69 = value_72
                                            else:
                                                value_73 = local_t2p_l223_5ab93ccfa9_11
                                                if value_73 is None:
                                                    raise PortableFault(1, None)
                                                value_74 = value_73._value if not value_73._state else value_73.get()
                                                value_75 = (value_74._fields[10].get() if value_74._addressed & (1 << 10) else value_74._fields[10])
                                                value_69 = value_75
                                            value_63 = value_69
                                        value_57 = value_63
                                    value_51 = value_57
                                value_45 = value_51
                            value_39 = value_45
                        value_33 = value_39
                    value_27 = value_33
                value_21 = value_27
            value_15 = value_21
        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_15, True)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
        local_t2p_l226_6c9e9c148d_2 = local_t2p_l226_6c9e9c148d_2._value if not local_t2p_l226_6c9e9c148d_2._state else local_t2p_l226_6c9e9c148d_2.get()
        local_t2p_l227_2d4d13c241_3 = local_t2p_l227_2d4d13c241_3._value if not local_t2p_l227_2d4d13c241_3._state else local_t2p_l227_2d4d13c241_3.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14, unit_244ecdbd82c0, unit_51fda80c043a, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__6b939bbc14 = True
    try:
        value_5 = local_t2p_l224_cf6aece5de_0
        value_6 = local_t2p_l226_6c9e9c148d_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l228_6a7fb1bc94_7 = value_7
        value_9 = local_t2p_l225_a8efe57cb0_1
        value_10 = value_9 != "protocol"
        if value_10:
            value_11 = local_t2p_l225_a8efe57cb0_1
            value_12 = "t2p: URL setter not admitted for " + value_11
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l227_2d4d13c241_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_15, True)
        value_17 = value_16.encode('utf-16-le')
        def value_18(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_19 = value_18(value_17)
        local_t2p_l229_5aaa784563_19 = _Cell(value_19)
        value_21 = local_t2p_l229_5aaa784563_19
        value_22 = value_21
        local_t2p_l230_8e22a7c75d_22 = value_22
        local_t2p_l231_a364d5672e_23 = 0.0
        while True:
            value_25 = local_t2p_l231_a364d5672e_23
            value_26 = local_t2p_l230_8e22a7c75d_22
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_25 < value_30
            value_32 = value_31
            if value_31:
                value_33 = local_t2p_l230_8e22a7c75d_22
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l231_a364d5672e_23
                value_36 = value_35
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_34.cells):
                    raise PortableFault(1, None)
                value_38 = value_34.cells[value_37]
                value_38 = value_38._value if not value_38._state else value_38.get()
                value_39 = value_38 != 58.0
                value_32 = value_39
            value_40 = value_32
            if not value_40:
                break
            try:
                value_41 = local_t2p_l231_a364d5672e_23
                value_42 = value_41 + 1.0
                local_t2p_l231_a364d5672e_23 = value_42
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
        value_43 = local_t2p_l228_6a7fb1bc94_7
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = 0.0
        if math.isnan(value_45):
            value_45 = 0
        elif math.isinf(value_45):
            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
        else:
            value_45 = int(value_45)
        value_46 = int(value_45) & ((1 << 64) - 1)
        if value_46 < 0 or value_46 >= len(value_44.cells):
            raise PortableFault(1, None)
        value_47 = value_44.cells[value_46]
        value_47 = value_47._value if not value_47._state else value_47.get()
        local_t2p_l232_30d45adcf1_47 = value_47
        value_49 = local_t2p_l232_30d45adcf1_47
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
        value_52 = value_51.encode('utf-16-le')
        def value_53(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_54 = value_53(value_52)
        local_t2p_l233_e0ea624ee3_54 = _Cell(value_54)
        value_56 = local_t2p_l233_e0ea624ee3_54
        value_57 = value_56
        local_t2p_l234_99f8724dff_57 = value_57
        value_59 = local_t2p_l230_8e22a7c75d_22
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = 0.0
        if math.isnan(value_61):
            value_61 = 0
        elif math.isinf(value_61):
            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
        else:
            value_61 = int(value_61)
        value_62 = int(value_61) & ((1 << 64) - 1)
        value_63 = local_t2p_l231_a364d5672e_23
        value_64 = value_63
        if math.isnan(value_64):
            value_64 = 0
        elif math.isinf(value_64):
            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
        else:
            value_64 = int(value_64)
        value_65 = int(value_64) & ((1 << 64) - 1)
        if value_62 < 0 or value_65 < value_62 or value_65 > len(value_60.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_66 = bytearray()
        for value_67 in range(value_62, value_65):
            value_68 = value_60.cells[value_67]
            value_68 = value_68._value if not value_68._state else value_68.get()
            if not (0 <= value_68 <= 65535) or int(value_68) != value_68:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_69 = int(value_68)
            value_66.append(value_69 & 255)
            value_66.append(value_69 >> 8)
        try:
            value_70 = value_66.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_71 = local_t2p_l234_99f8724dff_57
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = local_t2p_l232_30d45adcf1_47
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
        value_76 = value_75.encode('utf-16-le')
        def value_77(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_78 = value_77(value_76)
        local_t2p_l235_26c22d455c_78 = _Cell(value_78)
        value_80 = local_t2p_l235_26c22d455c_78
        value_81 = value_80
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = len(value_82.cells)
        value_84 = int(value_83) & ((1 << 64) - 1)
        value_85 = float(value_84)
        value_86 = value_85 - 1.0
        value_87 = value_86
        if math.isnan(value_87):
            value_87 = 0
        elif math.isinf(value_87):
            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
        else:
            value_87 = int(value_87)
        value_88 = int(value_87) & ((1 << 64) - 1)
        value_89 = local_t2p_l234_99f8724dff_57
        if value_89 is None:
            raise PortableFault(1, None)
        value_90 = value_89._value if not value_89._state else value_89.get()
        value_91 = len(value_90.cells)
        value_92 = int(value_91) & ((1 << 64) - 1)
        value_93 = float(value_92)
        value_94 = value_93
        if math.isnan(value_94):
            value_94 = 0
        elif math.isinf(value_94):
            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
        else:
            value_94 = int(value_94)
        value_95 = int(value_94) & ((1 << 64) - 1)
        if value_88 < 0 or value_95 < value_88 or value_95 > len(value_72.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_96 = bytearray()
        for value_97 in range(value_88, value_95):
            value_98 = value_72.cells[value_97]
            value_98 = value_98._value if not value_98._state else value_98.get()
            if not (0 <= value_98 <= 65535) or int(value_98) != value_98:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_99 = int(value_98)
            value_96.append(value_99 & 255)
            value_96.append(value_99 >> 8)
        try:
            value_100 = value_96.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_101 = value_70 + value_100
        value_102 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_101, True, True)
        local_t2p_l236_fe30b3e5b5_102 = value_102
        value_104 = local_t2p_l236_fe30b3e5b5_102
        if value_104 is None:
            raise PortableFault(1, None)
        value_105 = value_104._value if not value_104._state else value_104.get()
        value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
        value_107 = value_106
        if value_106:
            value_108 = local_t2p_l236_fe30b3e5b5_102
            if value_108 is None:
                raise PortableFault(1, None)
            value_109 = value_108._value if not value_108._state else value_108.get()
            value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
            value_111 = value_110 != ""
            value_107 = value_111
        if value_107:
            value_112 = None
            try:
                value_114 = local_t2p_l228_6a7fb1bc94_7
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_113 = value_115
            except PortableFault as value_116:
                value_112 = value_116
                value_113 = None
            value_117 = 0.0
            if math.isnan(value_117):
                value_117 = 0
            elif math.isinf(value_117):
                value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
            else:
                value_117 = int(value_117)
            value_118 = int(value_117) & ((1 << 64) - 1)
            value_119 = local_t2p_l236_fe30b3e5b5_102
            if value_112 is not None:
                raise value_112
            if value_118 < 0 or value_118 >= len(value_113.cells):
                raise PortableFault(1, None)
            value_113.cells[value_118].value = value_119
        else:
            pass
        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_120
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
        local_t2p_l238_82cc8a8f4f_1 = local_t2p_l238_82cc8a8f4f_1._value if not local_t2p_l238_82cc8a8f4f_1._state else local_t2p_l238_82cc8a8f4f_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__3c8714bc0f = True
    try:
        value_4 = local_t2p_l237_c486ecb3d7_0
        value_5 = local_t2p_l238_82cc8a8f4f_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = 0.0
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_7.cells):
            raise PortableFault(1, None)
        value_10 = value_7.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4"
    if not _by_value:
        local_t2p_l240_b2de68daa3_0 = local_t2p_l240_b2de68daa3_0._value if not local_t2p_l240_b2de68daa3_0._state else local_t2p_l240_b2de68daa3_0.get()
        local_t2p_l241_ea025e53d8_1 = local_t2p_l241_ea025e53d8_1._value if not local_t2p_l241_ea025e53d8_1._state else local_t2p_l241_ea025e53d8_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9fdaf22cf4 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l242_b6edf2537f_3 = _Cell(value_3)
        value_5 = local_t2p_l242_b6edf2537f_3
        value_6 = value_5
        local_t2p_l243_ca8ea9adc4_6 = value_6
        value_8 = local_t2p_l241_ea025e53d8_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l240_b2de68daa3_0
            value_13 = local_t2p_l241_ea025e53d8_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l243_ca8ea9adc4_6
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_16 = value_12.entries.get(id(value_14))
            if value_16 is None:
                value_17 = value_15
            else:
                value_17 = value_16[1]
            value_18 = value_17
            value_11 = value_18
        else:
            value_19 = local_t2p_l243_ca8ea9adc4_6
            value_11 = value_19
        local_t2p_l244_a1c0e986e2_19 = value_11
        value_21 = local_t2p_l244_a1c0e986e2_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_28 = local_t2p_l244_a1c0e986e2_19
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = 0.0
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
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__71b4ed4f05 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'WebSocket': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, local_t2p_l251_ee109d0e5e_4, local_t2p_l252_8ef0626be3_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9"
    if not _by_value:
        local_t2p_l247_8ba40fafca_0 = local_t2p_l247_8ba40fafca_0._value if not local_t2p_l247_8ba40fafca_0._state else local_t2p_l247_8ba40fafca_0.get()
        local_t2p_l248_babe08786a_1 = local_t2p_l248_babe08786a_1._value if not local_t2p_l248_babe08786a_1._state else local_t2p_l248_babe08786a_1.get()
        local_t2p_l249_fdaedc4341_2 = local_t2p_l249_fdaedc4341_2._value if not local_t2p_l249_fdaedc4341_2._state else local_t2p_l249_fdaedc4341_2.get()
        local_t2p_l250_56655f14ae_3 = local_t2p_l250_56655f14ae_3._value if not local_t2p_l250_56655f14ae_3._state else local_t2p_l250_56655f14ae_3.get()
        local_t2p_l251_ee109d0e5e_4 = local_t2p_l251_ee109d0e5e_4._value if not local_t2p_l251_ee109d0e5e_4._state else local_t2p_l251_ee109d0e5e_4.get()
        local_t2p_l252_8ef0626be3_5 = local_t2p_l252_8ef0626be3_5._value if not local_t2p_l252_8ef0626be3_5._state else local_t2p_l252_8ef0626be3_5.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9, unit_244ecdbd82c0, unit_51fda80c043a, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9:
        from pcc_node_runtime.runtime.units.runtime_source import node_http_location_984addf571 as unit_244ecdbd82c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__507a77dcb9 = True
    try:
        value_7 = local_t2p_l251_ee109d0e5e_4
        value_8 = value_7.tag
        value_9 = value_8 != 7
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing WebSocket receiver", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l252_8ef0626be3_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 != 1.0
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: WebSocket requires the selected single URL argument", True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l252_8ef0626be3_5
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = 0.0
        if math.isnan(value_20):
            value_20 = 0
        elif math.isinf(value_20):
            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
        else:
            value_20 = int(value_20)
        value_21 = int(value_20) & ((1 << 64) - 1)
        if value_21 < 0 or value_21 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_22 = value_19.cells[value_21]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22, True)
        value_24 = unit_244ecdbd82c0.fn_t2p_rt_node_http_location_ts_nodeWebLoca_d70aabc1d0(state, value_23, True, True)
        local_t2p_l253_976a7ba71d_24 = value_24
        value_26 = local_t2p_l253_976a7ba71d_24
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
        value_29 = value_28 != "wss:"
        value_30 = value_29
        if not value_29:
            value_31 = local_t2p_l253_976a7ba71d_24
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
            value_34 = value_33 != "workspace.invalid"
            value_30 = value_34
        value_35 = value_30
        if not value_30:
            value_36 = local_t2p_l253_976a7ba71d_24
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
            value_39 = value_38 != ""
            value_35 = value_39
        value_40 = value_35
        if not value_35:
            value_41 = local_t2p_l253_976a7ba71d_24
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[10].get() if value_42._addressed & (1 << 10) else value_42._fields[10])
            value_44 = value_43 != ""
            value_40 = value_44
        value_45 = value_40
        if not value_40:
            value_46 = local_t2p_l253_976a7ba71d_24
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
            value_49 = value_48 != ""
            value_45 = value_49
        value_50 = value_45
        if not value_45:
            value_51 = local_t2p_l253_976a7ba71d_24
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[7].get() if value_52._addressed & (1 << 7) else value_52._fields[7])
            value_54 = value_53 != ""
            value_50 = value_54
        if value_50:
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: WebSocket outside the offline document policy needs a real transport", True)
            return value_55
        else:
            pass
        value_56 = local_t2p_l253_976a7ba71d_24
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[9].get() if value_57._addressed & (1 << 9) else value_57._fields[9])
        value_59 = value_58 != ""
        if value_59:
            value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: selected desktop stream requires a plain path", True)
            return value_60
        else:
            pass
        value_61 = local_t2p_l249_fdaedc4341_2
        value_62 = local_t2p_l249_fdaedc4341_2
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = value_63 + 1.0
        if value_61 is None:
            raise PortableFault(1, None)
        value_61._value = value_64
        value_61._state = 0
        value_65 = local_t2p_l251_ee109d0e5e_4
        value_66 = local_t2p_l249_fdaedc4341_2
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = local_t2p_l253_976a7ba71d_24
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[8].get() if value_69._addressed & (1 << 8) else value_69._fields[8])
        value_71 = local_t2p_l253_976a7ba71d_24
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = (value_72._fields[11].get() if value_72._addressed & (1 << 11) else value_72._fields[11])
        value_74 = Type_t2p_rt_browser_program_ts_DocumentSocket_4872ba8f11(value_65, 0.0, value_67, value_70, value_73, False)
        local_t2p_l254_9eb1c5a67d_74 = _Cell(value_74)
        value_76 = local_t2p_l254_9eb1c5a67d_74
        value_77 = value_76
        local_t2p_l255_f3b5395029_77 = value_77
        value_79 = local_t2p_l255_f3b5395029_77
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_80], 1)
        local_t2p_l256_f6bd75e590_81 = _Cell(value_81)
        value_83 = local_t2p_l256_f6bd75e590_81
        value_84 = value_83
        local_t2p_l257_5f50f1db47_84 = value_84
        value_86 = local_t2p_l250_56655f14ae_3
        value_87 = local_t2p_l251_ee109d0e5e_4
        if value_87.tag != 7:
            raise PortableFault(1, None)
        value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
        value_89 = local_t2p_l257_5f50f1db47_84
        if not isinstance(value_86, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_86.check(state._heap, value_88, 1, "t2p: invalid weak-table handle")
        value_86.set_entry(value_88, value_89)
        value_90 = None
        try:
            value_92 = local_t2p_l251_ee109d0e5e_4
            if value_92.tag != 7:
                raise PortableFault(1, None)
            value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_91 = value_94
        except PortableFault as value_95:
            value_90 = value_95
            value_91 = None
        if value_90 is not None:
            raise value_90
        value_91._cell(10).value = True
        value_96 = local_t2p_l251_ee109d0e5e_4
        if value_96.tag != 7:
            raise PortableFault(1, None)
        value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
        value_98 = local_t2p_l253_976a7ba71d_24
        if value_98 is None:
            raise PortableFault(1, None)
        value_99 = value_98._value if not value_98._state else value_98.get()
        value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_100, True)
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_97, "url", value_101, True, False, False, True)
        value_103 = local_t2p_l247_8ba40fafca_0
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
        value_106 = local_t2p_l251_ee109d0e5e_4
        value_107 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_105, value_106, True)
        value_108 = local_t2p_l248_babe08786a_1
        if value_108 is None:
            raise PortableFault(1, None)
        value_109 = value_108._value if not value_108._state else value_108.get()
        value_110 = local_t2p_l255_f3b5395029_77
        value_111 = value_109.capacity
        try:
            value_109.cells.append(_Cell(value_110))
            value_112 = len(value_109.cells)
            value_109.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
            if value_109.capacity != value_111:
                value_109.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_113
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__e7ea03f09e = True
    try:
        value_4 = local_t2p_l258_e93f55970c_0
        value_5 = local_t2p_l259_a965fa378c_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
        local_t2p_l262_1a84a42345_1 = local_t2p_l262_1a84a42345_1._value if not local_t2p_l262_1a84a42345_1._state else local_t2p_l262_1a84a42345_1.get()
        local_t2p_l263_8a9df07565_2 = local_t2p_l263_8a9df07565_2._value if not local_t2p_l263_8a9df07565_2._state else local_t2p_l263_8a9df07565_2.get()
        local_t2p_l264_f5e4a8caf5_3 = local_t2p_l264_f5e4a8caf5_3._value if not local_t2p_l264_f5e4a8caf5_3._state else local_t2p_l264_f5e4a8caf5_3.get()
        local_t2p_l265_b22032509d_4 = local_t2p_l265_b22032509d_4._value if not local_t2p_l265_b22032509d_4._state else local_t2p_l265_b22032509d_4.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__efa4b38ed2 = True
    try:
        value_6 = local_t2p_l263_8a9df07565_2
        value_7 = local_t2p_l264_f5e4a8caf5_3
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7)
        local_t2p_l266_fee92970db_8 = value_8
        value_10 = local_t2p_l266_fee92970db_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = value_12 == 0.0
        if value_13:
            value_14 = local_t2p_l261_2cf8e99793_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_16, "InvalidStateError", "WebSocket is still connecting.", True)
            raise _Thrown("_exception_e18b50ad06c684", value_17, True)
        else:
            pass
        value_18 = local_t2p_l266_fee92970db_8
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = value_20 != 1.0
        if value_21:
            value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_22)
        else:
            pass
        value_23 = local_t2p_l265_b22032509d_4
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        local_t2p_l267_652bd99482_24 = value_24
        value_26 = local_t2p_l267_652bd99482_24
        value_27 = value_26.tag
        value_28 = value_27 != 4
        if value_28:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop socket requires a text message", True)
            raise _Return(value_29)
        else:
            pass
        value_30 = local_t2p_l262_1a84a42345_1
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = 0.0
        if math.isnan(value_32):
            value_32 = 0
        elif math.isinf(value_32):
            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
        else:
            value_32 = int(value_32)
        value_33 = int(value_32) & ((1 << 64) - 1)
        if value_33 < 0 or value_33 >= len(value_31.cells):
            raise PortableFault(1, None)
        value_34 = value_31.cells[value_33]
        value_34 = value_34._value if not value_34._state else value_34.get()
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
        value_37 = local_t2p_l266_fee92970db_8
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
        value_40 = local_t2p_l267_652bd99482_24
        if value_40.tag != 4:
            raise PortableFault(1, None)
        value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
        if value_36 is None:
            raise PortableFault(1, None)
        value_42 = value_36.invoke(3.0, value_39, "", value_41)
        local_t2p_l268_7121389634_42 = value_42
        value_44 = local_t2p_l268_7121389634_42
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
        value_47 = value_46 != 1.0
        if value_47:
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop socket send failed", True)
            raise _Return(value_48)
        else:
            pass
        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_49)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e"
    if not _by_value:
        local_t2p_l269_2fffba3d24_0 = local_t2p_l269_2fffba3d24_0._value if not local_t2p_l269_2fffba3d24_0._state else local_t2p_l269_2fffba3d24_0.get()
        local_t2p_l270_e75ef8568a_1 = local_t2p_l270_e75ef8568a_1._value if not local_t2p_l270_e75ef8568a_1._state else local_t2p_l270_e75ef8568a_1.get()
        local_t2p_l271_bf8de92c10_2 = local_t2p_l271_bf8de92c10_2._value if not local_t2p_l271_bf8de92c10_2._state else local_t2p_l271_bf8de92c10_2.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__068cd3873e = True
    try:
        value_4 = local_t2p_l269_2fffba3d24_0
        value_5 = local_t2p_l270_e75ef8568a_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        local_t2p_l272_de3e04135b_6 = value_6
        value_8 = local_t2p_l271_bf8de92c10_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 != 0.0
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: WebSocket close code and reason need validation", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l272_de3e04135b_6
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17 < 2.0
        if value_18:
            value_19 = None
            try:
                value_21 = local_t2p_l272_de3e04135b_6
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_20 = value_22
            except PortableFault as value_23:
                value_19 = value_23
                value_20 = None
            if value_19 is not None:
                raise value_19
            value_20._cell(1).value = 2.0
        else:
            pass
        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, local_t2p_l275_13f950b6f8_2, local_t2p_l276_55f02fefb6_3, local_t2p_l277_0aa4415d08_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c"
    if not _by_value:
        local_t2p_l273_599ca134c8_0 = local_t2p_l273_599ca134c8_0._value if not local_t2p_l273_599ca134c8_0._state else local_t2p_l273_599ca134c8_0.get()
        local_t2p_l277_0aa4415d08_4 = local_t2p_l277_0aa4415d08_4._value if not local_t2p_l277_0aa4415d08_4._state else local_t2p_l277_0aa4415d08_4.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__8d2d0cfa0c = True
    try:
        value_6 = local_t2p_l273_599ca134c8_0
        value_7 = local_t2p_l277_0aa4415d08_4
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_8, True)
        value_10 = local_t2p_l277_0aa4415d08_4
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = fn_t2p_rt_browser_program_ts_documentPost_2_aad36ebc13(state, value_6, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
        local_t2p_l279_6d31a1df08_1 = local_t2p_l279_6d31a1df08_1._value if not local_t2p_l279_6d31a1df08_1._state else local_t2p_l279_6d31a1df08_1.get()
        local_t2p_l280_ccb2842d97_2 = local_t2p_l280_ccb2842d97_2._value if not local_t2p_l280_ccb2842d97_2._state else local_t2p_l280_ccb2842d97_2.get()
        local_t2p_l281_864fd093f5_3 = local_t2p_l281_864fd093f5_3._value if not local_t2p_l281_864fd093f5_3._state else local_t2p_l281_864fd093f5_3.get()
        local_t2p_l282_eccd916f33_4 = local_t2p_l282_eccd916f33_4._value if not local_t2p_l282_eccd916f33_4._state else local_t2p_l282_eccd916f33_4.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75, unit_6ae9d39a37b1, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5, unit_de618a50001c, unit_e90ebee151f7, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__9a2dac5d75 = True
    try:
        value_6 = local_t2p_l280_ccb2842d97_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = value_7 == "message"
        if value_8:
            value_9 = local_t2p_l282_eccd916f33_4
            value_10 = local_t2p_l278_ed361bf816_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
            value_13 = local_t2p_l281_864fd093f5_3
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14, True)
            value_16 = local_t2p_l279_6d31a1df08_1
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
            value_19 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, value_12, value_15, value_18, True)
            value_20 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_9, value_19, True)
        else:
            value_21 = local_t2p_l280_ccb2842d97_2
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = value_22 == "open"
            if value_23:
                value_24 = local_t2p_l282_eccd916f33_4
                value_25 = local_t2p_l278_ed361bf816_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                value_28 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_27, "Event", "open", False, False, False, True, True)
                value_29 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_24, value_28, True)
            else:
                value_30 = local_t2p_l280_ccb2842d97_2
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = value_31 == "error"
                if value_32:
                    value_33 = local_t2p_l282_eccd916f33_4
                    value_34 = local_t2p_l278_ed361bf816_0
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                    value_37 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_36, "Event", "error", False, False, False, True, True)
                    value_38 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_33, value_37, True)
                else:
                    pass
                value_39 = local_t2p_l278_ed361bf816_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[13].get() if value_40._addressed & (1 << 13) else value_40._fields[13])
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
                if value_43:
                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    return value_44
                else:
                    pass
                value_45 = local_t2p_l278_ed361bf816_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                value_48 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_47, "Event", "close", False, False, False, True, True)
                local_t2p_l283_a60f7df81f_48 = value_48
                value_50 = local_t2p_l283_a60f7df81f_48
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                value_53 = value_52.tag
                value_54 = value_53 == 7
                if value_54:
                    value_55 = local_t2p_l283_a60f7df81f_48
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                    if value_57.tag != 7:
                        raise PortableFault(1, None)
                    value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
                    value_59 = local_t2p_l280_ccb2842d97_2
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = value_60 == "close"
                    if value_61:
                        value_62 = 1000.0
                    else:
                        value_62 = 1006.0
                    value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_62, True)
                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_58, "code", value_63, True, False, False, True)
                    value_65 = local_t2p_l283_a60f7df81f_48
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[3].get() if value_66._addressed & (1 << 3) else value_66._fields[3])
                    if value_67.tag != 7:
                        raise PortableFault(1, None)
                    value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
                    value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_68, "reason", value_69, True, False, False, True)
                    value_71 = local_t2p_l283_a60f7df81f_48
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                    if value_73.tag != 7:
                        raise PortableFault(1, None)
                    value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
                    value_75 = local_t2p_l280_ccb2842d97_2
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = value_76 == "close"
                    value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_77, True)
                    value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_74, "wasClean", value_78, True, False, False, True)
                else:
                    pass
                value_80 = local_t2p_l282_eccd916f33_4
                value_81 = local_t2p_l283_a60f7df81f_48
                value_82 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_80, value_81, True)
        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d, unit_232313f05355, unit_59e5b5f655e4, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_fetch_24d56abf56 as unit_59e5b5f655e4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__2e75f0403d = True
    try:
        value_3 = local_t2p_l285_2425caa580_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = value_5.tag
        value_7 = value_6 == 7
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l285_2425caa580_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "aborted", True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
            value_8 = value_13
        if value_8:
            value_14 = local_t2p_l285_2425caa580_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_20 = local_t2p_l285_2425caa580_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "reason", True)
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l286_8dc26dbca8_25 = _Cell(value_25)
            value_27 = local_t2p_l286_8dc26dbca8_25
            value_28 = value_27
            value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_18, value_19, value_28, True)
            return value_29
        else:
            pass
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l287_01dde00aec_30 = value_30
        value_32 = local_t2p_l284_dfa7d30a39_0
        value_33 = fn_t2p_rt_browser_program_ts_transports_175_7518afdddd(state, value_32, True)
        local_t2p_l288_8122bdc4d3_33 = value_33
        local_t2p_l289_4cb4af9464_34 = 404.0
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        local_t2p_l290_3751000242_36 = _Cell(value_36)
        value_38 = local_t2p_l288_8122bdc4d3_33
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = len(value_39.cells)
        value_41 = int(value_40) & ((1 << 64) - 1)
        value_42 = float(value_41)
        value_43 = value_42 != 0.0
        if value_43:
            value_44 = local_t2p_l288_8122bdc4d3_33
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = 0.0
            if math.isnan(value_46):
                value_46 = 0
            elif math.isinf(value_46):
                value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
            else:
                value_46 = int(value_46)
            value_47 = int(value_46) & ((1 << 64) - 1)
            if value_47 < 0 or value_47 >= len(value_45.cells):
                raise PortableFault(1, None)
            value_48 = value_45.cells[value_47]
            value_48 = value_48._value if not value_48._state else value_48.get()
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
            value_51 = local_t2p_l285_2425caa580_1
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
            value_54 = local_t2p_l285_2425caa580_1
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
            if value_50 is None:
                raise PortableFault(1, None)
            value_57 = value_50.invoke(1.0, 0.0, value_53, value_56)
            local_t2p_l291_5809a249c8_57 = value_57
            value_59 = local_t2p_l291_5809a249c8_57
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
            value_62 = value_61 < 200.0
            value_63 = value_62
            if not value_62:
                value_64 = local_t2p_l291_5809a249c8_57
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                value_67 = value_66 > 599.0
                value_63 = value_67
            if value_63:
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop HTTP status required", True)
                return value_68
            else:
                pass
            value_69 = local_t2p_l291_5809a249c8_57
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
            local_t2p_l289_4cb4af9464_34 = value_71
            value_72 = local_t2p_l289_4cb4af9464_34
            value_73 = value_72 != 204.0
            value_74 = value_73
            if value_73:
                value_75 = local_t2p_l289_4cb4af9464_34
                value_76 = value_75 != 205.0
                value_74 = value_76
            value_77 = value_74
            if value_74:
                value_78 = local_t2p_l289_4cb4af9464_34
                value_79 = value_78 != 304.0
                value_77 = value_79
            if value_77:
                value_80 = local_t2p_l291_5809a249c8_57
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_82, True)
                local_t2p_l290_3751000242_36._value = value_83
                local_t2p_l290_3751000242_36._state = 0
            else:
                pass
            value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l292_88a9b18506_84 = value_84
            value_86 = local_t2p_l292_88a9b18506_84
            value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "application/json", True)
            value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "content-type", value_87, True)
            value_89 = local_t2p_l287_01dde00aec_30
            value_90 = local_t2p_l292_88a9b18506_84
            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "headers", value_90, True)
        else:
            pass
        value_92 = local_t2p_l287_01dde00aec_30
        value_93 = local_t2p_l289_4cb4af9464_34
        value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_93, True)
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_92, "status", value_94, True)
        value_96 = unit_59e5b5f655e4.fn_t2p_rt_node_fetch_ts_jsNodeFetchBinding__0234065633(state, "Response", True)
        value_97 = local_t2p_l290_3751000242_36._value if not local_t2p_l290_3751000242_36._state else local_t2p_l290_3751000242_36.get()
        value_98 = _Cell(value_97)
        value_99 = local_t2p_l287_01dde00aec_30
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_98, value_100], 2)
        local_t2p_l293_f687b2b006_101 = _Cell(value_101)
        value_103 = local_t2p_l293_f687b2b006_101
        value_104 = value_103
        value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_96, value_104, True)
        local_t2p_l294_45012bf809_105 = value_105
        value_107 = local_t2p_l285_2425caa580_1
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_113 = local_t2p_l294_45012bf809_105
        value_114 = _Cell(value_113)
        value_115 = _Vector([value_114], 1)
        local_t2p_l295_2000fa4f39_115 = _Cell(value_115)
        value_117 = local_t2p_l295_2000fa4f39_115
        value_118 = value_117
        value_119 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_111, value_112, value_118, True)
        return value_119
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_authorSheets_3_15cfa32e88(state):
    "Generated function: fn_t2p_rt_browser_program_ts_authorSheets_3_15cfa32e88"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_indexScripts_4_b3b854a25b(state):
    "Generated function: fn_t2p_rt_browser_program_ts_indexScripts_4_b3b854a25b"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_scriptResource_60c9b931e9(state):
    "Generated function: fn_t2p_rt_browser_program_ts_scriptResource_60c9b931e9"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_channels_17458_363357a90e(state):
    "Generated function: fn_t2p_rt_browser_program_ts_channels_17458_363357a90e"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_documentSocket_908dd102fa(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentSocket_908dd102fa"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_program_ts_documentReques_a04352f922(state):
    "Generated function: fn_t2p_rt_browser_program_ts_documentReques_a04352f922"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
