# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f64696374696f6e6172795f7473_s44696374696f6e61727957616c6b5f313933"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(0)

    @property
    def _slot_remaining_43e3ece73f(self):
        return self._cell(1)

_linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = False
def fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    global _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = True
    try:
        value_4 = local_t2p_l2_2f5406a576_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = value_6 <= 0.0
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dictionary exceeds the selected traversal budget", True)
            raise _Return(value_8)
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l2_2f5406a576_2
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l2_2f5406a576_2
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        value_17 = value_16 - 1.0
        if value_9 is not None:
            raise value_9
        value_10._cell(1).value = value_17
        value_18 = None
        try:
            try:
                value_20 = local_t2p_l0_f2d30b3280_0
                value_21 = local_t2p_l1_135d58562b_1
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21, True)
                raise _Return(value_22)
            except _Thrown as value_19:
                if value_19.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3_4724bf89c3_22 = _Cell(value_19.value)
                    value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    raise _Return(value_24)
                else:
                    raise
        except BaseException as value_19:
            value_18 = value_19
        if not isinstance(value_18, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_18):
                    pass
            except BaseException as value_19:
                value_18 = value_19
        if value_18 is not None:
            raise value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = False
def fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
        local_t2p_l6_67104717c4_2 = local_t2p_l6_67104717c4_2._value if not local_t2p_l6_67104717c4_2._state else local_t2p_l6_67104717c4_2.get()
        local_t2p_l7_cf2c831fd4_3 = local_t2p_l7_cf2c831fd4_3._value if not local_t2p_l7_cf2c831fd4_3._state else local_t2p_l7_cf2c831fd4_3.get()
    global _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = True
    try:
        value_5 = local_t2p_l4_683efe3e44_0
        value_6 = value_5.tag
        value_7 = value_6 != 7
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l4_683efe3e44_0
            value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
            value_11 = value_10 == "function"
            value_8 = value_11
        if value_8:
            raise _Return(None)
        else:
            pass
        local_t2p_l8_73d7c64049_11 = 0.0
        while True:
            value_13 = local_t2p_l8_73d7c64049_11
            value_14 = local_t2p_l7_cf2c831fd4_3
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_13 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l4_683efe3e44_0
                value_24 = local_t2p_l7_cf2c831fd4_3
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l8_73d7c64049_11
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
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_31, True)
                if value_32:
                    raise _Return(None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_33 = local_t2p_l8_73d7c64049_11
                value_34 = value_33 + 1.0
                local_t2p_l8_73d7c64049_11 = value_34
            except _Continue:
                continue
            except _Break:
                break
        value_35 = local_t2p_l7_cf2c831fd4_3
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = len(value_38.cells)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = float(value_40)
        value_42 = value_41 >= 64.0
        if value_42:
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dictionary exceeds the selected nesting depth", True)
            raise _Return(None)
        else:
            pass
        value_44 = local_t2p_l7_cf2c831fd4_3
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = local_t2p_l4_683efe3e44_0
        value_49 = value_47.capacity
        try:
            value_47.cells.append(_Cell(value_48))
            value_50 = len(value_47.cells)
            value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
            if value_47.capacity != value_49:
                value_47.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_51 = None
        try:
            try:
                value_53 = local_t2p_l4_683efe3e44_0
                if value_53.tag != 7:
                    raise PortableFault(1, None)
                value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                value_57 = _storage._copy_f170232bf178d6(value_56, False)
                local_t2p_l9_48b1474cb7_57 = value_57
                value_59 = local_t2p_l9_48b1474cb7_57
                value_60 = _storage._read_tag_f170232bf178d6(value_59, None)
                value_61 = value_60 == 3
                if value_61:
                    def value_62():
                        nonlocal local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3
                        local_t2p_l10_bfb1783f2d_62 = 0.0
                        while True:
                            value_64 = local_t2p_l10_bfb1783f2d_62
                            value_65 = local_t2p_l4_683efe3e44_0
                            value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_65, True)
                            value_67 = value_64 < value_66
                            value_68 = value_67
                            if not value_68:
                                break
                            try:
                                value_69 = local_t2p_l4_683efe3e44_0
                                value_70 = local_t2p_l10_bfb1783f2d_62
                                local_t2p_l11_3de17e38ad_70 = value_70
                                value_72 = local_t2p_l11_3de17e38ad_70
                                value_73 = value_72 == 0.0
                                if value_73:
                                    value_74 = "0"
                                else:
                                    value_75 = local_t2p_l11_3de17e38ad_70
                                    value_76 = _t2p_float_text(value_75, 64, "Decimal")
                                    value_74 = value_76
                                value_77 = value_74
                                value_78 = "" + value_77
                                value_79 = local_t2p_l7_cf2c831fd4_3
                                value_80 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_69, value_78, value_79, True)
                                value_81 = local_t2p_l5_b0cb50bf84_1
                                value_82 = local_t2p_l7_cf2c831fd4_3
                                value_83 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_80, value_81, False, value_82, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_84 = local_t2p_l10_bfb1783f2d_62
                                value_85 = value_84 + 1.0
                                local_t2p_l10_bfb1783f2d_62 = value_85
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_62()
                    raise _Return(None)
                else:
                    pass
                value_86 = local_t2p_l9_48b1474cb7_57
                value_87 = _storage._read_tag_f170232bf178d6(value_86, None)
                value_88 = value_87 != 0
                if value_88:
                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dictionary object needs its native V8 value conversion", True)
                    raise _Return(None)
                else:
                    pass
                value_90 = local_t2p_l4_683efe3e44_0
                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_90, True)
                local_t2p_l12_ce5cecb714_91 = value_91
                local_t2p_l13_7c5e0b83ce_92 = 0.0
                while True:
                    value_94 = local_t2p_l13_7c5e0b83ce_92
                    value_95 = local_t2p_l12_ce5cecb714_91
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = len(value_96.cells)
                    value_98 = int(value_97) & ((1 << 64) - 1)
                    value_99 = float(value_98)
                    value_100 = value_94 < value_99
                    value_101 = value_100
                    if not value_101:
                        break
                    try:
                        def value_102():
                            nonlocal local_t2p_l13_7c5e0b83ce_92, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3
                            value_103 = local_t2p_l12_ce5cecb714_91
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103._value if not value_103._state else value_103.get()
                            value_105 = local_t2p_l13_7c5e0b83ce_92
                            value_106 = value_105
                            if math.isnan(value_106):
                                value_106 = 0
                            elif math.isinf(value_106):
                                value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                            else:
                                value_106 = int(value_106)
                            value_107 = int(value_106) & ((1 << 64) - 1)
                            if value_107 < 0 or value_107 >= len(value_104.cells):
                                raise PortableFault(1, None)
                            value_108 = value_104.cells[value_107]
                            value_108 = value_108._value if not value_108._state else value_108.get()
                            local_t2p_l14_1e0578a88a_108 = value_108
                            value_110 = local_t2p_l4_683efe3e44_0
                            value_111 = local_t2p_l14_1e0578a88a_108
                            value_112 = local_t2p_l7_cf2c831fd4_3
                            value_113 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_110, value_111, value_112, True)
                            local_t2p_l15_c11a0aeb31_113 = value_113
                            value_115 = local_t2p_l6_67104717c4_2
                            value_116 = value_115
                            if value_115:
                                value_117 = local_t2p_l15_c11a0aeb31_113
                                value_118 = value_117.tag
                                value_119 = value_118 == 4
                                value_120 = value_119
                                if not value_119:
                                    value_121 = local_t2p_l15_c11a0aeb31_113
                                    value_122 = value_121.tag
                                    value_123 = value_122 == 2
                                    value_120 = value_123
                                value_124 = value_120
                                if not value_120:
                                    value_125 = local_t2p_l15_c11a0aeb31_113
                                    value_126 = value_125.tag
                                    value_127 = value_126 == 3
                                    value_124 = value_127
                                value_128 = value_124
                                if not value_124:
                                    value_129 = local_t2p_l15_c11a0aeb31_113
                                    value_130 = value_129.tag
                                    value_131 = value_130 == 1
                                    value_128 = value_131
                                value_116 = value_128
                            if value_116:
                                value_132 = local_t2p_l5_b0cb50bf84_1
                                value_133 = local_t2p_l14_1e0578a88a_108
                                value_134 = local_t2p_l15_c11a0aeb31_113
                                value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_132, value_133, value_134, True)
                            else:
                                pass
                            value_136 = local_t2p_l15_c11a0aeb31_113
                            value_137 = local_t2p_l5_b0cb50bf84_1
                            value_138 = local_t2p_l7_cf2c831fd4_3
                            value_139 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_136, value_137, False, value_138, True)
                        value_102()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_140():
                            nonlocal local_t2p_l13_7c5e0b83ce_92, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3
                            value_141 = local_t2p_l13_7c5e0b83ce_92
                            value_142 = value_141 + 1.0
                            local_t2p_l13_7c5e0b83ce_92 = value_142
                        value_140()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_52:
                raise
        except BaseException as value_52:
            value_51 = value_52
        if not isinstance(value_51, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_51):
                    value_143 = local_t2p_l7_cf2c831fd4_3
                    if value_143 is None:
                        raise PortableFault(1, None)
                    value_144 = value_143._value if not value_143._state else value_143.get()
                    value_145 = (value_144._fields[0].get() if value_144._addressed & (1 << 0) else value_144._fields[0])
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145._value if not value_145._state else value_145.get()
                    value_147 = len(value_146.cells)
                    value_148 = int(value_147) & ((1 << 64) - 1)
                    value_149 = value_148 > 0
                    if value_149:
                        value_150 = local_t2p_l7_cf2c831fd4_3
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150._value if not value_150._state else value_150.get()
                        value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                        value_153 = local_t2p_l7_cf2c831fd4_3
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153._value if not value_153._state else value_153.get()
                        value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155._value if not value_155._state else value_155.get()
                        value_157 = len(value_156.cells)
                        value_158 = int(value_157) & ((1 << 64) - 1)
                        value_159 = value_158 - 1
                        value_160 = int(value_159) & ((1 << 64) - 1)
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_161 = value_152._value if not value_152._state else value_152.get()
                        if value_160 < 0 or value_160 > len(value_161.cells):
                            raise PortableFault(1, None)
                        for value_162 in value_161.cells[value_160:]:
                            value_162.clear()
                        del value_161.cells[value_160:]
                    else:
                        pass
            except BaseException as value_52:
                value_51 = value_52
        if value_51 is not None:
            raise value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = False
def fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, local_t2p_l16_0ee134e0ea_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
    global _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = True
    try:
        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4, True)
        local_t2p_l17_abcbcd630c_5 = value_5
        value_7 = local_t2p_l16_0ee134e0ea_0
        value_8 = local_t2p_l17_abcbcd630c_5
        value_9 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_9 = _Cell(value_9)
        value_11 = local_t2p_l18_8601e4b9fd_9
        value_12 = value_11
        value_13 = Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(value_12, 65536.0)
        local_t2p_l19_4c1a73dcb3_13 = _Cell(value_13)
        value_15 = local_t2p_l19_4c1a73dcb3_13
        value_16 = value_15
        value_17 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_7, value_8, True, value_16, True)
        value_18 = local_t2p_l17_abcbcd630c_5
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
