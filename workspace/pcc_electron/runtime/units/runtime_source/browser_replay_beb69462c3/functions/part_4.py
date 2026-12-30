# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c = False
def fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c, unit_767dd32693a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l4_683efe3e44_3 = _Cell(value_3)
        value_5 = local_t2p_l4_683efe3e44_3
        value_6 = value_5
        local_t2p_l5_b0cb50bf84_6 = value_6
        while True:
            value_8 = local_t2p_l5_b0cb50bf84_6
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = local_t2p_l3_4724bf89c3_1
            value_14 = value_12 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l3_4724bf89c3_1
                value_17 = local_t2p_l5_b0cb50bf84_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_16 - value_21
                local_t2p_l6_67104717c4_22 = value_22
                value_24 = local_t2p_l2_2f5406a576_0
                value_25 = local_t2p_l6_67104717c4_22
                value_26 = value_25 > 65536.0
                if value_26:
                    value_27 = 65536.0
                else:
                    value_28 = local_t2p_l6_67104717c4_22
                    value_27 = value_28
                value_29 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, value_24, value_27, True)
                local_t2p_l7_cf2c831fd4_29 = value_29
                value_31 = local_t2p_l7_cf2c831fd4_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33 != ""
                if value_34:
                    value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native document input failed", True)
                    value_36 = _Vector([], 0)
                    local_t2p_l8_73d7c64049_36 = _Cell(value_36)
                    value_38 = local_t2p_l8_73d7c64049_36
                    value_39 = value_38
                    return value_39
                else:
                    pass
                value_40 = local_t2p_l7_cf2c831fd4_29
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[9].get() if value_41._addressed & (1 << 9) else value_41._fields[9])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = len(value_43.cells)
                value_45 = int(value_44) & ((1 << 64) - 1)
                value_46 = float(value_45)
                value_47 = value_46 == 0.0
                if value_47:
                    value_48 = local_t2p_l5_b0cb50bf84_6
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_52 != 0.0
                    if value_53:
                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: truncated native document input", True)
                    else:
                        pass
                    value_55 = _Vector([], 0)
                    local_t2p_l9_48b1474cb7_55 = _Cell(value_55)
                    value_57 = local_t2p_l9_48b1474cb7_55
                    value_58 = value_57
                    return value_58
                else:
                    pass
                local_t2p_l10_bfb1783f2d_58 = 0.0
                while True:
                    value_60 = local_t2p_l10_bfb1783f2d_58
                    value_61 = local_t2p_l7_cf2c831fd4_29
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[9].get() if value_62._addressed & (1 << 9) else value_62._fields[9])
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = len(value_64.cells)
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    value_67 = float(value_66)
                    value_68 = value_60 < value_67
                    value_69 = value_68
                    if not value_69:
                        break
                    try:
                        value_70 = local_t2p_l5_b0cb50bf84_6
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_72 = local_t2p_l7_cf2c831fd4_29
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72._value if not value_72._state else value_72.get()
                        value_74 = (value_73._fields[9].get() if value_73._addressed & (1 << 9) else value_73._fields[9])
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = local_t2p_l10_bfb1783f2d_58
                        value_77 = value_76
                        if math.isnan(value_77):
                            value_77 = 0
                        elif math.isinf(value_77):
                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                        else:
                            value_77 = int(value_77)
                        value_78 = int(value_77) & ((1 << 64) - 1)
                        if value_78 < 0 or value_78 >= len(value_75.cells):
                            raise PortableFault(1, None)
                        value_79 = value_75.cells[value_78]
                        value_79 = value_79._value if not value_79._state else value_79.get()
                        value_80 = value_71.capacity
                        try:
                            value_71.cells.append(_Cell(value_79))
                            value_81 = len(value_71.cells)
                            value_71.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                            if value_71.capacity != value_80:
                                value_71.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_82 = local_t2p_l10_bfb1783f2d_58
                        value_83 = value_82 + 1.0
                        local_t2p_l10_bfb1783f2d_58 = value_83
                    except _Continue:
                        continue
                    except _Break:
                        break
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
        value_84 = local_t2p_l5_b0cb50bf84_6
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3 = False
def fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3(state, local_t2p_l143_6d81c35155_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3 = True
    try:
        value_2 = local_t2p_l143_6d81c35155_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l144_afba9a0f90_6 = value_6
        value_8 = local_t2p_l144_afba9a0f90_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        value_11 = value_10 == 0.0
        if value_11:
            return False
        else:
            pass
        value_12 = local_t2p_l144_afba9a0f90_6
        value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_12, 0.0, "html", True)
        local_t2p_l145_0cd52f4c23_13 = value_13
        value_15 = local_t2p_l145_0cd52f4c23_13
        value_16 = value_15 < 0.0
        if value_16:
            value_18 = -(1.0)
            value_17 = value_18
        else:
            value_19 = local_t2p_l144_afba9a0f90_6
            value_20 = local_t2p_l145_0cd52f4c23_13
            value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_19, value_20, "body", True)
            value_17 = value_21
        local_t2p_l146_e0c98ecf34_21 = value_17
        value_23 = local_t2p_l146_e0c98ecf34_21
        value_24 = value_23 < 0.0
        if value_24:
            return False
        else:
            pass
        local_t2p_l147_f90dc91665_24 = 0.0
        while True:
            value_26 = local_t2p_l147_f90dc91665_24
            value_27 = local_t2p_l144_afba9a0f90_6
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_26 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l144_afba9a0f90_6
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l147_f90dc91665_24
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_39.cells):
                    raise PortableFault(1, None)
                value_43 = value_39.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                local_t2p_l148_6d4368a803_43 = value_43
                value_45 = local_t2p_l148_6d4368a803_43
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = value_47 != "#text"
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l148_6d4368a803_43
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                    value_53 = value_52 != "img"
                    value_49 = value_53
                value_54 = value_49
                if value_49:
                    value_55 = local_t2p_l148_6d4368a803_43
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                    value_58 = value_57 != "svg"
                    value_54 = value_58
                if value_54:
                    raise _Continue()
                else:
                    pass
                value_59 = local_t2p_l148_6d4368a803_43
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                value_62 = value_61 == "#text"
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l148_6d4368a803_43
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                    value_67 = value_66 == ""
                    value_63 = value_67
                if value_63:
                    raise _Continue()
                else:
                    pass
                value_68 = local_t2p_l148_6d4368a803_43
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                local_t2p_l149_a3697c3e83_70 = value_70
                while True:
                    value_72 = local_t2p_l149_a3697c3e83_70
                    value_73 = value_72 > 0.0
                    value_74 = value_73
                    if value_73:
                        value_75 = local_t2p_l149_a3697c3e83_70
                        value_76 = local_t2p_l146_e0c98ecf34_21
                        value_77 = value_75 != value_76
                        value_74 = value_77
                    value_78 = value_74
                    if not value_78:
                        break
                    try:
                        value_79 = local_t2p_l144_afba9a0f90_6
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_83 = local_t2p_l149_a3697c3e83_70
                        value_84 = value_83
                        if math.isnan(value_84):
                            value_84 = 0
                        elif math.isinf(value_84):
                            value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                        else:
                            value_84 = int(value_84)
                        value_85 = int(value_84) & ((1 << 64) - 1)
                        if value_85 < 0 or value_85 >= len(value_82.cells):
                            raise PortableFault(1, None)
                        value_86 = value_82.cells[value_85]
                        value_86 = value_86._value if not value_86._state else value_86.get()
                        local_t2p_l150_e87f8ce08f_86 = value_86
                        value_88 = local_t2p_l150_e87f8ce08f_86
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        value_91 = value_90 == "script"
                        value_92 = value_91
                        if not value_91:
                            value_93 = local_t2p_l150_e87f8ce08f_86
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93._value if not value_93._state else value_93.get()
                            value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                            value_96 = value_95 == "style"
                            value_92 = value_96
                        value_97 = value_92
                        if not value_92:
                            value_98 = local_t2p_l150_e87f8ce08f_86
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                            value_101 = value_100 == "template"
                            value_97 = value_101
                        value_102 = value_97
                        if not value_97:
                            value_103 = local_t2p_l144_afba9a0f90_6
                            value_104 = local_t2p_l149_a3697c3e83_70
                            value_105 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_103, value_104, "hidden", True)
                            value_106 = value_105.tag
                            value_107 = value_106 != 1
                            value_102 = value_107
                        if value_102:
                            raise _Break()
                        else:
                            pass
                        value_108 = local_t2p_l150_e87f8ce08f_86
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108._value if not value_108._state else value_108.get()
                        value_110 = (value_109._fields[5].get() if value_109._addressed & (1 << 5) else value_109._fields[5])
                        local_t2p_l149_a3697c3e83_70 = value_110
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
                value_111 = local_t2p_l149_a3697c3e83_70
                value_112 = local_t2p_l146_e0c98ecf34_21
                value_113 = value_111 == value_112
                if value_113:
                    value_114 = local_t2p_l148_6d4368a803_43
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114._value if not value_114._state else value_114.get()
                    value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                    value_117 = value_116 != "#text"
                    if value_117:
                        return True
                    else:
                        pass
                    value_118 = local_t2p_l148_6d4368a803_43
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = (value_119._fields[4].get() if value_119._addressed & (1 << 4) else value_119._fields[4])
                    value_121 = value_120.encode('utf-16-le')
                    def value_122(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_123 = value_122(value_121)
                    local_t2p_l151_9fc4f6207a_123 = _Cell(value_123)
                    value_125 = local_t2p_l151_9fc4f6207a_123
                    value_126 = value_125
                    local_t2p_l152_3241db987f_126 = value_126
                    local_t2p_l153_32630c5be0_127 = 0.0
                    while True:
                        value_129 = local_t2p_l153_32630c5be0_127
                        value_130 = local_t2p_l152_3241db987f_126
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130._value if not value_130._state else value_130.get()
                        value_132 = len(value_131.cells)
                        value_133 = int(value_132) & ((1 << 64) - 1)
                        value_134 = float(value_133)
                        value_135 = value_129 < value_134
                        value_136 = value_135
                        if not value_136:
                            break
                        try:
                            value_137 = local_t2p_l152_3241db987f_126
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137._value if not value_137._state else value_137.get()
                            value_139 = local_t2p_l153_32630c5be0_127
                            value_140 = value_139
                            if math.isnan(value_140):
                                value_140 = 0
                            elif math.isinf(value_140):
                                value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                            else:
                                value_140 = int(value_140)
                            value_141 = int(value_140) & ((1 << 64) - 1)
                            if value_141 < 0 or value_141 >= len(value_138.cells):
                                raise PortableFault(1, None)
                            value_142 = value_138.cells[value_141]
                            value_142 = value_142._value if not value_142._state else value_142.get()
                            value_143 = value_142 != 9.0
                            value_144 = value_143
                            if value_143:
                                value_145 = local_t2p_l152_3241db987f_126
                                if value_145 is None:
                                    raise PortableFault(1, None)
                                value_146 = value_145._value if not value_145._state else value_145.get()
                                value_147 = local_t2p_l153_32630c5be0_127
                                value_148 = value_147
                                if math.isnan(value_148):
                                    value_148 = 0
                                elif math.isinf(value_148):
                                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                else:
                                    value_148 = int(value_148)
                                value_149 = int(value_148) & ((1 << 64) - 1)
                                if value_149 < 0 or value_149 >= len(value_146.cells):
                                    raise PortableFault(1, None)
                                value_150 = value_146.cells[value_149]
                                value_150 = value_150._value if not value_150._state else value_150.get()
                                value_151 = value_150 != 10.0
                                value_144 = value_151
                            value_152 = value_144
                            if value_144:
                                value_153 = local_t2p_l152_3241db987f_126
                                if value_153 is None:
                                    raise PortableFault(1, None)
                                value_154 = value_153._value if not value_153._state else value_153.get()
                                value_155 = local_t2p_l153_32630c5be0_127
                                value_156 = value_155
                                if math.isnan(value_156):
                                    value_156 = 0
                                elif math.isinf(value_156):
                                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                else:
                                    value_156 = int(value_156)
                                value_157 = int(value_156) & ((1 << 64) - 1)
                                if value_157 < 0 or value_157 >= len(value_154.cells):
                                    raise PortableFault(1, None)
                                value_158 = value_154.cells[value_157]
                                value_158 = value_158._value if not value_158._state else value_158.get()
                                value_159 = value_158 != 12.0
                                value_152 = value_159
                            value_160 = value_152
                            if value_152:
                                value_161 = local_t2p_l152_3241db987f_126
                                if value_161 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_161._value if not value_161._state else value_161.get()
                                value_163 = local_t2p_l153_32630c5be0_127
                                value_164 = value_163
                                if math.isnan(value_164):
                                    value_164 = 0
                                elif math.isinf(value_164):
                                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                else:
                                    value_164 = int(value_164)
                                value_165 = int(value_164) & ((1 << 64) - 1)
                                if value_165 < 0 or value_165 >= len(value_162.cells):
                                    raise PortableFault(1, None)
                                value_166 = value_162.cells[value_165]
                                value_166 = value_166._value if not value_166._state else value_166.get()
                                value_167 = value_166 != 13.0
                                value_160 = value_167
                            value_168 = value_160
                            if value_160:
                                value_169 = local_t2p_l152_3241db987f_126
                                if value_169 is None:
                                    raise PortableFault(1, None)
                                value_170 = value_169._value if not value_169._state else value_169.get()
                                value_171 = local_t2p_l153_32630c5be0_127
                                value_172 = value_171
                                if math.isnan(value_172):
                                    value_172 = 0
                                elif math.isinf(value_172):
                                    value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                else:
                                    value_172 = int(value_172)
                                value_173 = int(value_172) & ((1 << 64) - 1)
                                if value_173 < 0 or value_173 >= len(value_170.cells):
                                    raise PortableFault(1, None)
                                value_174 = value_170.cells[value_173]
                                value_174 = value_174._value if not value_174._state else value_174.get()
                                value_175 = value_174 != 32.0
                                value_168 = value_175
                            if value_168:
                                def value_176():
                                    nonlocal local_t2p_l143_6d81c35155_0, local_t2p_l145_0cd52f4c23_13, local_t2p_l146_e0c98ecf34_21, local_t2p_l147_f90dc91665_24, local_t2p_l149_a3697c3e83_70, local_t2p_l153_32630c5be0_127
                                    raise _Return(True)
                                value_176()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_177 = local_t2p_l153_32630c5be0_127
                            value_178 = value_177 + 1.0
                            local_t2p_l153_32630c5be0_127 = value_178
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_179 = local_t2p_l147_f90dc91665_24
                value_180 = value_179 + 1.0
                local_t2p_l147_f90dc91665_24 = value_180
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
        local_t2p_l156_cfe87aebb9_2 = local_t2p_l156_cfe87aebb9_2._value if not local_t2p_l156_cfe87aebb9_2._state else local_t2p_l156_cfe87aebb9_2.get()
        local_t2p_l157_50fb04dc1b_3 = local_t2p_l157_50fb04dc1b_3._value if not local_t2p_l157_50fb04dc1b_3._state else local_t2p_l157_50fb04dc1b_3.get()
        local_t2p_l158_d72a5b5a82_4 = local_t2p_l158_d72a5b5a82_4._value if not local_t2p_l158_d72a5b5a82_4._state else local_t2p_l158_d72a5b5a82_4.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6, unit_2df50d0e8abb, unit_53e69988cd49, unit_85441b2ce661, unit_978244ecfe9e, unit_b534c5afe96c, unit_bf1fa2fbb3cc, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6 = True
    try:
        value_6 = local_t2p_l154_d6377fcd0c_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l159_6525af1b89_8 = value_8
        value_10 = local_t2p_l159_6525af1b89_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[13].get() if value_11._addressed & (1 << 13) else value_11._fields[13])
        value_13 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_12, True)
        local_t2p_l160_dba3228c45_13 = 0.0
        local_t2p_l161_56399994a4_14 = False
        local_t2p_l162_8080691cd2_15 = False
        value_17 = local_t2p_l158_d72a5b5a82_4
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l157_50fb04dc1b_3
            value_18 = value_19
        value_20 = value_18
        if value_18:
            value_21 = local_t2p_l159_6525af1b89_8
            value_22 = fn_t2p_rt_browser_replay_ts_hasInitialConte_56c997d2c3(state, value_21, True)
            value_20 = value_22
        if value_20:
            value_23 = local_t2p_l156_cfe87aebb9_2
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23.invoke()
        else:
            pass
        value_25 = local_t2p_l157_50fb04dc1b_3
        if value_25:
            value_26 = None
            try:
                value_28 = local_t2p_l159_6525af1b89_8
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[15].get() if value_29._addressed & (1 << 15) else value_29._fields[15])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_27 = value_31
            except PortableFault as value_32:
                value_26 = value_32
                value_27 = None
            value_33 = local_t2p_l156_cfe87aebb9_2
            value_34 = _Cell(value_33)
            value_35 = local_t2p_l159_6525af1b89_8
            value_36 = _Cell(value_35)
            def value_37(capture0, capture1):
                def invoke():
                    return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_163da09ace(state, capture0, capture1)
                def clone():
                    value_38 = capture0._value if not capture0._state else capture0.get()
                    value_39 = value_38.clone() if value_38 is not None else None
                    value_40 = _Cell(value_39)
                    value_41 = capture1._value if not capture1._state else capture1.get()
                    value_42 = _Cell(value_41)
                    return value_37(value_40, value_42)
                return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_163da09ace, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_163da09ace), (state, capture0, capture1,))
            value_43 = value_37(value_34, value_36)
            if value_26 is not None:
                raise value_26
            value_27._cell(0).value = value_43
        else:
            pass
        while True:
            value_44 = True
            if not value_44:
                break
            try:
                value_45 = local_t2p_l155_a896252f35_1
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.invoke()
                if value_46:
                    local_t2p_l161_56399994a4_14 = True
                else:
                    value_47 = local_t2p_l154_d6377fcd0c_0
                    value_48 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, value_47, True)
                    value_49 = not (value_48)
                    if value_49:
                        value_50 = local_t2p_l157_50fb04dc1b_3
                        value_51 = value_50
                        if value_50:
                            value_52 = local_t2p_l161_56399994a4_14
                            value_51 = value_52
                        value_53 = value_51
                        if value_51:
                            value_54 = local_t2p_l162_8080691cd2_15
                            value_55 = not (value_54)
                            value_53 = value_55
                        value_56 = value_53
                        if value_53:
                            value_57 = local_t2p_l159_6525af1b89_8
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57._value if not value_57._state else value_57.get()
                            value_59 = (value_58._fields[5].get() if value_58._addressed & (1 << 5) else value_58._fields[5])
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
                            value_66 = value_65 > 0.0
                            value_56 = value_66
                        if value_56:
                            value_67 = local_t2p_l156_cfe87aebb9_2
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.invoke()
                            local_t2p_l162_8080691cd2_15 = True
                        else:
                            pass
                        value_69 = local_t2p_l154_d6377fcd0c_0
                        value_70 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_69, True)
                        value_71 = not (value_70)
                        if value_71:
                            raise _Break()
                        else:
                            pass
                    else:
                        pass
                value_72 = local_t2p_l160_dba3228c45_13
                value_73 = value_72 + 1.0
                local_t2p_l160_dba3228c45_13 = value_73
                value_74 = local_t2p_l160_dba3228c45_13
                value_75 = value_74 > 1024.0
                if value_75:
                    value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser startup did not settle within its task budget", True)
                    return None
                else:
                    pass
                value_77 = local_t2p_l159_6525af1b89_8
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[13].get() if value_78._addressed & (1 << 13) else value_78._fields[13])
                value_80 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_79, True)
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
        value_81 = local_t2p_l159_6525af1b89_8
        value_82 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e(state, value_81, True)
        value_83 = local_t2p_l159_6525af1b89_8
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[13].get() if value_84._addressed & (1 << 13) else value_84._fields[13])
        if value_85 is None:
            raise PortableFault(1, None)
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = len(value_88.cells)
        value_90 = int(value_89) & ((1 << 64) - 1)
        value_91 = float(value_90)
        value_92 = value_91 > 0.0
        if value_92:
            value_93 = local_t2p_l159_6525af1b89_8
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = (value_94._fields[13].get() if value_94._addressed & (1 << 13) else value_94._fields[13])
            value_96 = local_t2p_l159_6525af1b89_8
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = (value_97._fields[11].get() if value_97._addressed & (1 << 11) else value_97._fields[11])
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100.invoke()
            value_102 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, value_95, value_101, True)
        else:
            pass
        value_103 = local_t2p_l159_6525af1b89_8
        value_104 = unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9(state, value_103, True)
        value_105 = None
        try:
            value_107 = local_t2p_l159_6525af1b89_8
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_109 = (value_108._fields[15].get() if value_108._addressed & (1 << 15) else value_108._fields[15])
            if value_109 is None:
                raise PortableFault(1, None)
            value_110 = value_109._value if not value_109._state else value_109.get()
            value_106 = value_110
        except PortableFault as value_111:
            value_105 = value_111
            value_106 = None
        def value_112():
            def invoke():
                return unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_34b2de9253(state)
            def clone():
                return value_112()
            return _Function(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_34b2de9253, invoke, clone, state._function_code(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_34b2de9253), (state, ))
        value_113 = value_112()
        if value_105 is not None:
            raise value_105
        value_106._cell(0).value = value_113
        value_114 = local_t2p_l156_cfe87aebb9_2
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114.invoke()
        value_116 = local_t2p_l158_d72a5b5a82_4
        value_117 = not (value_116)
        value_118 = value_117
        if value_117:
            value_119 = local_t2p_l159_6525af1b89_8
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = (value_120._fields[13].get() if value_120._addressed & (1 << 13) else value_120._fields[13])
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = len(value_124.cells)
            value_126 = int(value_125) & ((1 << 64) - 1)
            value_127 = float(value_126)
            value_128 = value_127 > 0.0
            value_118 = value_128
        if value_118:
            value_129 = local_t2p_l159_6525af1b89_8
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = (value_130._fields[13].get() if value_130._addressed & (1 << 13) else value_130._fields[13])
            value_132 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_131, 50.0, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_installOperatio_027513963c = False
def fn_t2p_rt_browser_replay_ts_installOperatio_027513963c(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_installOperatio_027513963c"
    global _linked_fn_t2p_rt_browser_replay_ts_installOperatio_027513963c, unit_85441b2ce661
    if not _linked_fn_t2p_rt_browser_replay_ts_installOperatio_027513963c:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        _linked_fn_t2p_rt_browser_replay_ts_installOperatio_027513963c = True
    try:
        def value_1():
            def invoke(argument0):
                return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_499f7d7f48(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_499f7d7f48, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_499f7d7f48), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value
