# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_shell_ts_JsShellHost_588_fcbc2d7062(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7368656c6c5f7473_s4a735368656c6c486f73745f353838"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_showItemInFolder_bba44d6876(self):
        return self._cell(0)

    @property
    def _slot_openExternal_9fc1e91154(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7368656c6c5f7473_s5368656c6c4c656173655f373532"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_live_247610f4de(self):
        return self._cell(0)

class Type_t2p_rt_electron_shell_ts_JsElectronShell_41080c8b77(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7368656c6c5f7473_s4a73456c656374726f6e5368656c6c5f373935"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

    @property
    def _slot_lease_b544a7686d(self):
        return self._cell(3)

def fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state):
    "Generated function: fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012"
    try:
        def value_1():
            def invoke(argument0):
                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1, argument2):
                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82), (state, ))
        value_6 = value_5()
        value_7 = Type_t2p_rt_electron_shell_ts_JsShellHost_588_fcbc2d7062(value_2, value_4, value_6)
        local_t2p_l0_f2d30b3280_7 = _Cell(value_7)
        value_9 = local_t2p_l0_f2d30b3280_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, local_t2p_l1_135d58562b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    _leaf_result = None
    value_2 = local_t2p_l1_135d58562b_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l1_135d58562b_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, local_t2p_l2_2f5406a576_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    _leaf_result = None
    value_2 = local_t2p_l2_2f5406a576_0
    value_3 = value_2 >= 65.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l2_2f5406a576_0
        value_6 = value_5 <= 90.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l2_2f5406a576_0
        value_9 = value_8 >= 97.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l2_2f5406a576_0
            value_12 = value_11 <= 122.0
            value_10 = value_12
        value_7 = value_10
    _leaf_result = value_7
    return _leaf_result

def fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        value_3 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_2, True)
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l3_4724bf89c3_0
            value_6 = value_5 >= 65.0
            value_7 = value_6
            if value_6:
                value_8 = local_t2p_l3_4724bf89c3_0
                value_9 = value_8 <= 70.0
                value_7 = value_9
            value_4 = value_7
        value_10 = value_4
        if not value_4:
            value_11 = local_t2p_l3_4724bf89c3_0
            value_12 = value_11 >= 97.0
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l3_4724bf89c3_0
                value_15 = value_14 <= 102.0
                value_13 = value_15
            value_10 = value_13
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67 = False
def fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67"
    global _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: shell.openExternal needs a wider Chromium GURL and native URL profile", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, local_t2p_l4_683efe3e44_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    try:
        value_2 = local_t2p_l4_683efe3e44_0
        value_3 = value_2 < 10.0
        if value_3:
            value_5 = local_t2p_l4_683efe3e44_0
            value_6 = 48.0 + value_5
            value_4 = value_6
        else:
            value_7 = local_t2p_l4_683efe3e44_0
            value_8 = 55.0 + value_7
            value_4 = value_8
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l8_73d7c64049_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
        local_t2p_l8_73d7c64049_3 = local_t2p_l8_73d7c64049_3._value if not local_t2p_l8_73d7c64049_3._state else local_t2p_l8_73d7c64049_3.get()
    try:
        value_5 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_5 = _Cell(value_5)
        value_7 = local_t2p_l9_48b1474cb7_5
        value_8 = value_7
        local_t2p_l10_bfb1783f2d_8 = value_8
        value_10 = local_t2p_l6_67104717c4_1
        local_t2p_l11_3de17e38ad_10 = value_10
        while True:
            value_12 = local_t2p_l11_3de17e38ad_10
            value_13 = local_t2p_l7_cf2c831fd4_2
            value_14 = value_12 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l5_b0cb50bf84_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l11_3de17e38ad_10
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
                local_t2p_l12_ce5cecb714_21 = value_21
                value_23 = local_t2p_l12_ce5cecb714_21
                value_24 = value_23 == 37.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l11_3de17e38ad_10
                    value_27 = value_26 + 2.0
                    value_28 = local_t2p_l7_cf2c831fd4_2
                    value_29 = value_27 < value_28
                    value_25 = value_29
                value_30 = value_25
                if value_25:
                    value_31 = local_t2p_l5_b0cb50bf84_0
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l11_3de17e38ad_10
                    value_34 = value_33 + 1.0
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_37 = value_32.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    value_38 = fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, value_37, True)
                    value_30 = value_38
                value_39 = value_30
                if value_30:
                    value_40 = local_t2p_l5_b0cb50bf84_0
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l11_3de17e38ad_10
                    value_43 = value_42 + 2.0
                    value_44 = value_43
                    if math.isnan(value_44):
                        value_44 = 0
                    elif math.isinf(value_44):
                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                    else:
                        value_44 = int(value_44)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    if value_45 < 0 or value_45 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_46 = value_41.cells[value_45]
                    value_46 = value_46._value if not value_46._state else value_46.get()
                    value_47 = fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, value_46, True)
                    value_39 = value_47
                if value_39:
                    value_48 = local_t2p_l10_bfb1783f2d_8
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = local_t2p_l12_ce5cecb714_21
                    value_51 = value_49.capacity
                    try:
                        value_49.cells.append(_Cell(value_50))
                        value_52 = len(value_49.cells)
                        value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                        if value_49.capacity != value_51:
                            value_49.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_53 = local_t2p_l10_bfb1783f2d_8
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l5_b0cb50bf84_0
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = local_t2p_l11_3de17e38ad_10
                    value_58 = value_57 + 1.0
                    value_59 = value_58
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_61 = value_56.cells[value_60]
                    value_61 = value_61._value if not value_61._state else value_61.get()
                    value_62 = value_54.capacity
                    try:
                        value_54.cells.append(_Cell(value_61))
                        value_63 = len(value_54.cells)
                        value_54.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                        if value_54.capacity != value_62:
                            value_54.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_64 = local_t2p_l10_bfb1783f2d_8
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = local_t2p_l5_b0cb50bf84_0
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = local_t2p_l11_3de17e38ad_10
                    value_69 = value_68 + 2.0
                    value_70 = value_69
                    if math.isnan(value_70):
                        value_70 = 0
                    elif math.isinf(value_70):
                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                    else:
                        value_70 = int(value_70)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_71 < 0 or value_71 >= len(value_67.cells):
                        raise PortableFault(1, None)
                    value_72 = value_67.cells[value_71]
                    value_72 = value_72._value if not value_72._state else value_72.get()
                    value_73 = value_65.capacity
                    try:
                        value_65.cells.append(_Cell(value_72))
                        value_74 = len(value_65.cells)
                        value_65.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                        if value_65.capacity != value_73:
                            value_65.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_75 = local_t2p_l11_3de17e38ad_10
                    value_76 = value_75 + 2.0
                    local_t2p_l11_3de17e38ad_10 = value_76
                else:
                    value_77 = local_t2p_l12_ce5cecb714_21
                    value_78 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_77, True)
                    value_79 = value_78
                    if not value_78:
                        value_80 = local_t2p_l12_ce5cecb714_21
                        value_81 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_80, True)
                        value_79 = value_81
                    value_82 = value_79
                    if not value_79:
                        value_83 = local_t2p_l12_ce5cecb714_21
                        value_84 = value_83 == 45.0
                        value_82 = value_84
                    value_85 = value_82
                    if not value_82:
                        value_86 = local_t2p_l12_ce5cecb714_21
                        value_87 = value_86 == 46.0
                        value_85 = value_87
                    value_88 = value_85
                    if not value_85:
                        value_89 = local_t2p_l12_ce5cecb714_21
                        value_90 = value_89 == 95.0
                        value_88 = value_90
                    value_91 = value_88
                    if not value_88:
                        value_92 = local_t2p_l12_ce5cecb714_21
                        value_93 = value_92 == 126.0
                        value_91 = value_93
                    value_94 = value_91
                    if not value_91:
                        value_95 = local_t2p_l12_ce5cecb714_21
                        value_96 = value_95 == 33.0
                        value_94 = value_96
                    value_97 = value_94
                    if not value_94:
                        value_98 = local_t2p_l12_ce5cecb714_21
                        value_99 = value_98 == 36.0
                        value_97 = value_99
                    value_100 = value_97
                    if not value_97:
                        value_101 = local_t2p_l12_ce5cecb714_21
                        value_102 = value_101 == 38.0
                        value_100 = value_102
                    value_103 = value_100
                    if not value_100:
                        value_104 = local_t2p_l12_ce5cecb714_21
                        value_105 = value_104 == 39.0
                        value_106 = value_105
                        if value_105:
                            value_107 = local_t2p_l8_73d7c64049_3
                            value_108 = not (value_107)
                            value_106 = value_108
                        value_103 = value_106
                    value_109 = value_103
                    if not value_103:
                        value_110 = local_t2p_l12_ce5cecb714_21
                        value_111 = value_110 == 40.0
                        value_109 = value_111
                    value_112 = value_109
                    if not value_109:
                        value_113 = local_t2p_l12_ce5cecb714_21
                        value_114 = value_113 == 41.0
                        value_112 = value_114
                    value_115 = value_112
                    if not value_112:
                        value_116 = local_t2p_l12_ce5cecb714_21
                        value_117 = value_116 == 42.0
                        value_115 = value_117
                    value_118 = value_115
                    if not value_115:
                        value_119 = local_t2p_l12_ce5cecb714_21
                        value_120 = value_119 == 43.0
                        value_118 = value_120
                    value_121 = value_118
                    if not value_118:
                        value_122 = local_t2p_l12_ce5cecb714_21
                        value_123 = value_122 == 44.0
                        value_121 = value_123
                    value_124 = value_121
                    if not value_121:
                        value_125 = local_t2p_l12_ce5cecb714_21
                        value_126 = value_125 == 47.0
                        value_124 = value_126
                    value_127 = value_124
                    if not value_124:
                        value_128 = local_t2p_l12_ce5cecb714_21
                        value_129 = value_128 == 58.0
                        value_127 = value_129
                    value_130 = value_127
                    if not value_127:
                        value_131 = local_t2p_l12_ce5cecb714_21
                        value_132 = value_131 == 59.0
                        value_130 = value_132
                    value_133 = value_130
                    if not value_130:
                        value_134 = local_t2p_l12_ce5cecb714_21
                        value_135 = value_134 == 61.0
                        value_133 = value_135
                    value_136 = value_133
                    if not value_133:
                        value_137 = local_t2p_l12_ce5cecb714_21
                        value_138 = value_137 == 63.0
                        value_136 = value_138
                    value_139 = value_136
                    if not value_136:
                        value_140 = local_t2p_l12_ce5cecb714_21
                        value_141 = value_140 == 64.0
                        value_139 = value_141
                    if value_139:
                        value_142 = local_t2p_l10_bfb1783f2d_8
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142._value if not value_142._state else value_142.get()
                        value_144 = local_t2p_l12_ce5cecb714_21
                        value_145 = value_143.capacity
                        try:
                            value_143.cells.append(_Cell(value_144))
                            value_146 = len(value_143.cells)
                            value_143.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                            if value_143.capacity != value_145:
                                value_143.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_147 = local_t2p_l12_ce5cecb714_21
                        value_148 = value_147 > 127.0
                        if value_148:
                            value_149 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                            return value_149
                        else:
                            pass
                        value_150 = local_t2p_l12_ce5cecb714_21
                        if 16.0 == 0.0:
                            value_151 = float('nan')
                        else:
                            try:
                                value_151 = math.fmod(value_150, 16.0)
                            except ValueError:
                                value_151 = float('nan')
                        local_t2p_l13_7c5e0b83ce_151 = value_151
                        value_153 = local_t2p_l10_bfb1783f2d_8
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153._value if not value_153._state else value_153.get()
                        value_155 = value_154.capacity
                        try:
                            value_154.cells.append(_Cell(37.0))
                            value_156 = len(value_154.cells)
                            value_154.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                            if value_154.capacity != value_155:
                                value_154.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_157 = local_t2p_l10_bfb1783f2d_8
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_159 = local_t2p_l12_ce5cecb714_21
                        value_160 = local_t2p_l13_7c5e0b83ce_151
                        value_161 = value_159 - value_160
                        if 16.0 == 0.0:
                            value_162 = float('nan') if value_161 == 0.0 or math.isnan(value_161) else math.copysign(float('inf'), value_161 * math.copysign(1.0, 16.0))
                        else:
                            value_162 = value_161 / 16.0
                        value_163 = fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, value_162, True)
                        value_164 = value_158.capacity
                        try:
                            value_158.cells.append(_Cell(value_163))
                            value_165 = len(value_158.cells)
                            value_158.capacity = value_164 if value_165 <= value_164 else max(value_165, max(1, value_164 * 2))
                            if value_158.capacity != value_164:
                                value_158.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_166 = local_t2p_l10_bfb1783f2d_8
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166._value if not value_166._state else value_166.get()
                        value_168 = local_t2p_l13_7c5e0b83ce_151
                        value_169 = fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, value_168, True)
                        value_170 = value_167.capacity
                        try:
                            value_167.cells.append(_Cell(value_169))
                            value_171 = len(value_167.cells)
                            value_167.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                            if value_167.capacity != value_170:
                                value_167.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_172 = local_t2p_l11_3de17e38ad_10
                value_173 = value_172 + 1.0
                local_t2p_l11_3de17e38ad_10 = value_173
            except _Continue:
                continue
            except _Break:
                break
        value_174 = local_t2p_l10_bfb1783f2d_8
        if value_174 is None:
            raise PortableFault(1, None)
        value_175 = value_174._value if not value_174._state else value_174.get()
        value_176 = 0.0
        if math.isnan(value_176):
            value_176 = 0
        elif math.isinf(value_176):
            value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
        else:
            value_176 = int(value_176)
        value_177 = int(value_176) & ((1 << 64) - 1)
        value_178 = local_t2p_l10_bfb1783f2d_8
        if value_178 is None:
            raise PortableFault(1, None)
        value_179 = value_178._value if not value_178._state else value_178.get()
        value_180 = len(value_179.cells)
        value_181 = int(value_180) & ((1 << 64) - 1)
        value_182 = float(value_181)
        value_183 = value_182
        if math.isnan(value_183):
            value_183 = 0
        elif math.isinf(value_183):
            value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
        else:
            value_183 = int(value_183)
        value_184 = int(value_183) & ((1 << 64) - 1)
        if value_177 < 0 or value_184 < value_177 or value_184 > len(value_175.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_185 = bytearray()
        for value_186 in range(value_177, value_184):
            value_187 = value_175.cells[value_186]
            value_187 = value_187._value if not value_187._state else value_187.get()
            if not (0 <= value_187 <= 65535) or int(value_187) != value_187:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_188 = int(value_187)
            value_185.append(value_188 & 255)
            value_185.append(value_188 >> 8)
        try:
            value_189 = value_185.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_189
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
    try:
        local_t2p_l17_abcbcd630c_3 = 0.0
        value_5 = local_t2p_l15_c11a0aeb31_1
        local_t2p_l18_8601e4b9fd_5 = value_5
        while True:
            value_7 = local_t2p_l18_8601e4b9fd_5
            value_8 = local_t2p_l16_0ee134e0ea_2
            value_9 = value_7 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l14_1e0578a88a_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l18_8601e4b9fd_5
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_16 = value_12.cells[value_15]
                value_16 = value_16._value if not value_16._state else value_16.get()
                local_t2p_l19_4c1a73dcb3_16 = value_16
                value_18 = local_t2p_l19_4c1a73dcb3_16
                value_19 = value_18 == 46.0
                if value_19:
                    value_20 = local_t2p_l17_abcbcd630c_3
                    value_21 = value_20 + 1.0
                    local_t2p_l17_abcbcd630c_3 = value_21
                else:
                    value_22 = local_t2p_l19_4c1a73dcb3_16
                    value_23 = value_22 == 37.0
                    value_24 = value_23
                    if value_23:
                        value_25 = local_t2p_l18_8601e4b9fd_5
                        value_26 = value_25 + 2.0
                        value_27 = local_t2p_l16_0ee134e0ea_2
                        value_28 = value_26 < value_27
                        value_24 = value_28
                    value_29 = value_24
                    if value_24:
                        value_30 = local_t2p_l14_1e0578a88a_0
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = local_t2p_l18_8601e4b9fd_5
                        value_33 = value_32 + 1.0
                        value_34 = value_33
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_36 = value_31.cells[value_35]
                        value_36 = value_36._value if not value_36._state else value_36.get()
                        value_37 = value_36 == 50.0
                        value_29 = value_37
                    value_38 = value_29
                    if value_29:
                        value_39 = local_t2p_l14_1e0578a88a_0
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = local_t2p_l18_8601e4b9fd_5
                        value_42 = value_41 + 2.0
                        value_43 = value_42
                        if math.isnan(value_43):
                            value_43 = 0
                        elif math.isinf(value_43):
                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                        else:
                            value_43 = int(value_43)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        if value_44 < 0 or value_44 >= len(value_40.cells):
                            raise PortableFault(1, None)
                        value_45 = value_40.cells[value_44]
                        value_45 = value_45._value if not value_45._state else value_45.get()
                        value_46 = value_45 == 69.0
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l14_1e0578a88a_0
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48._value if not value_48._state else value_48.get()
                            value_50 = local_t2p_l18_8601e4b9fd_5
                            value_51 = value_50 + 2.0
                            value_52 = value_51
                            if math.isnan(value_52):
                                value_52 = 0
                            elif math.isinf(value_52):
                                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                            else:
                                value_52 = int(value_52)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            if value_53 < 0 or value_53 >= len(value_49.cells):
                                raise PortableFault(1, None)
                            value_54 = value_49.cells[value_53]
                            value_54 = value_54._value if not value_54._state else value_54.get()
                            value_55 = value_54 == 101.0
                            value_47 = value_55
                        value_38 = value_47
                    if value_38:
                        value_56 = local_t2p_l17_abcbcd630c_3
                        value_57 = value_56 + 1.0
                        local_t2p_l17_abcbcd630c_3 = value_57
                        value_58 = local_t2p_l18_8601e4b9fd_5
                        value_59 = value_58 + 2.0
                        local_t2p_l18_8601e4b9fd_5 = value_59
                    else:
                        return 0.0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l18_8601e4b9fd_5
                value_61 = value_60 + 1.0
                local_t2p_l18_8601e4b9fd_5 = value_61
            except _Continue:
                continue
            except _Break:
                break
        value_62 = local_t2p_l17_abcbcd630c_3
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l21_5df930dc86_1 = local_t2p_l21_5df930dc86_1._value if not local_t2p_l21_5df930dc86_1._state else local_t2p_l21_5df930dc86_1.get()
        local_t2p_l22_ac72df1520_2 = local_t2p_l22_ac72df1520_2._value if not local_t2p_l22_ac72df1520_2._state else local_t2p_l22_ac72df1520_2.get()
    try:
        value_4 = local_t2p_l21_5df930dc86_1
        value_5 = local_t2p_l22_ac72df1520_2
        value_6 = value_4 == value_5
        if value_6:
            return "/"
        else:
            pass
        value_7 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_7 = _Cell(value_7)
        value_9 = local_t2p_l23_70c7383ef8_7
        value_10 = value_9
        local_t2p_l24_80c640f929_10 = value_10
        value_12 = local_t2p_l21_5df930dc86_1
        value_13 = value_12 + 1.0
        local_t2p_l25_e68f9c066f_13 = value_13
        value_15 = local_t2p_l25_e68f9c066f_13
        local_t2p_l26_3953cfda15_15 = value_15
        while True:
            value_17 = local_t2p_l26_3953cfda15_15
            value_18 = local_t2p_l22_ac72df1520_2
            value_19 = value_17 <= value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l26_3953cfda15_15
                value_22 = local_t2p_l22_ac72df1520_2
                value_23 = value_21 != value_22
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l20_414de710bd_0
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = local_t2p_l26_3953cfda15_15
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
                    value_31 = value_30 != 47.0
                    value_24 = value_31
                if value_24:
                    raise _Continue()
                else:
                    pass
                value_32 = local_t2p_l20_414de710bd_0
                value_33 = local_t2p_l25_e68f9c066f_13
                value_34 = local_t2p_l26_3953cfda15_15
                value_35 = fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2(state, value_32, value_33, value_34, True)
                local_t2p_l27_bbe1d21ecf_35 = value_35
                value_37 = local_t2p_l27_bbe1d21ecf_35
                value_38 = value_37 == 1.0
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l27_bbe1d21ecf_35
                    value_41 = value_40 == 2.0
                    value_39 = value_41
                if value_39:
                    value_42 = local_t2p_l27_bbe1d21ecf_35
                    value_43 = value_42 == 2.0
                    value_44 = value_43
                    if value_43:
                        value_45 = local_t2p_l24_80c640f929_10
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = len(value_46.cells)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        value_49 = float(value_48)
                        value_50 = value_49 > 0.0
                        value_44 = value_50
                    if value_44:
                        value_51 = local_t2p_l24_80c640f929_10
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = len(value_52.cells)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        value_55 = value_54 > 0
                        if value_55:
                            value_56 = local_t2p_l24_80c640f929_10
                            value_57 = local_t2p_l24_80c640f929_10
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57._value if not value_57._state else value_57.get()
                            value_59 = len(value_58.cells)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            value_61 = value_60 - 1
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_63 = value_56._value if not value_56._state else value_56.get()
                            if value_62 < 0 or value_62 > len(value_63.cells):
                                raise PortableFault(1, None)
                            for value_64 in value_63.cells[value_62:]:
                                value_64.clear()
                            del value_63.cells[value_62:]
                        else:
                            pass
                    else:
                        pass
                    value_65 = local_t2p_l26_3953cfda15_15
                    value_66 = local_t2p_l22_ac72df1520_2
                    value_67 = value_65 == value_66
                    if value_67:
                        value_68 = local_t2p_l24_80c640f929_10
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = value_69.capacity
                        try:
                            value_69.cells.append(_Cell(""))
                            value_71 = len(value_69.cells)
                            value_69.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                            if value_69.capacity != value_70:
                                value_69.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                else:
                    value_72 = local_t2p_l24_80c640f929_10
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = local_t2p_l20_414de710bd_0
                    value_75 = local_t2p_l25_e68f9c066f_13
                    value_76 = local_t2p_l26_3953cfda15_15
                    value_77 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_74, value_75, value_76, False, True)
                    value_78 = value_73.capacity
                    try:
                        value_73.cells.append(_Cell(value_77))
                        value_79 = len(value_73.cells)
                        value_73.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                        if value_73.capacity != value_78:
                            value_73.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                value_80 = local_t2p_l26_3953cfda15_15
                value_81 = value_80 + 1.0
                local_t2p_l25_e68f9c066f_13 = value_81
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_82 = local_t2p_l26_3953cfda15_15
                value_83 = value_82 + 1.0
                local_t2p_l26_3953cfda15_15 = value_83
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l28_fa5f01525c_83 = ""
        local_t2p_l29_4c5d1997b2_84 = 0.0
        while True:
            value_86 = local_t2p_l29_4c5d1997b2_84
            value_87 = local_t2p_l24_80c640f929_10
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = len(value_88.cells)
            value_90 = int(value_89) & ((1 << 64) - 1)
            value_91 = float(value_90)
            value_92 = value_86 < value_91
            value_93 = value_92
            if not value_93:
                break
            try:
                value_94 = local_t2p_l28_fa5f01525c_83
                value_95 = local_t2p_l24_80c640f929_10
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = local_t2p_l29_4c5d1997b2_84
                value_98 = value_97
                if math.isnan(value_98):
                    value_98 = 0
                elif math.isinf(value_98):
                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                else:
                    value_98 = int(value_98)
                value_99 = int(value_98) & ((1 << 64) - 1)
                if value_99 < 0 or value_99 >= len(value_96.cells):
                    raise PortableFault(1, None)
                value_100 = value_96.cells[value_99]
                value_100 = value_100._value if not value_100._state else value_100.get()
                value_101 = "/" + value_100
                value_102 = value_94 + value_101
                local_t2p_l28_fa5f01525c_83 = value_102
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_103 = local_t2p_l29_4c5d1997b2_84
                value_104 = value_103 + 1.0
                local_t2p_l29_4c5d1997b2_84 = value_104
            except _Continue:
                continue
            except _Break:
                break
        value_105 = local_t2p_l28_fa5f01525c_83
        return value_105
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec = False
def fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec(state, local_t2p_l30_f4b3324412_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
    global _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec, unit_124f83b4607b
    if not _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec:
        from pcc_electron.runtime.units.runtime_source import electron_url_authority_2add285b38 as unit_124f83b4607b
        _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec = True
    try:
        value_2 = local_t2p_l30_f4b3324412_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l31_c45a39a612_5 = _Cell(value_5)
        value_7 = local_t2p_l31_c45a39a612_5
        value_8 = value_7
        local_t2p_l32_adacdc6612_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l33_2273933e52_10 = _Cell(value_10)
        value_12 = local_t2p_l33_2273933e52_10
        value_13 = value_12
        local_t2p_l34_ff37ecc8ca_13 = value_13
        local_t2p_l35_b2aa569bbd_14 = 0.0
        value_16 = local_t2p_l32_adacdc6612_8
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        local_t2p_l36_817f2a98e4_20 = value_20
        while True:
            value_22 = local_t2p_l35_b2aa569bbd_14
            value_23 = local_t2p_l36_817f2a98e4_20
            value_24 = value_22 < value_23
            value_25 = value_24
            if value_24:
                value_26 = local_t2p_l32_adacdc6612_8
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l35_b2aa569bbd_14
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                value_32 = value_31 <= 32.0
                value_25 = value_32
            value_33 = value_25
            if not value_33:
                break
            try:
                value_34 = local_t2p_l35_b2aa569bbd_14
                value_35 = value_34 + 1.0
                local_t2p_l35_b2aa569bbd_14 = value_35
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
        while True:
            value_36 = local_t2p_l36_817f2a98e4_20
            value_37 = local_t2p_l35_b2aa569bbd_14
            value_38 = value_36 > value_37
            value_39 = value_38
            if value_38:
                value_40 = local_t2p_l32_adacdc6612_8
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l36_817f2a98e4_20
                value_43 = value_42 - 1.0
                value_44 = value_43
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_46 = value_41.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = value_46 <= 32.0
                value_39 = value_47
            value_48 = value_39
            if not value_48:
                break
            try:
                value_49 = local_t2p_l36_817f2a98e4_20
                value_50 = value_49 - 1.0
                local_t2p_l36_817f2a98e4_20 = value_50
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
        value_51 = local_t2p_l35_b2aa569bbd_14
        local_t2p_l37_91a9f6584d_51 = value_51
        while True:
            value_53 = local_t2p_l37_91a9f6584d_51
            value_54 = local_t2p_l36_817f2a98e4_20
            value_55 = value_53 < value_54
            value_56 = value_55
            if not value_56:
                break
            try:
                value_57 = local_t2p_l32_adacdc6612_8
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l37_91a9f6584d_51
                value_60 = value_59
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_61 < 0 or value_61 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_62 = value_58.cells[value_61]
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = value_62 != 9.0
                value_64 = value_63
                if value_63:
                    value_65 = local_t2p_l32_adacdc6612_8
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = local_t2p_l37_91a9f6584d_51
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
                    value_71 = value_70 != 10.0
                    value_64 = value_71
                value_72 = value_64
                if value_64:
                    value_73 = local_t2p_l32_adacdc6612_8
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = local_t2p_l37_91a9f6584d_51
                    value_76 = value_75
                    if math.isnan(value_76):
                        value_76 = 0
                    elif math.isinf(value_76):
                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                    else:
                        value_76 = int(value_76)
                    value_77 = int(value_76) & ((1 << 64) - 1)
                    if value_77 < 0 or value_77 >= len(value_74.cells):
                        raise PortableFault(1, None)
                    value_78 = value_74.cells[value_77]
                    value_78 = value_78._value if not value_78._state else value_78.get()
                    value_79 = value_78 != 13.0
                    value_72 = value_79
                if value_72:
                    value_80 = local_t2p_l34_ff37ecc8ca_13
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = local_t2p_l32_adacdc6612_8
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = local_t2p_l37_91a9f6584d_51
                    value_85 = value_84
                    if math.isnan(value_85):
                        value_85 = 0
                    elif math.isinf(value_85):
                        value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                    else:
                        value_85 = int(value_85)
                    value_86 = int(value_85) & ((1 << 64) - 1)
                    if value_86 < 0 or value_86 >= len(value_83.cells):
                        raise PortableFault(1, None)
                    value_87 = value_83.cells[value_86]
                    value_87 = value_87._value if not value_87._state else value_87.get()
                    value_88 = value_81.capacity
                    try:
                        value_81.cells.append(_Cell(value_87))
                        value_89 = len(value_81.cells)
                        value_81.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                        if value_81.capacity != value_88:
                            value_81.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_90 = local_t2p_l37_91a9f6584d_51
                value_91 = value_90 + 1.0
                local_t2p_l37_91a9f6584d_51 = value_91
            except _Continue:
                continue
            except _Break:
                break
        value_92 = local_t2p_l34_ff37ecc8ca_13
        if value_92 is None:
            raise PortableFault(1, None)
        value_93 = value_92._value if not value_92._state else value_92.get()
        value_94 = len(value_93.cells)
        value_95 = int(value_94) & ((1 << 64) - 1)
        value_96 = float(value_95)
        value_97 = value_96 == 0.0
        value_98 = value_97
        if not value_97:
            value_99 = local_t2p_l34_ff37ecc8ca_13
            if value_99 is None:
                raise PortableFault(1, None)
            value_100 = value_99._value if not value_99._state else value_99.get()
            value_101 = 0.0
            if math.isnan(value_101):
                value_101 = 0
            elif math.isinf(value_101):
                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
            else:
                value_101 = int(value_101)
            value_102 = int(value_101) & ((1 << 64) - 1)
            if value_102 < 0 or value_102 >= len(value_100.cells):
                raise PortableFault(1, None)
            value_103 = value_100.cells[value_102]
            value_103 = value_103._value if not value_103._state else value_103.get()
            value_104 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_103, True)
            value_105 = not (value_104)
            value_98 = value_105
        if value_98:
            raise _Return("")
        else:
            pass
        value_106 = _Vector([], 0)
        local_t2p_l38_1ba6fabe56_106 = _Cell(value_106)
        value_108 = local_t2p_l38_1ba6fabe56_106
        value_109 = value_108
        local_t2p_l39_f5e4bdac94_109 = value_109
        local_t2p_l40_8779ef86a9_110 = 0.0
        while True:
            value_112 = local_t2p_l40_8779ef86a9_110
            value_113 = local_t2p_l34_ff37ecc8ca_13
            if value_113 is None:
                raise PortableFault(1, None)
            value_114 = value_113._value if not value_113._state else value_113.get()
            value_115 = len(value_114.cells)
            value_116 = int(value_115) & ((1 << 64) - 1)
            value_117 = float(value_116)
            value_118 = value_112 < value_117
            value_119 = value_118
            if value_118:
                value_120 = local_t2p_l34_ff37ecc8ca_13
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = local_t2p_l40_8779ef86a9_110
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
                value_126 = value_125 != 58.0
                value_119 = value_126
            value_127 = value_119
            if not value_127:
                break
            try:
                value_128 = local_t2p_l34_ff37ecc8ca_13
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = local_t2p_l40_8779ef86a9_110
                value_131 = value_130
                if math.isnan(value_131):
                    value_131 = 0
                elif math.isinf(value_131):
                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                else:
                    value_131 = int(value_131)
                value_132 = int(value_131) & ((1 << 64) - 1)
                if value_132 < 0 or value_132 >= len(value_129.cells):
                    raise PortableFault(1, None)
                value_133 = value_129.cells[value_132]
                value_133 = value_133._value if not value_133._state else value_133.get()
                local_t2p_l41_2e65edf862_133 = value_133
                value_135 = local_t2p_l41_2e65edf862_133
                value_136 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_135, True)
                value_137 = not (value_136)
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l41_2e65edf862_133
                    value_140 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_139, True)
                    value_141 = not (value_140)
                    value_138 = value_141
                value_142 = value_138
                if value_138:
                    value_143 = local_t2p_l41_2e65edf862_133
                    value_144 = value_143 != 43.0
                    value_142 = value_144
                value_145 = value_142
                if value_142:
                    value_146 = local_t2p_l41_2e65edf862_133
                    value_147 = value_146 != 45.0
                    value_145 = value_147
                value_148 = value_145
                if value_145:
                    value_149 = local_t2p_l41_2e65edf862_133
                    value_150 = value_149 != 46.0
                    value_148 = value_150
                if value_148:
                    raise _Return("")
                else:
                    pass
                value_151 = local_t2p_l39_f5e4bdac94_109
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151._value if not value_151._state else value_151.get()
                value_153 = local_t2p_l41_2e65edf862_133
                value_154 = value_153 >= 65.0
                value_155 = value_154
                if value_154:
                    value_156 = local_t2p_l41_2e65edf862_133
                    value_157 = value_156 <= 90.0
                    value_155 = value_157
                if value_155:
                    value_159 = local_t2p_l41_2e65edf862_133
                    value_160 = value_159 + 32.0
                    value_158 = value_160
                else:
                    value_161 = local_t2p_l41_2e65edf862_133
                    value_158 = value_161
                value_162 = value_152.capacity
                try:
                    value_152.cells.append(_Cell(value_158))
                    value_163 = len(value_152.cells)
                    value_152.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                    if value_152.capacity != value_162:
                        value_152.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_164 = local_t2p_l40_8779ef86a9_110
                value_165 = value_164 + 1.0
                local_t2p_l40_8779ef86a9_110 = value_165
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
        value_166 = local_t2p_l40_8779ef86a9_110
        value_167 = local_t2p_l34_ff37ecc8ca_13
        if value_167 is None:
            raise PortableFault(1, None)
        value_168 = value_167._value if not value_167._state else value_167.get()
        value_169 = len(value_168.cells)
        value_170 = int(value_169) & ((1 << 64) - 1)
        value_171 = float(value_170)
        value_172 = value_166 == value_171
        if value_172:
            raise _Return("")
        else:
            pass
        value_173 = local_t2p_l39_f5e4bdac94_109
        if value_173 is None:
            raise PortableFault(1, None)
        value_174 = value_173._value if not value_173._state else value_173.get()
        value_175 = 0.0
        if math.isnan(value_175):
            value_175 = 0
        elif math.isinf(value_175):
            value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
        else:
            value_175 = int(value_175)
        value_176 = int(value_175) & ((1 << 64) - 1)
        value_177 = local_t2p_l39_f5e4bdac94_109
        if value_177 is None:
            raise PortableFault(1, None)
        value_178 = value_177._value if not value_177._state else value_177.get()
        value_179 = len(value_178.cells)
        value_180 = int(value_179) & ((1 << 64) - 1)
        value_181 = float(value_180)
        value_182 = value_181
        if math.isnan(value_182):
            value_182 = 0
        elif math.isinf(value_182):
            value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
        else:
            value_182 = int(value_182)
        value_183 = int(value_182) & ((1 << 64) - 1)
        if value_176 < 0 or value_183 < value_176 or value_183 > len(value_174.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_184 = bytearray()
        for value_185 in range(value_176, value_183):
            value_186 = value_174.cells[value_185]
            value_186 = value_186._value if not value_186._state else value_186.get()
            if not (0 <= value_186 <= 65535) or int(value_186) != value_186:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_187 = int(value_186)
            value_184.append(value_187 & 255)
            value_184.append(value_187 >> 8)
        try:
            value_188 = value_184.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        local_t2p_l42_cf6373f4d7_188 = value_188
        value_190 = local_t2p_l42_cf6373f4d7_188
        value_191 = value_190 == "http"
        value_192 = value_191
        if not value_191:
            value_193 = local_t2p_l42_cf6373f4d7_188
            value_194 = value_193 == "https"
            value_192 = value_194
        local_t2p_l43_afdf41e8b9_194 = value_192
        value_196 = local_t2p_l40_8779ef86a9_110
        value_197 = value_196 + 1.0
        local_t2p_l44_98e87f3811_197 = value_197
        value_199 = local_t2p_l40_8779ef86a9_110
        value_200 = value_199 + 1.0
        local_t2p_l45_43479e4ff3_200 = value_200
        value_202 = local_t2p_l42_cf6373f4d7_188
        value_203 = value_202 == "mailto"
        if value_203:
            value_204 = local_t2p_l34_ff37ecc8ca_13
            if value_204 is None:
                raise PortableFault(1, None)
            value_205 = value_204._value if not value_204._state else value_204.get()
            value_206 = len(value_205.cells)
            value_207 = int(value_206) & ((1 << 64) - 1)
            value_208 = float(value_207)
            local_t2p_l45_43479e4ff3_200 = value_208
        else:
            while True:
                value_209 = local_t2p_l45_43479e4ff3_200
                value_210 = local_t2p_l34_ff37ecc8ca_13
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210._value if not value_210._state else value_210.get()
                value_212 = len(value_211.cells)
                value_213 = int(value_212) & ((1 << 64) - 1)
                value_214 = float(value_213)
                value_215 = value_209 < value_214
                value_216 = value_215
                if value_215:
                    value_217 = local_t2p_l34_ff37ecc8ca_13
                    if value_217 is None:
                        raise PortableFault(1, None)
                    value_218 = value_217._value if not value_217._state else value_217.get()
                    value_219 = local_t2p_l45_43479e4ff3_200
                    value_220 = value_219
                    if math.isnan(value_220):
                        value_220 = 0
                    elif math.isinf(value_220):
                        value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                    else:
                        value_220 = int(value_220)
                    value_221 = int(value_220) & ((1 << 64) - 1)
                    if value_221 < 0 or value_221 >= len(value_218.cells):
                        raise PortableFault(1, None)
                    value_222 = value_218.cells[value_221]
                    value_222 = value_222._value if not value_222._state else value_222.get()
                    value_223 = value_222 != 35.0
                    value_216 = value_223
                value_224 = value_216
                if not value_224:
                    break
                try:
                    value_225 = local_t2p_l45_43479e4ff3_200
                    value_226 = value_225 + 1.0
                    local_t2p_l45_43479e4ff3_200 = value_226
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
        while True:
            value_227 = local_t2p_l44_98e87f3811_197
            value_228 = local_t2p_l45_43479e4ff3_200
            value_229 = value_227 < value_228
            value_230 = value_229
            if value_229:
                value_231 = local_t2p_l34_ff37ecc8ca_13
                if value_231 is None:
                    raise PortableFault(1, None)
                value_232 = value_231._value if not value_231._state else value_231.get()
                value_233 = local_t2p_l44_98e87f3811_197
                value_234 = value_233
                if math.isnan(value_234):
                    value_234 = 0
                elif math.isinf(value_234):
                    value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
                else:
                    value_234 = int(value_234)
                value_235 = int(value_234) & ((1 << 64) - 1)
                if value_235 < 0 or value_235 >= len(value_232.cells):
                    raise PortableFault(1, None)
                value_236 = value_232.cells[value_235]
                value_236 = value_236._value if not value_236._state else value_236.get()
                value_237 = value_236 != 63.0
                value_230 = value_237
            value_238 = value_230
            if not value_238:
                break
            try:
                value_239 = local_t2p_l44_98e87f3811_197
                value_240 = value_239 + 1.0
                local_t2p_l44_98e87f3811_197 = value_240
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
        value_241 = local_t2p_l40_8779ef86a9_110
        value_242 = value_241 + 1.0
        local_t2p_l46_1d7e83e9bb_242 = value_242
        while True:
            value_244 = local_t2p_l46_1d7e83e9bb_242
            value_245 = local_t2p_l34_ff37ecc8ca_13
            if value_245 is None:
                raise PortableFault(1, None)
            value_246 = value_245._value if not value_245._state else value_245.get()
            value_247 = len(value_246.cells)
            value_248 = int(value_247) & ((1 << 64) - 1)
            value_249 = float(value_248)
            value_250 = value_244 < value_249
            value_251 = value_250
            if not value_251:
                break
            try:
                value_252 = local_t2p_l34_ff37ecc8ca_13
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252._value if not value_252._state else value_252.get()
                value_254 = local_t2p_l46_1d7e83e9bb_242
                value_255 = value_254
                if math.isnan(value_255):
                    value_255 = 0
                elif math.isinf(value_255):
                    value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                else:
                    value_255 = int(value_255)
                value_256 = int(value_255) & ((1 << 64) - 1)
                if value_256 < 0 or value_256 >= len(value_253.cells):
                    raise PortableFault(1, None)
                value_257 = value_253.cells[value_256]
                value_257 = value_257._value if not value_257._state else value_257.get()
                value_258 = value_257 > 127.0
                value_259 = value_258
                if not value_258:
                    value_260 = local_t2p_l34_ff37ecc8ca_13
                    if value_260 is None:
                        raise PortableFault(1, None)
                    value_261 = value_260._value if not value_260._state else value_260.get()
                    value_262 = local_t2p_l46_1d7e83e9bb_242
                    value_263 = value_262
                    if math.isnan(value_263):
                        value_263 = 0
                    elif math.isinf(value_263):
                        value_263 = ((1 << 64) - 1) if value_263 > 0 else 0
                    else:
                        value_263 = int(value_263)
                    value_264 = int(value_263) & ((1 << 64) - 1)
                    if value_264 < 0 or value_264 >= len(value_261.cells):
                        raise PortableFault(1, None)
                    value_265 = value_261.cells[value_264]
                    value_265 = value_265._value if not value_265._state else value_265.get()
                    value_266 = value_265 == 92.0
                    value_259 = value_266
                if value_259:
                    value_267 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_267)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_268 = local_t2p_l46_1d7e83e9bb_242
                value_269 = value_268 + 1.0
                local_t2p_l46_1d7e83e9bb_242 = value_269
            except _Continue:
                continue
            except _Break:
                break
        value_270 = local_t2p_l42_cf6373f4d7_188
        value_271 = value_270 + ":"
        local_t2p_l47_e24738c294_271 = value_271
        value_273 = local_t2p_l43_afdf41e8b9_194
        if value_273:
            value_274 = local_t2p_l40_8779ef86a9_110
            value_275 = value_274 + 2.0
            value_276 = local_t2p_l44_98e87f3811_197
            value_277 = value_275 >= value_276
            value_278 = value_277
            if not value_277:
                value_279 = local_t2p_l34_ff37ecc8ca_13
                if value_279 is None:
                    raise PortableFault(1, None)
                value_280 = value_279._value if not value_279._state else value_279.get()
                value_281 = local_t2p_l40_8779ef86a9_110
                value_282 = value_281 + 1.0
                value_283 = value_282
                if math.isnan(value_283):
                    value_283 = 0
                elif math.isinf(value_283):
                    value_283 = ((1 << 64) - 1) if value_283 > 0 else 0
                else:
                    value_283 = int(value_283)
                value_284 = int(value_283) & ((1 << 64) - 1)
                if value_284 < 0 or value_284 >= len(value_280.cells):
                    raise PortableFault(1, None)
                value_285 = value_280.cells[value_284]
                value_285 = value_285._value if not value_285._state else value_285.get()
                value_286 = value_285 != 47.0
                value_278 = value_286
            value_287 = value_278
            if not value_278:
                value_288 = local_t2p_l34_ff37ecc8ca_13
                if value_288 is None:
                    raise PortableFault(1, None)
                value_289 = value_288._value if not value_288._state else value_288.get()
                value_290 = local_t2p_l40_8779ef86a9_110
                value_291 = value_290 + 2.0
                value_292 = value_291
                if math.isnan(value_292):
                    value_292 = 0
                elif math.isinf(value_292):
                    value_292 = ((1 << 64) - 1) if value_292 > 0 else 0
                else:
                    value_292 = int(value_292)
                value_293 = int(value_292) & ((1 << 64) - 1)
                if value_293 < 0 or value_293 >= len(value_289.cells):
                    raise PortableFault(1, None)
                value_294 = value_289.cells[value_293]
                value_294 = value_294._value if not value_294._state else value_294.get()
                value_295 = value_294 != 47.0
                value_287 = value_295
            if value_287:
                value_296 = local_t2p_l40_8779ef86a9_110
                value_297 = value_296 + 1.0
                value_298 = local_t2p_l44_98e87f3811_197
                value_299 = value_297 == value_298
                if value_299:
                    raise _Return("")
                else:
                    pass
                value_300 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                raise _Return(value_300)
            else:
                pass
            value_301 = local_t2p_l40_8779ef86a9_110
            value_302 = value_301 + 3.0
            local_t2p_l48_6e13c3f6c3_302 = value_302
            while True:
                value_304 = local_t2p_l48_6e13c3f6c3_302
                value_305 = local_t2p_l44_98e87f3811_197
                value_306 = value_304 < value_305
                value_307 = value_306
                if value_306:
                    value_308 = local_t2p_l34_ff37ecc8ca_13
                    if value_308 is None:
                        raise PortableFault(1, None)
                    value_309 = value_308._value if not value_308._state else value_308.get()
                    value_310 = local_t2p_l48_6e13c3f6c3_302
                    value_311 = value_310
                    if math.isnan(value_311):
                        value_311 = 0
                    elif math.isinf(value_311):
                        value_311 = ((1 << 64) - 1) if value_311 > 0 else 0
                    else:
                        value_311 = int(value_311)
                    value_312 = int(value_311) & ((1 << 64) - 1)
                    if value_312 < 0 or value_312 >= len(value_309.cells):
                        raise PortableFault(1, None)
                    value_313 = value_309.cells[value_312]
                    value_313 = value_313._value if not value_313._state else value_313.get()
                    value_314 = value_313 == 47.0
                    value_307 = value_314
                value_315 = value_307
                if not value_315:
                    break
                try:
                    value_316 = local_t2p_l48_6e13c3f6c3_302
                    value_317 = value_316 + 1.0
                    local_t2p_l48_6e13c3f6c3_302 = value_317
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
            value_318 = local_t2p_l48_6e13c3f6c3_302
            local_t2p_l49_dfa465f779_318 = value_318
            while True:
                value_320 = local_t2p_l49_dfa465f779_318
                value_321 = local_t2p_l44_98e87f3811_197
                value_322 = value_320 < value_321
                value_323 = value_322
                if value_322:
                    value_324 = local_t2p_l34_ff37ecc8ca_13
                    if value_324 is None:
                        raise PortableFault(1, None)
                    value_325 = value_324._value if not value_324._state else value_324.get()
                    value_326 = local_t2p_l49_dfa465f779_318
                    value_327 = value_326
                    if math.isnan(value_327):
                        value_327 = 0
                    elif math.isinf(value_327):
                        value_327 = ((1 << 64) - 1) if value_327 > 0 else 0
                    else:
                        value_327 = int(value_327)
                    value_328 = int(value_327) & ((1 << 64) - 1)
                    if value_328 < 0 or value_328 >= len(value_325.cells):
                        raise PortableFault(1, None)
                    value_329 = value_325.cells[value_328]
                    value_329 = value_329._value if not value_329._state else value_329.get()
                    value_330 = value_329 != 47.0
                    value_323 = value_330
                value_331 = value_323
                if not value_331:
                    break
                try:
                    value_332 = local_t2p_l49_dfa465f779_318
                    value_333 = value_332 + 1.0
                    local_t2p_l49_dfa465f779_318 = value_333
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
            value_334 = local_t2p_l49_dfa465f779_318
            value_335 = local_t2p_l48_6e13c3f6c3_302
            value_336 = value_334 == value_335
            if value_336:
                raise _Return("")
            else:
                pass
            value_337 = local_t2p_l42_cf6373f4d7_188
            value_338 = value_337 + "://"
            value_339 = local_t2p_l34_ff37ecc8ca_13
            if value_339 is None:
                raise PortableFault(1, None)
            value_340 = value_339._value if not value_339._state else value_339.get()
            value_341 = local_t2p_l48_6e13c3f6c3_302
            value_342 = value_341
            if math.isnan(value_342):
                value_342 = 0
            elif math.isinf(value_342):
                value_342 = ((1 << 64) - 1) if value_342 > 0 else 0
            else:
                value_342 = int(value_342)
            value_343 = int(value_342) & ((1 << 64) - 1)
            value_344 = local_t2p_l49_dfa465f779_318
            value_345 = value_344
            if math.isnan(value_345):
                value_345 = 0
            elif math.isinf(value_345):
                value_345 = ((1 << 64) - 1) if value_345 > 0 else 0
            else:
                value_345 = int(value_345)
            value_346 = int(value_345) & ((1 << 64) - 1)
            if value_343 < 0 or value_346 < value_343 or value_346 > len(value_340.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_347 = bytearray()
            for value_348 in range(value_343, value_346):
                value_349 = value_340.cells[value_348]
                value_349 = value_349._value if not value_349._state else value_349.get()
                if not (0 <= value_349 <= 65535) or int(value_349) != value_349:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_350 = int(value_349)
                value_347.append(value_350 & 255)
                value_347.append(value_350 >> 8)
            try:
                value_351 = value_347.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_352 = value_338 + value_351
            local_t2p_l50_a93244f920_352 = value_352
            local_t2p_l51_495981ac44_353 = ""
            value_355 = None
            try:
                try:
                    value_357 = local_t2p_l50_a93244f920_352
                    value_358 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_357, True)
                    if value_358 is None:
                        raise PortableFault(1, None)
                    value_359 = value_358._value if not value_358._state else value_358.get()
                    value_360 = (value_359._fields[2].get() if value_359._addressed & (1 << 2) else value_359._fields[2])
                    local_t2p_l51_495981ac44_353 = value_360
                except _Thrown as value_356:
                    if value_356.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l52_4223434bf1_360 = _Cell(value_356.value)
                        raise _Return("")
                    else:
                        raise
            except BaseException as value_356:
                value_355 = value_356
            if not isinstance(value_355, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_355):
                        pass
                except BaseException as value_356:
                    value_355 = value_356
            if value_355 is not None:
                raise value_355
            value_362 = local_t2p_l47_e24738c294_271
            value_363 = local_t2p_l51_495981ac44_353
            value_364 = "//" + value_363
            value_365 = local_t2p_l34_ff37ecc8ca_13
            value_366 = local_t2p_l49_dfa465f779_318
            value_367 = local_t2p_l44_98e87f3811_197
            value_368 = fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, value_365, value_366, value_367, True)
            value_369 = value_364 + value_368
            value_370 = value_362 + value_369
            local_t2p_l47_e24738c294_271 = value_370
        else:
            value_371 = local_t2p_l42_cf6373f4d7_188
            value_372 = value_371 == "mailto"
            if value_372:
                value_373 = local_t2p_l40_8779ef86a9_110
                value_374 = value_373 + 1.0
                value_375 = local_t2p_l44_98e87f3811_197
                value_376 = value_374 == value_375
                value_377 = value_376
                if not value_376:
                    value_378 = local_t2p_l34_ff37ecc8ca_13
                    if value_378 is None:
                        raise PortableFault(1, None)
                    value_379 = value_378._value if not value_378._state else value_378.get()
                    value_380 = local_t2p_l40_8779ef86a9_110
                    value_381 = value_380 + 1.0
                    value_382 = value_381
                    if math.isnan(value_382):
                        value_382 = 0
                    elif math.isinf(value_382):
                        value_382 = ((1 << 64) - 1) if value_382 > 0 else 0
                    else:
                        value_382 = int(value_382)
                    value_383 = int(value_382) & ((1 << 64) - 1)
                    if value_383 < 0 or value_383 >= len(value_379.cells):
                        raise PortableFault(1, None)
                    value_384 = value_379.cells[value_383]
                    value_384 = value_384._value if not value_384._state else value_384.get()
                    value_385 = value_384 == 47.0
                    value_377 = value_385
                if value_377:
                    value_386 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_386)
                else:
                    pass
                value_387 = local_t2p_l40_8779ef86a9_110
                value_388 = value_387 + 1.0
                local_t2p_l53_5fc9cb59f5_388 = value_388
                while True:
                    value_390 = local_t2p_l53_5fc9cb59f5_388
                    value_391 = local_t2p_l34_ff37ecc8ca_13
                    if value_391 is None:
                        raise PortableFault(1, None)
                    value_392 = value_391._value if not value_391._state else value_391.get()
                    value_393 = len(value_392.cells)
                    value_394 = int(value_393) & ((1 << 64) - 1)
                    value_395 = float(value_394)
                    value_396 = value_390 < value_395
                    value_397 = value_396
                    if not value_397:
                        break
                    try:
                        def value_398():
                            nonlocal local_t2p_l30_f4b3324412_0, local_t2p_l35_b2aa569bbd_14, local_t2p_l36_817f2a98e4_20, local_t2p_l40_8779ef86a9_110, local_t2p_l42_cf6373f4d7_188, local_t2p_l43_afdf41e8b9_194, local_t2p_l44_98e87f3811_197, local_t2p_l45_43479e4ff3_200, local_t2p_l47_e24738c294_271, local_t2p_l53_5fc9cb59f5_388
                            value_399 = local_t2p_l34_ff37ecc8ca_13
                            if value_399 is None:
                                raise PortableFault(1, None)
                            value_400 = value_399._value if not value_399._state else value_399.get()
                            value_401 = local_t2p_l53_5fc9cb59f5_388
                            value_402 = value_401
                            if math.isnan(value_402):
                                value_402 = 0
                            elif math.isinf(value_402):
                                value_402 = ((1 << 64) - 1) if value_402 > 0 else 0
                            else:
                                value_402 = int(value_402)
                            value_403 = int(value_402) & ((1 << 64) - 1)
                            if value_403 < 0 or value_403 >= len(value_400.cells):
                                raise PortableFault(1, None)
                            value_404 = value_400.cells[value_403]
                            value_404 = value_404._value if not value_404._state else value_404.get()
                            value_405 = value_404 == 39.0
                            if value_405:
                                value_406 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                raise _Return(value_406)
                            else:
                                pass
                        value_398()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_407():
                            nonlocal local_t2p_l30_f4b3324412_0, local_t2p_l35_b2aa569bbd_14, local_t2p_l36_817f2a98e4_20, local_t2p_l40_8779ef86a9_110, local_t2p_l42_cf6373f4d7_188, local_t2p_l43_afdf41e8b9_194, local_t2p_l44_98e87f3811_197, local_t2p_l45_43479e4ff3_200, local_t2p_l47_e24738c294_271, local_t2p_l53_5fc9cb59f5_388
                            value_408 = local_t2p_l53_5fc9cb59f5_388
                            value_409 = value_408 + 1.0
                            local_t2p_l53_5fc9cb59f5_388 = value_409
                        value_407()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_410 = local_t2p_l47_e24738c294_271
                value_411 = local_t2p_l34_ff37ecc8ca_13
                value_412 = local_t2p_l40_8779ef86a9_110
                value_413 = value_412 + 1.0
                value_414 = local_t2p_l44_98e87f3811_197
                value_415 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_411, value_413, value_414, False, True)
                value_416 = value_410 + value_415
                local_t2p_l47_e24738c294_271 = value_416
            else:
                value_417 = local_t2p_l42_cf6373f4d7_188
                value_418 = value_417 == "file"
                value_419 = value_418
                if not value_418:
                    value_420 = local_t2p_l42_cf6373f4d7_188
                    value_421 = value_420 == "ftp"
                    value_419 = value_421
                value_422 = value_419
                if not value_419:
                    value_423 = local_t2p_l42_cf6373f4d7_188
                    value_424 = value_423 == "ws"
                    value_422 = value_424
                value_425 = value_422
                if not value_422:
                    value_426 = local_t2p_l42_cf6373f4d7_188
                    value_427 = value_426 == "wss"
                    value_425 = value_427
                value_428 = value_425
                if not value_425:
                    value_429 = local_t2p_l42_cf6373f4d7_188
                    value_430 = value_429 == "filesystem"
                    value_428 = value_430
                value_431 = value_428
                if not value_428:
                    value_432 = local_t2p_l42_cf6373f4d7_188
                    value_433 = value_432 == "blob"
                    value_431 = value_433
                value_434 = value_431
                if not value_431:
                    value_435 = local_t2p_l42_cf6373f4d7_188
                    value_436 = value_435 == "data"
                    value_434 = value_436
                value_437 = value_434
                if not value_434:
                    value_438 = local_t2p_l42_cf6373f4d7_188
                    value_439 = value_438 == "javascript"
                    value_437 = value_439
                value_440 = value_437
                if not value_437:
                    value_441 = local_t2p_l42_cf6373f4d7_188
                    value_442 = value_441 == "about"
                    value_440 = value_442
                value_443 = value_440
                if not value_440:
                    value_444 = local_t2p_l42_cf6373f4d7_188
                    value_445 = value_444 == "chrome"
                    value_443 = value_445
                if value_443:
                    value_446 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_446)
                else:
                    pass
                value_447 = local_t2p_l40_8779ef86a9_110
                value_448 = value_447 + 2.0
                value_449 = local_t2p_l44_98e87f3811_197
                value_450 = value_448 >= value_449
                value_451 = value_450
                if not value_450:
                    value_452 = local_t2p_l34_ff37ecc8ca_13
                    if value_452 is None:
                        raise PortableFault(1, None)
                    value_453 = value_452._value if not value_452._state else value_452.get()
                    value_454 = local_t2p_l40_8779ef86a9_110
                    value_455 = value_454 + 1.0
                    value_456 = value_455
                    if math.isnan(value_456):
                        value_456 = 0
                    elif math.isinf(value_456):
                        value_456 = ((1 << 64) - 1) if value_456 > 0 else 0
                    else:
                        value_456 = int(value_456)
                    value_457 = int(value_456) & ((1 << 64) - 1)
                    if value_457 < 0 or value_457 >= len(value_453.cells):
                        raise PortableFault(1, None)
                    value_458 = value_453.cells[value_457]
                    value_458 = value_458._value if not value_458._state else value_458.get()
                    value_459 = value_458 != 47.0
                    value_451 = value_459
                value_460 = value_451
                if not value_451:
                    value_461 = local_t2p_l34_ff37ecc8ca_13
                    if value_461 is None:
                        raise PortableFault(1, None)
                    value_462 = value_461._value if not value_461._state else value_461.get()
                    value_463 = local_t2p_l40_8779ef86a9_110
                    value_464 = value_463 + 2.0
                    value_465 = value_464
                    if math.isnan(value_465):
                        value_465 = 0
                    elif math.isinf(value_465):
                        value_465 = ((1 << 64) - 1) if value_465 > 0 else 0
                    else:
                        value_465 = int(value_465)
                    value_466 = int(value_465) & ((1 << 64) - 1)
                    if value_466 < 0 or value_466 >= len(value_462.cells):
                        raise PortableFault(1, None)
                    value_467 = value_462.cells[value_466]
                    value_467 = value_467._value if not value_467._state else value_467.get()
                    value_468 = value_467 != 47.0
                    value_460 = value_468
                if value_460:
                    value_469 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_469)
                else:
                    pass
                value_470 = local_t2p_l40_8779ef86a9_110
                value_471 = value_470 + 3.0
                local_t2p_l54_0591951947_471 = value_471
                while True:
                    value_473 = local_t2p_l54_0591951947_471
                    value_474 = local_t2p_l44_98e87f3811_197
                    value_475 = value_473 < value_474
                    value_476 = value_475
                    if value_475:
                        value_477 = local_t2p_l34_ff37ecc8ca_13
                        if value_477 is None:
                            raise PortableFault(1, None)
                        value_478 = value_477._value if not value_477._state else value_477.get()
                        value_479 = local_t2p_l54_0591951947_471
                        value_480 = value_479
                        if math.isnan(value_480):
                            value_480 = 0
                        elif math.isinf(value_480):
                            value_480 = ((1 << 64) - 1) if value_480 > 0 else 0
                        else:
                            value_480 = int(value_480)
                        value_481 = int(value_480) & ((1 << 64) - 1)
                        if value_481 < 0 or value_481 >= len(value_478.cells):
                            raise PortableFault(1, None)
                        value_482 = value_478.cells[value_481]
                        value_482 = value_482._value if not value_482._state else value_482.get()
                        value_483 = value_482 != 47.0
                        value_476 = value_483
                    value_484 = value_476
                    if not value_484:
                        break
                    try:
                        def value_485():
                            nonlocal local_t2p_l30_f4b3324412_0, local_t2p_l35_b2aa569bbd_14, local_t2p_l36_817f2a98e4_20, local_t2p_l40_8779ef86a9_110, local_t2p_l42_cf6373f4d7_188, local_t2p_l43_afdf41e8b9_194, local_t2p_l44_98e87f3811_197, local_t2p_l45_43479e4ff3_200, local_t2p_l47_e24738c294_271, local_t2p_l54_0591951947_471
                            value_486 = local_t2p_l34_ff37ecc8ca_13
                            if value_486 is None:
                                raise PortableFault(1, None)
                            value_487 = value_486._value if not value_486._state else value_486.get()
                            value_488 = local_t2p_l54_0591951947_471
                            value_489 = value_488
                            if math.isnan(value_489):
                                value_489 = 0
                            elif math.isinf(value_489):
                                value_489 = ((1 << 64) - 1) if value_489 > 0 else 0
                            else:
                                value_489 = int(value_489)
                            value_490 = int(value_489) & ((1 << 64) - 1)
                            if value_490 < 0 or value_490 >= len(value_487.cells):
                                raise PortableFault(1, None)
                            value_491 = value_487.cells[value_490]
                            value_491 = value_491._value if not value_491._state else value_491.get()
                            local_t2p_l55_88de113ff7_491 = value_491
                            value_493 = local_t2p_l55_88de113ff7_491
                            value_494 = value_493 >= 97.0
                            value_495 = value_494
                            if value_494:
                                value_496 = local_t2p_l55_88de113ff7_491
                                value_497 = value_496 <= 122.0
                                value_495 = value_497
                            value_498 = value_495
                            if not value_495:
                                value_499 = local_t2p_l55_88de113ff7_491
                                value_500 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_499, True)
                                value_498 = value_500
                            value_501 = value_498
                            if not value_498:
                                value_502 = local_t2p_l55_88de113ff7_491
                                value_503 = value_502 == 45.0
                                value_501 = value_503
                            value_504 = value_501
                            if not value_501:
                                value_505 = local_t2p_l55_88de113ff7_491
                                value_506 = value_505 == 46.0
                                value_504 = value_506
                            value_507 = not (value_504)
                            if value_507:
                                value_508 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                raise _Return(value_508)
                            else:
                                pass
                            value_509 = local_t2p_l54_0591951947_471
                            value_510 = value_509 + 1.0
                            local_t2p_l54_0591951947_471 = value_510
                        value_485()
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
                value_511 = local_t2p_l54_0591951947_471
                value_512 = local_t2p_l40_8779ef86a9_110
                value_513 = value_512 + 3.0
                value_514 = value_511 == value_513
                value_515 = value_514
                if not value_514:
                    value_516 = local_t2p_l54_0591951947_471
                    value_517 = local_t2p_l44_98e87f3811_197
                    value_518 = value_516 == value_517
                    value_515 = value_518
                if value_515:
                    value_519 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_519)
                else:
                    pass
                value_520 = local_t2p_l34_ff37ecc8ca_13
                if value_520 is None:
                    raise PortableFault(1, None)
                value_521 = value_520._value if not value_520._state else value_520.get()
                value_522 = local_t2p_l40_8779ef86a9_110
                value_523 = value_522 + 3.0
                value_524 = value_523
                if math.isnan(value_524):
                    value_524 = 0
                elif math.isinf(value_524):
                    value_524 = ((1 << 64) - 1) if value_524 > 0 else 0
                else:
                    value_524 = int(value_524)
                value_525 = int(value_524) & ((1 << 64) - 1)
                value_526 = local_t2p_l54_0591951947_471
                value_527 = value_526
                if math.isnan(value_527):
                    value_527 = 0
                elif math.isinf(value_527):
                    value_527 = ((1 << 64) - 1) if value_527 > 0 else 0
                else:
                    value_527 = int(value_527)
                value_528 = int(value_527) & ((1 << 64) - 1)
                if value_525 < 0 or value_528 < value_525 or value_528 > len(value_521.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_529 = bytearray()
                for value_530 in range(value_525, value_528):
                    value_531 = value_521.cells[value_530]
                    value_531 = value_531._value if not value_531._state else value_531.get()
                    if not (0 <= value_531 <= 65535) or int(value_531) != value_531:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_532 = int(value_531)
                    value_529.append(value_532 & 255)
                    value_529.append(value_532 >> 8)
                try:
                    value_533 = value_529.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l56_3eec12e389_533 = value_533
                value_535 = local_t2p_l56_3eec12e389_533
                value_536 = "http://" + value_535
                value_537 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_536, True)
                if value_537 is None:
                    raise PortableFault(1, None)
                value_538 = value_537._value if not value_537._state else value_537.get()
                value_539 = (value_538._fields[1].get() if value_538._addressed & (1 << 1) else value_538._fields[1])
                value_540 = local_t2p_l56_3eec12e389_533
                value_541 = value_539 != value_540
                if value_541:
                    value_542 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_542)
                else:
                    pass
                value_543 = local_t2p_l34_ff37ecc8ca_13
                if value_543 is None:
                    raise PortableFault(1, None)
                value_544 = value_543._value if not value_543._state else value_543.get()
                value_545 = local_t2p_l54_0591951947_471
                value_546 = value_545
                if math.isnan(value_546):
                    value_546 = 0
                elif math.isinf(value_546):
                    value_546 = ((1 << 64) - 1) if value_546 > 0 else 0
                else:
                    value_546 = int(value_546)
                value_547 = int(value_546) & ((1 << 64) - 1)
                value_548 = local_t2p_l44_98e87f3811_197
                value_549 = value_548
                if math.isnan(value_549):
                    value_549 = 0
                elif math.isinf(value_549):
                    value_549 = ((1 << 64) - 1) if value_549 > 0 else 0
                else:
                    value_549 = int(value_549)
                value_550 = int(value_549) & ((1 << 64) - 1)
                if value_547 < 0 or value_550 < value_547 or value_550 > len(value_544.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_551 = bytearray()
                for value_552 in range(value_547, value_550):
                    value_553 = value_544.cells[value_552]
                    value_553 = value_553._value if not value_553._state else value_553.get()
                    if not (0 <= value_553 <= 65535) or int(value_553) != value_553:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_554 = int(value_553)
                    value_551.append(value_554 & 255)
                    value_551.append(value_554 >> 8)
                try:
                    value_555 = value_551.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l57_b6d032597d_555 = value_555
                value_557 = local_t2p_l34_ff37ecc8ca_13
                value_558 = local_t2p_l54_0591951947_471
                value_559 = local_t2p_l44_98e87f3811_197
                value_560 = fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, value_557, value_558, value_559, True)
                value_561 = local_t2p_l57_b6d032597d_555
                value_562 = value_560 != value_561
                if value_562:
                    value_563 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                    raise _Return(value_563)
                else:
                    pass
                value_564 = local_t2p_l44_98e87f3811_197
                local_t2p_l58_6c79e4146d_564 = value_564
                while True:
                    value_566 = local_t2p_l58_6c79e4146d_564
                    value_567 = local_t2p_l45_43479e4ff3_200
                    value_568 = value_566 < value_567
                    value_569 = value_568
                    if not value_569:
                        break
                    try:
                        def value_570():
                            nonlocal local_t2p_l30_f4b3324412_0, local_t2p_l35_b2aa569bbd_14, local_t2p_l36_817f2a98e4_20, local_t2p_l40_8779ef86a9_110, local_t2p_l42_cf6373f4d7_188, local_t2p_l43_afdf41e8b9_194, local_t2p_l44_98e87f3811_197, local_t2p_l45_43479e4ff3_200, local_t2p_l47_e24738c294_271, local_t2p_l54_0591951947_471, local_t2p_l56_3eec12e389_533, local_t2p_l57_b6d032597d_555, local_t2p_l58_6c79e4146d_564
                            value_571 = local_t2p_l34_ff37ecc8ca_13
                            if value_571 is None:
                                raise PortableFault(1, None)
                            value_572 = value_571._value if not value_571._state else value_571.get()
                            value_573 = local_t2p_l58_6c79e4146d_564
                            value_574 = value_573
                            if math.isnan(value_574):
                                value_574 = 0
                            elif math.isinf(value_574):
                                value_574 = ((1 << 64) - 1) if value_574 > 0 else 0
                            else:
                                value_574 = int(value_574)
                            value_575 = int(value_574) & ((1 << 64) - 1)
                            if value_575 < 0 or value_575 >= len(value_572.cells):
                                raise PortableFault(1, None)
                            value_576 = value_572.cells[value_575]
                            value_576 = value_576._value if not value_576._state else value_576.get()
                            value_577 = value_576 == 39.0
                            if value_577:
                                value_578 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                raise _Return(value_578)
                            else:
                                pass
                        value_570()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_579():
                            nonlocal local_t2p_l30_f4b3324412_0, local_t2p_l35_b2aa569bbd_14, local_t2p_l36_817f2a98e4_20, local_t2p_l40_8779ef86a9_110, local_t2p_l42_cf6373f4d7_188, local_t2p_l43_afdf41e8b9_194, local_t2p_l44_98e87f3811_197, local_t2p_l45_43479e4ff3_200, local_t2p_l47_e24738c294_271, local_t2p_l54_0591951947_471, local_t2p_l56_3eec12e389_533, local_t2p_l57_b6d032597d_555, local_t2p_l58_6c79e4146d_564
                            value_580 = local_t2p_l58_6c79e4146d_564
                            value_581 = value_580 + 1.0
                            local_t2p_l58_6c79e4146d_564 = value_581
                        value_579()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_582 = local_t2p_l47_e24738c294_271
                value_583 = local_t2p_l56_3eec12e389_533
                value_584 = "//" + value_583
                value_585 = local_t2p_l57_b6d032597d_555
                value_586 = value_584 + value_585
                value_587 = value_582 + value_586
                local_t2p_l47_e24738c294_271 = value_587
        value_588 = local_t2p_l44_98e87f3811_197
        value_589 = local_t2p_l45_43479e4ff3_200
        value_590 = value_588 < value_589
        if value_590:
            value_591 = local_t2p_l47_e24738c294_271
            value_592 = local_t2p_l34_ff37ecc8ca_13
            value_593 = local_t2p_l44_98e87f3811_197
            value_594 = value_593 + 1.0
            value_595 = local_t2p_l45_43479e4ff3_200
            value_596 = local_t2p_l43_afdf41e8b9_194
            value_597 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_592, value_594, value_595, value_596, True)
            value_598 = "?" + value_597
            value_599 = value_591 + value_598
            local_t2p_l47_e24738c294_271 = value_599
        else:
            pass
        value_600 = local_t2p_l45_43479e4ff3_200
        value_601 = local_t2p_l34_ff37ecc8ca_13
        if value_601 is None:
            raise PortableFault(1, None)
        value_602 = value_601._value if not value_601._state else value_601.get()
        value_603 = len(value_602.cells)
        value_604 = int(value_603) & ((1 << 64) - 1)
        value_605 = float(value_604)
        value_606 = value_600 < value_605
        if value_606:
            value_607 = local_t2p_l47_e24738c294_271
            value_608 = local_t2p_l34_ff37ecc8ca_13
            value_609 = local_t2p_l45_43479e4ff3_200
            value_610 = value_609 + 1.0
            value_611 = local_t2p_l34_ff37ecc8ca_13
            if value_611 is None:
                raise PortableFault(1, None)
            value_612 = value_611._value if not value_611._state else value_611.get()
            value_613 = len(value_612.cells)
            value_614 = int(value_613) & ((1 << 64) - 1)
            value_615 = float(value_614)
            value_616 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_608, value_610, value_615, False, True)
            value_617 = "#" + value_616
            value_618 = value_607 + value_617
            local_t2p_l47_e24738c294_271 = value_618
        else:
            pass
        value_619 = local_t2p_l47_e24738c294_271
        raise _Return(value_619)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4 = False
def fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4(state, local_t2p_l59_1390630493_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
    global _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4, unit_6ec0dbd18efc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4 = True
    try:
        value_2 = local_t2p_l59_1390630493_0
        value_3 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_2, True, True)
        local_t2p_l60_9f8a8b22eb_3 = value_3
        value_5 = local_t2p_l60_9f8a8b22eb_3
        value_6 = value_5.encode('utf-16-le')
        def value_7(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_8 = value_7(value_6)
        local_t2p_l61_2f58a2b6a6_8 = _Cell(value_8)
        value_10 = local_t2p_l61_2f58a2b6a6_8
        value_11 = value_10
        local_t2p_l62_b3013a9588_11 = value_11
        local_t2p_l63_db453540ac_12 = True
        value_14 = local_t2p_l62_b3013a9588_11
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        local_t2p_l64_adcd6ff785_18 = value_18
        local_t2p_l65_f9c133897b_19 = 0.0
        while True:
            value_21 = local_t2p_l65_f9c133897b_19
            value_22 = local_t2p_l62_b3013a9588_11
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l62_b3013a9588_11
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l65_f9c133897b_19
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
                value_35 = value_34 < 32.0
                if value_35:
                    local_t2p_l63_db453540ac_12 = False
                else:
                    pass
                value_36 = local_t2p_l62_b3013a9588_11
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l65_f9c133897b_19
                value_39 = value_38
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_41 = value_37.cells[value_40]
                value_41 = value_41._value if not value_41._state else value_41.get()
                value_42 = value_41 == 0.0
                if value_42:
                    value_43 = local_t2p_l65_f9c133897b_19
                    local_t2p_l64_adcd6ff785_18 = value_43
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l65_f9c133897b_19
                value_45 = value_44 + 1.0
                local_t2p_l65_f9c133897b_19 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l63_db453540ac_12
        value_47 = not (value_46)
        if value_47:
            value_48 = local_t2p_l62_b3013a9588_11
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
            value_52 = local_t2p_l64_adcd6ff785_18
            value_53 = value_52
            if math.isnan(value_53):
                value_53 = 0
            elif math.isinf(value_53):
                value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
            else:
                value_53 = int(value_53)
            value_54 = int(value_53) & ((1 << 64) - 1)
            if value_51 < 0 or value_54 < value_51 or value_54 > len(value_49.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_55 = bytearray()
            for value_56 in range(value_51, value_54):
                value_57 = value_49.cells[value_56]
                value_57 = value_57._value if not value_57._state else value_57.get()
                if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_58 = int(value_57)
                value_55.append(value_58 & 255)
                value_55.append(value_58 >> 8)
            try:
                value_59 = value_55.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_60 = "Error processing argument at index 0, conversion failure from " + value_59
            value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_60, True)
        else:
            pass
        value_62 = local_t2p_l60_9f8a8b22eb_3
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e = False
def fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
    global _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e, unit_276a81d31fb4, unit_51fda80c043a, unit_6ec0dbd18efc, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e = True
    try:
        value_3 = local_t2p_l67_c324e1f797_1
        value_4 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_3, 0.0, True)
        value_5 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_4, False, True)
        local_t2p_l68_7c1e8a52bd_5 = value_5
        value_7 = local_t2p_l68_7c1e8a52bd_5
        value_8 = fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec(state, value_7, True)
        local_t2p_l69_b7c6e616fa_8 = value_8
        value_10 = local_t2p_l66_5e235f308e_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
        local_t2p_l70_df915044d4_12 = value_12
        value_14 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l71_410ee583b3_14 = value_14
        value_16 = local_t2p_l67_c324e1f797_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        local_t2p_l72_8a8b358134_17 = value_17
        local_t2p_l73_0c46b7f83c_18 = True
        local_t2p_l74_dfd2936577_19 = False
        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l75_8904cfc5f1_21 = _Cell(value_21)
        value_23 = local_t2p_l72_8a8b358134_17
        value_24 = value_23.tag
        value_25 = value_24 == 7
        if value_25:
            value_26 = None
            try:
                try:
                    value_28 = local_t2p_l72_8a8b358134_17
                    value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_28, "activate", True)
                    if value_29:
                        def value_30():
                            nonlocal local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_5, local_t2p_l69_b7c6e616fa_8, local_t2p_l73_0c46b7f83c_18, local_t2p_l74_dfd2936577_19
                            value_31 = local_t2p_l72_8a8b358134_17
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "activate", True)
                            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
                            local_t2p_l73_0c46b7f83c_18 = value_33
                        value_30()
                    else:
                        pass
                except _Thrown as value_27:
                    if value_27.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l76_7abea40ec6_33 = _Cell(value_27.value)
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
            value_35 = None
            try:
                try:
                    value_37 = local_t2p_l72_8a8b358134_17
                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "workingDirectory", True)
                except _Thrown as value_36:
                    if value_36.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l77_93acd82ba8_38 = _Cell(value_36.value)
                    else:
                        raise
            except BaseException as value_36:
                value_35 = value_36
            if not isinstance(value_35, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_35):
                        pass
                except BaseException as value_36:
                    value_35 = value_36
            if value_35 is not None:
                raise value_35
            value_40 = None
            try:
                try:
                    value_42 = local_t2p_l72_8a8b358134_17
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "logUsage", True)
                except _Thrown as value_41:
                    if value_41.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l78_74f2c69a00_43 = _Cell(value_41.value)
                        local_t2p_l74_dfd2936577_19 = True
                        value_45 = local_t2p_l78_74f2c69a00_43._value if not local_t2p_l78_74f2c69a00_43._state else local_t2p_l78_74f2c69a00_43.get()
                        local_t2p_l75_8904cfc5f1_21._value = value_45
                        local_t2p_l75_8904cfc5f1_21._state = 0
                    else:
                        raise
            except BaseException as value_41:
                value_40 = value_41
            if not isinstance(value_40, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_40):
                        pass
                except BaseException as value_41:
                    value_40 = value_41
            if value_40 is not None:
                raise value_40
        else:
            pass
        value_46 = local_t2p_l70_df915044d4_12
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
        value_49 = not (value_48)
        if value_49:
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron shell owner retired", True)
            raise _Return(value_50)
        else:
            pass
        local_t2p_l79_e582939d8a_50 = _Cell(False)
        value_52 = local_t2p_l70_df915044d4_12
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l71_410ee583b3_14
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l79_e582939d8a_50
        value_57 = _Cell(value_56)
        def value_58(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                value_61 = capture1._value if not capture1._state else capture1.get()
                value_62 = _Cell(value_61)
                value_63 = capture2._value if not capture2._state else capture2.get()
                value_64 = _Cell(value_63)
                return value_58(value_60, value_62, value_64)
            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af), (state, capture0, capture1, capture2,))
        value_65 = value_58(value_53, value_55, value_57)
        local_t2p_l80_57d75c6e32_65 = value_65
        value_67 = local_t2p_l69_b7c6e616fa_8
        value_68 = value_67 == ""
        if value_68:
            value_69 = local_t2p_l80_57d75c6e32_65
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69.invoke("Invalid URL")
        else:
            value_71 = local_t2p_l66_5e235f308e_0
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
            value_76 = local_t2p_l69_b7c6e616fa_8
            value_77 = local_t2p_l73_0c46b7f83c_18
            value_78 = local_t2p_l80_57d75c6e32_65
            if value_75 is None:
                raise PortableFault(1, None)
            value_79 = value_75.invoke(value_76, value_77, value_78)
        value_80 = local_t2p_l74_dfd2936577_19
        if value_80:
            value_81 = local_t2p_l75_8904cfc5f1_21._value if not local_t2p_l75_8904cfc5f1_21._state else local_t2p_l75_8904cfc5f1_21.get()
            value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_81, True)
            raise _Return(value_82)
        else:
            pass
        value_83 = local_t2p_l71_410ee583b3_14
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
        raise _Return(value_85)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff = False
def fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state):
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff"
    global _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l81_ac80d6242e_1 = value_1
        value_3 = local_t2p_l81_ac80d6242e_1
        value_4 = fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state)
        value_5 = Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(True)
        local_t2p_l82_620cd159b2_5 = _Cell(value_5)
        value_7 = local_t2p_l82_620cd159b2_5
        value_8 = value_7
        value_9 = Type_t2p_rt_electron_shell_ts_JsElectronShell_41080c8b77(value_3, value_4, True, value_8)
        local_t2p_l83_8862fa430a_9 = _Cell(value_9)
        value_11 = local_t2p_l83_8862fa430a_9
        value_12 = value_11
        local_t2p_l84_b80febd6a6_12 = value_12
        value_14 = [_Cell(item) for item in ("showItemInFolder", "openPath", "openExternal", "trashItem", "beep",)]
        value_15 = _Vector(value_14, 5)
        local_t2p_l85_d19e62c43f_15 = _Cell(value_15)
        value_17 = local_t2p_l85_d19e62c43f_15
        value_18 = value_17
        local_t2p_l86_e42fdd540d_18 = value_18
        local_t2p_l87_b8501ed3b0_19 = 0.0
        while True:
            value_21 = local_t2p_l87_b8501ed3b0_19
            value_22 = local_t2p_l86_e42fdd540d_18
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l86_e42fdd540d_18
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l87_b8501ed3b0_19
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
                local_t2p_l88_53a4f681e3_34 = value_34
                value_36 = local_t2p_l81_ac80d6242e_1
                value_37 = local_t2p_l88_53a4f681e3_34
                value_38 = local_t2p_l84_b80febd6a6_12
                value_39 = _Cell(value_38)
                value_40 = local_t2p_l88_53a4f681e3_34
                value_41 = _Cell(value_40)
                def value_42(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_43 = capture0._value if not capture0._state else capture0.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture1._value if not capture1._state else capture1.get()
                        value_46 = _Cell(value_45)
                        return value_42(value_44, value_46)
                    return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac), (state, capture0, capture1,))
                value_47 = value_42(value_39, value_41)
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "function () { [native code] }", True, True, value_47, True)
                value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, value_37, value_48, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l87_b8501ed3b0_19
                value_51 = value_50 + 1.0
                local_t2p_l87_b8501ed3b0_19 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l84_b80febd6a6_12
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48 = False
def fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
    global _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48 = True
    try:
        value_3 = local_t2p_l89_8ab40717a2_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cannot bind a retired Electron shell", True)
            return None
        else:
            pass
        value_8 = local_t2p_l89_8ab40717a2_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        local_t2p_l91_73f9084c56_10 = value_10
        value_12 = None
        try:
            value_14 = local_t2p_l89_8ab40717a2_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_13 = value_17
        except PortableFault as value_18:
            value_12 = value_18
            value_13 = None
        if value_12 is not None:
            raise value_12
        value_13._cell(0).value = False
        value_19 = None
        try:
            value_21 = local_t2p_l89_8ab40717a2_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l90_7eadb0def4_1
        if value_19 is not None:
            raise value_19
        value_20._cell(1).value = value_24
        value_25 = None
        try:
            value_27 = local_t2p_l89_8ab40717a2_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(True)
        local_t2p_l92_887e886a3b_30 = _Cell(value_30)
        value_32 = local_t2p_l92_887e886a3b_30
        value_33 = value_32
        if value_25 is not None:
            raise value_25
        value_26._cell(3).value = value_33
        value_34 = local_t2p_l91_73f9084c56_10
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4(state, local_t2p_l93_bae8f70828_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
    try:
        value_2 = local_t2p_l93_bae8f70828_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = not (value_4)
        if value_5:
            def value_6():
                def invoke():
                    return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b(state)
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b), (state, ))
            value_7 = value_6()
            return value_7
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l93_bae8f70828_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(2).value = False
        value_13 = None
        try:
            value_15 = local_t2p_l93_bae8f70828_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_14 = value_18
        except PortableFault as value_19:
            value_13 = value_19
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(0).value = False
        value_20 = local_t2p_l93_bae8f70828_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        local_t2p_l94_457d2acd90_22 = value_22
        value_24 = None
        try:
            value_26 = local_t2p_l93_bae8f70828_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_25 = value_27
        except PortableFault as value_28:
            value_24 = value_28
            value_25 = None
        value_29 = fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state)
        if value_24 is not None:
            raise value_24
        value_25._cell(1).value = value_29
        value_30 = local_t2p_l94_457d2acd90_22
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke():
                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a(state, capture0)
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a), (state, capture0,))
        value_35 = value_32(value_31)
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b(state, local_t2p_l95_83189293b8_0) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: shell.showItemInFolder requires its desktop reveal provider", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514 = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514 = True
    try:
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: shell.openExternal requires its desktop URL provider", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82(state) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
        local_t2p_l102_cfdbf1cea5_3 = local_t2p_l102_cfdbf1cea5_3._value if not local_t2p_l102_cfdbf1cea5_3._state else local_t2p_l102_cfdbf1cea5_3.get()
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af, unit_4d89f1d7a209, unit_8bbb157562b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af = True
    try:
        value_5 = local_t2p_l99_92f082e013_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = not (value_7)
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l101_11840e347f_2
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        if value_9:
            return None
        else:
            pass
        value_12 = local_t2p_l101_11840e347f_2
        if value_12 is None:
            raise PortableFault(1, None)
        value_12._value = True
        value_12._state = 0
        value_13 = local_t2p_l102_cfdbf1cea5_3
        value_14 = value_13 == ""
        if value_14:
            value_15 = local_t2p_l100_b145b592de_1
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
            value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_20 = _Cell(value_19)
            value_21 = _Vector([value_20], 1)
            local_t2p_l103_c6600a5705_21 = _Cell(value_21)
            value_23 = local_t2p_l103_c6600a5705_21
            value_24 = value_23
            value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_17, value_18, value_24, True)
        else:
            value_26 = local_t2p_l100_b145b592de_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
            value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_31 = local_t2p_l102_cfdbf1cea5_3
            value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_30, value_31, True)
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_33], 1)
            local_t2p_l104_7e36effbcb_34 = _Cell(value_34)
            value_36 = local_t2p_l104_7e36effbcb_34
            value_37 = value_36
            value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_29, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, local_t2p_l109_9cb708f1bd_4, local_t2p_l110_ea352cdc7a_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l110_ea352cdc7a_5 = local_t2p_l110_ea352cdc7a_5._value if not local_t2p_l110_ea352cdc7a_5._state else local_t2p_l110_ea352cdc7a_5.get()
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac = True
    try:
        value_7 = local_t2p_l106_ce297db04e_1
        value_8 = value_7 == "openExternal"
        if value_8:
            value_9 = local_t2p_l105_94afa48e74_0
            value_10 = local_t2p_l110_ea352cdc7a_5
            value_11 = fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e(state, value_9, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l106_ce297db04e_1
        value_13 = value_12 == "showItemInFolder"
        if value_13:
            value_14 = local_t2p_l110_ea352cdc7a_5
            value_15 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_14, 0.0, True)
            value_16 = fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4(state, value_15, True)
            local_t2p_l111_90fcc95819_16 = value_16
            value_18 = local_t2p_l105_94afa48e74_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
            value_21 = not (value_20)
            if value_21:
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron shell owner retired", True)
                return value_22
            else:
                pass
            value_23 = local_t2p_l105_94afa48e74_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
            value_28 = local_t2p_l111_90fcc95819_16
            if value_27 is None:
                raise PortableFault(1, None)
            value_29 = value_27.invoke(value_28)
            value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_30
        else:
            pass
        value_31 = local_t2p_l106_ce297db04e_1
        value_32 = "t2p: shell." + value_31
        value_33 = value_32 + " requires its native operation"
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_33, True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b(state) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a(state, local_t2p_l112_d2555c70f0_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
    try:
        value_2 = local_t2p_l112_d2555c70f0_0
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
