# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_paths_ts_JsMainPath_772ffcc551(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f70617468735f7473_s4a734d61696e50617468735f363332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_URL_e7a241deba(self):
        return self._cell(0)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(1)

    @property
    def _slot_extname_2427603ace(self):
        return self._cell(2)

    @property
    def _slot_sep_c19588ee9c(self):
        return self._cell(3)

    @property
    def _slot_fileURLToPath_4e38778ed4(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8 = False
def fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8, unit_7826a0d3be84, unit_978244ecfe9e, unit_afafec92a2a5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8 = True
    try:
        local_t2p_l1_135d58562b_1 = ""
        local_t2p_l2_2f5406a576_2 = False
        value_4 = local_t2p_l0_f2d30b3280_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 - 1.0
        local_t2p_l3_4724bf89c3_9 = value_9
        while True:
            value_11 = local_t2p_l3_4724bf89c3_9
            value_12 = value_11 >= 0.0
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l2_2f5406a576_2
                value_15 = not (value_14)
                value_13 = value_15
            value_16 = value_13
            if not value_16:
                break
            try:
                value_17 = local_t2p_l0_f2d30b3280_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l3_4724bf89c3_9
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
                local_t2p_l4_683efe3e44_22 = value_22
                value_24 = local_t2p_l4_683efe3e44_22
                value_25 = value_24.tag
                value_26 = value_25 != 4
                if value_26:
                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: path.resolve needs its non-string argument diagnostic", True)
                    return value_27
                else:
                    pass
                value_28 = local_t2p_l4_683efe3e44_22
                if value_28.tag != 4:
                    raise PortableFault(1, None)
                value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                value_30 = value_29.encode('utf-16-le')
                def value_31(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_32 = value_31(value_30)
                local_t2p_l5_b0cb50bf84_32 = _Cell(value_32)
                value_34 = local_t2p_l5_b0cb50bf84_32
                value_35 = value_34
                local_t2p_l6_67104717c4_35 = value_35
                value_37 = local_t2p_l6_67104717c4_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = len(value_38.cells)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = float(value_40)
                value_42 = value_41 > 0.0
                if value_42:
                    value_43 = local_t2p_l4_683efe3e44_22
                    if value_43.tag != 4:
                        raise PortableFault(1, None)
                    value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
                    value_45 = value_44 + "/"
                    value_46 = local_t2p_l1_135d58562b_1
                    value_47 = value_45 + value_46
                    local_t2p_l1_135d58562b_1 = value_47
                    value_48 = local_t2p_l6_67104717c4_35
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = 0.0
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    if value_51 < 0 or value_51 >= len(value_49.cells):
                        raise PortableFault(1, None)
                    value_52 = value_49.cells[value_51]
                    value_52 = value_52._value if not value_52._state else value_52.get()
                    value_53 = value_52 == 47.0
                    local_t2p_l2_2f5406a576_2 = value_53
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l3_4724bf89c3_9
                value_55 = value_54 - 1.0
                local_t2p_l3_4724bf89c3_9 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = local_t2p_l2_2f5406a576_2
        value_57 = not (value_56)
        if value_57:
            value_58 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311(state)
            value_59 = value_58 + "/"
            value_60 = local_t2p_l1_135d58562b_1
            value_61 = value_59 + value_60
            local_t2p_l1_135d58562b_1 = value_61
        else:
            pass
        value_62 = local_t2p_l1_135d58562b_1
        value_63 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, value_62, True)
        value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_63, True)
        return value_64
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36 = False
def fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36(state, local_t2p_l7_cf2c831fd4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36, unit_7826a0d3be84, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_7826a0d3be84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36 = True
    try:
        value_2 = local_t2p_l7_cf2c831fd4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        value_7 = value_6 == 0.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l7_cf2c831fd4_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = 0.0
            if math.isnan(value_11):
                value_11 = 0
            elif math.isinf(value_11):
                value_11 = ((1 << 64) - 1) if value_11 > 0 else 0
            else:
                value_11 = int(value_11)
            value_12 = int(value_11) & ((1 << 64) - 1)
            if value_12 < 0 or value_12 >= len(value_10.cells):
                raise PortableFault(1, None)
            value_13 = value_10.cells[value_12]
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = value_13.tag
            value_15 = value_14 != 4
            value_8 = value_15
        if value_8:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: path.extname needs its non-string argument diagnostic", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l7_cf2c831fd4_0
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
        local_t2p_l8_73d7c64049_21 = value_21
        value_23 = local_t2p_l8_73d7c64049_21
        value_24 = value_23.tag
        value_25 = value_24 != 4
        if value_25:
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: path.extname requires string input", True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l8_73d7c64049_21
        if value_27.tag != 4:
            raise PortableFault(1, None)
        value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
        value_29 = unit_7826a0d3be84.fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, value_28, True)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_29, True)
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a = False
def fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a(state):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a"
    global _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a, unit_14928ca5c28c, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f352d4d30781, unit_fbb541fdc8bd
    if not _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        from pcc_node_runtime.runtime.units.runtime_source import node_file_url_f0a24508f8 as unit_fbb541fdc8bd
        _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_7222afcc4a = True
    try:
        value_1 = unit_fbb541fdc8bd.fn_t2p_rt_node_file_url_ts_jsNodeURLCreate__680f00d624(state)
        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "/", True)
        value_5 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, "fileURLToPath", True)
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        value_8 = unit_fbb541fdc8bd.fn_t2p_rt_node_file_url_ts_jsNodeFileURLToP_af35b94628(state, value_7, True)
        value_9 = Type_t2p_rt_electron_main_paths_ts_JsMainPath_772ffcc551(value_1, value_2, value_3, value_4, value_8)
        local_t2p_l9_48b1474cb7_9 = _Cell(value_9)
        value_11 = local_t2p_l9_48b1474cb7_9
        value_12 = value_11
        local_t2p_l10_bfb1783f2d_12 = value_12
        value_14 = None
        try:
            value_16 = local_t2p_l10_bfb1783f2d_12
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_17
        except PortableFault as value_18:
            value_14 = value_18
            value_15 = None
        def value_19():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_19()
            return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e), (state, ))
        value_20 = value_19()
        value_21 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, "Path.posix.resolve", value_20, True)
        if value_14 is not None:
            raise value_14
        value_15._cell(1).value = value_21
        value_22 = None
        try:
            value_24 = local_t2p_l10_bfb1783f2d_12
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_23 = value_25
        except PortableFault as value_26:
            value_22 = value_26
            value_23 = None
        def value_27():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_27()
            return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421), (state, ))
        value_28 = value_27()
        value_29 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, "Path.posix.extname", value_28, True)
        if value_22 is not None:
            raise value_22
        value_23._cell(2).value = value_29
        value_30 = local_t2p_l10_bfb1783f2d_12
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_f4ec7e398e"
    if not _by_value:
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
    try:
        value_5 = local_t2p_l14_1e0578a88a_3
        value_6 = fn_t2p_rt_electron_main_paths_ts_posixResol_e218546ea8(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_a0bfd5d421"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
    try:
        value_5 = local_t2p_l18_8601e4b9fd_3
        value_6 = fn_t2p_rt_electron_main_paths_ts_mainExtnam_97aee9be36(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
