# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636343639363337343639366636653631373237393566373437335f73343436393633373436393666366536313732373935373631366336623566333133393333"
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
def fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, local_t2p_l12025_6a07e2649a_0, local_t2p_l12026_da3051e23e_1, local_t2p_l12027_7763934226_2):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e"
    global _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e = True
    with state._heap.frame(state, (local_t2p_l12025_6a07e2649a_0, local_t2p_l12026_da3051e23e_1, local_t2p_l12027_7763934226_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12027_7763934226_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                value_7 = value_6 <= 0.0
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: Electron dictionary exceeds the selected traversal budget")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                        raise _Return(value_9)
                else:
                    pass
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l12027_7763934226_2.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l12027_7763934226_2.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = value_17 - 1.0
                if value_10 is not None:
                    raise value_10
                value_11._cell(1).value = value_18
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_19 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l12025_6a07e2649a_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l12026_da3051e23e_1.get()
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_25)
                            _roots.operands[-1].append(value_26)
                            raise _Return(value_26)
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12028_c9f6bb5098_26 = _roots.bind(_Cell(value_20.value))
                                with _roots.heap.statement_context:
                                    value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_28)
                                    raise _Return(value_28)
                        else:
                            raise
                except BaseException as value_20:
                    value_19 = value_20
                if not isinstance(value_19, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_19):
                            pass
                    except BaseException as value_20:
                        value_19 = value_20
                if value_19 is not None:
                    raise value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = False
def fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, local_t2p_l12029_831ae2ffd9_0, local_t2p_l12030_5bde7c95ff_1, local_t2p_l12031_4c78c86ae7_2, local_t2p_l12032_9784542c36_3) -> None:
    "Generated function: fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497"
    global _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497 = True
    with state._heap.frame(state, (local_t2p_l12029_831ae2ffd9_0, local_t2p_l12030_5bde7c95ff_1, local_t2p_l12031_4c78c86ae7_2, local_t2p_l12032_9784542c36_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12029_831ae2ffd9_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 6
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l12029_831ae2ffd9_0.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_11)
                    value_13 = value_12 == "function"
                    value_8 = value_13
                if value_8:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12033_54147b1452_13 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l12033_54147b1452_13
                            value_16 = local_t2p_l12032_9784542c36_3.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_15 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l12029_831ae2ffd9_0.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = local_t2p_l12032_9784542c36_3.get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = local_t2p_l12033_54147b1452_13
                                value_33 = _roots.keep(value_32)
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_27, value_37)
                                if value_38:
                                    with _roots.heap.statement_context:
                                        raise _Return(None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l12033_54147b1452_13
                                value_40 = value_39 + 1.0
                                local_t2p_l12033_54147b1452_13 = value_40
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_41 = local_t2p_l12032_9784542c36_3.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = _roots.keep(len(value_44.cells))
                value_46 = int(value_45) & ((1 << 64) - 1)
                value_47 = float(value_46)
                value_48 = value_47 >= 64.0
                if value_48:
                    with _roots.heap.statement_context:
                        value_49 = _Cell("t2p: Electron dictionary exceeds the selected nesting depth")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                        _roots.operands[-1].append(value_50)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l12032_9784542c36_3.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                _roots.operands[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l12029_831ae2ffd9_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _roots.keep(value_54.capacity)
                try:
                    value_54.cells.append(_Cell(value_56))
                    value_58 = _roots.keep(len(value_54.cells))
                    value_54.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                    if value_54.capacity != value_57:
                        value_54.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_59 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l12029_831ae2ffd9_0.get()
                                if value_61.tag != 6:
                                    raise PortableFault(1, None)
                                value_62 = value_61._read(0)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                value_64 = (value_63._fields[5].get() if value_63._addressed & (1 << 5) else value_63._fields[5])
                                value_65 = _storage._copy_798546d244897c(value_64, False)
                                local_t2p_l12034_50ad8cd84c_65 = _roots.bind(_Cell(value_65))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_67 = local_t2p_l12034_50ad8cd84c_65.get()
                                _roots.operands[-1].append(value_67)
                                value_68 = _storage._copy_798546d244897c(value_67, False)
                                _roots.operands[-1].append(value_68)
                                value_69 = value_68.tag
                                value_70 = value_69 == 3
                                if value_70:
                                    with _roots.heap.statement_context:
                                        def value_71():
                                            try:
                                                local_t2p_l12035_bbbdfba3cc_71 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_73 = local_t2p_l12035_bbbdfba3cc_71
                                                        value_74 = local_t2p_l12029_831ae2ffd9_0.get()
                                                        _roots.operands[-1].append(value_74)
                                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                        _roots.operands[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _roots.operands[-1].append(value_76)
                                                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_76)
                                                        value_78 = value_73 < value_77
                                                        value_79 = value_78
                                                    if not value_79:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_80 = local_t2p_l12029_831ae2ffd9_0.get()
                                                            _roots.operands[-1].append(value_80)
                                                            value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                                            _roots.operands[-1].append(value_81)
                                                            value_82 = _Cell(value_81)
                                                            _roots.operands[-1].append(value_82)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_83 = local_t2p_l12035_bbbdfba3cc_71
                                                                    local_t2p_l12036_8744ae0d6c_83 = value_83
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_85 = local_t2p_l12036_8744ae0d6c_83
                                                                value_86 = value_85 == 0.0
                                                                if value_86:
                                                                    value_87 = "0"
                                                                else:
                                                                    value_88 = local_t2p_l12036_8744ae0d6c_83
                                                                    value_89 = _roots.keep(_t2p_float_text(value_88, 64, "Decimal"))
                                                                    value_87 = value_89
                                                                value_90 = _roots.keep(value_87)
                                                            value_91 = "" + value_90
                                                            value_92 = _Cell(value_91)
                                                            _roots.operands[-1].append(value_92)
                                                            value_93 = local_t2p_l12032_9784542c36_3.get()
                                                            _roots.operands[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _roots.operands[-1].append(value_94)
                                                            value_95 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_82, value_92, value_94)
                                                            _roots.operands[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _roots.operands[-1].append(value_96)
                                                            value_97 = local_t2p_l12030_5bde7c95ff_1.get()
                                                            _roots.operands[-1].append(value_97)
                                                            value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                            _roots.operands[-1].append(value_98)
                                                            value_99 = _Cell(value_98)
                                                            _roots.operands[-1].append(value_99)
                                                            value_100 = _Cell(False)
                                                            _roots.operands[-1].append(value_100)
                                                            value_101 = local_t2p_l12032_9784542c36_3.get()
                                                            _roots.operands[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _roots.operands[-1].append(value_102)
                                                            value_103 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_96, value_99, value_100, value_102)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_104 = local_t2p_l12035_bbbdfba3cc_71
                                                            value_105 = value_104 + 1.0
                                                            local_t2p_l12035_bbbdfba3cc_71 = value_105
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_71()
                                    with _roots.heap.statement_context:
                                        raise _Return(None)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_106 = local_t2p_l12034_50ad8cd84c_65.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _storage._copy_798546d244897c(value_106, False)
                                _roots.operands[-1].append(value_107)
                                value_108 = value_107.tag
                                value_109 = value_108 != 0
                                if value_109:
                                    with _roots.heap.statement_context:
                                        value_110 = _Cell("t2p: Electron dictionary object needs its native V8 value conversion")
                                        _roots.operands[-1].append(value_110)
                                        value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_110)
                                        _roots.operands[-1].append(value_111)
                                    with _roots.heap.statement_context:
                                        raise _Return(None)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_112 = local_t2p_l12029_831ae2ffd9_0.get()
                                _roots.operands[-1].append(value_112)
                                value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                _roots.operands[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = unit_73e301235121.fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, value_114)
                                _roots.operands[-1].append(value_115)
                                local_t2p_l12037_b67c5cd605_115 = _roots.bind(_Cell(value_115))
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l12038_d57f8043ae_116 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_118 = local_t2p_l12038_d57f8043ae_116
                                            value_119 = local_t2p_l12037_b67c5cd605_115.get()
                                            if value_119 is None:
                                                raise PortableFault(1, None)
                                            value_120 = value_119.get()
                                            value_121 = len(value_120.cells)
                                            value_122 = int(value_121) & ((1 << 64) - 1)
                                            value_123 = float(value_122)
                                            value_124 = value_118 < value_123
                                            value_125 = value_124
                                        finally:
                                            _roots.heap.poll()
                                        if not value_125:
                                            break
                                        try:
                                            def value_126():
                                                nonlocal local_t2p_l12038_d57f8043ae_116
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_127 = local_t2p_l12037_b67c5cd605_115.get()
                                                        if value_127 is None:
                                                            raise PortableFault(1, None)
                                                        value_128 = value_127.get()
                                                        value_129 = local_t2p_l12038_d57f8043ae_116
                                                        value_130 = value_129
                                                        if math.isnan(value_130):
                                                            value_130 = 0
                                                        elif math.isinf(value_130):
                                                            value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                                        else:
                                                            value_130 = int(value_130)
                                                        value_131 = int(value_130) & ((1 << 64) - 1)
                                                        if value_131 < 0 or value_131 >= len(value_128.cells):
                                                            raise PortableFault(1, None)
                                                        value_132 = value_128.cells[value_131].get()
                                                        local_t2p_l12039_4eeac89c65_132 = value_132
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_134 = local_t2p_l12029_831ae2ffd9_0.get()
                                                        _roots.operands[-1].append(value_134)
                                                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                                        _roots.operands[-1].append(value_135)
                                                        value_136 = _Cell(value_135)
                                                        _roots.operands[-1].append(value_136)
                                                        value_137 = local_t2p_l12039_4eeac89c65_132
                                                        value_138 = _Cell(value_137)
                                                        _roots.operands[-1].append(value_138)
                                                        value_139 = local_t2p_l12032_9784542c36_3.get()
                                                        _roots.operands[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _roots.operands[-1].append(value_140)
                                                        value_141 = fn_t2p_rt_electron_dictionary_ts_observed_2_bddd00b25e(state, value_136, value_138, value_140)
                                                        _roots.operands[-1].append(value_141)
                                                        local_t2p_l12040_801b6ae84e_141 = _roots.bind(_Cell(value_141))
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l12031_4c78c86ae7_2.get()
                                                        value_144 = value_143
                                                        if value_143:
                                                            value_145 = local_t2p_l12040_801b6ae84e_141.get()
                                                            _roots.operands[-1].append(value_145)
                                                            value_146 = _storage._read_tag_37f69ecb266d05(value_145, _roots.operands[-1])
                                                            value_147 = value_146 == 4
                                                            value_148 = value_147
                                                            if not value_147:
                                                                value_149 = local_t2p_l12040_801b6ae84e_141.get()
                                                                _roots.operands[-1].append(value_149)
                                                                value_150 = _storage._read_tag_37f69ecb266d05(value_149, _roots.operands[-1])
                                                                value_151 = value_150 == 2
                                                                value_148 = value_151
                                                            value_152 = value_148
                                                            if not value_148:
                                                                value_153 = local_t2p_l12040_801b6ae84e_141.get()
                                                                _roots.operands[-1].append(value_153)
                                                                value_154 = _storage._read_tag_37f69ecb266d05(value_153, _roots.operands[-1])
                                                                value_155 = value_154 == 3
                                                                value_152 = value_155
                                                            value_156 = value_152
                                                            if not value_152:
                                                                value_157 = local_t2p_l12040_801b6ae84e_141.get()
                                                                _roots.operands[-1].append(value_157)
                                                                value_158 = _storage._read_tag_37f69ecb266d05(value_157, _roots.operands[-1])
                                                                value_159 = value_158 == 1
                                                                value_156 = value_159
                                                            value_144 = value_156
                                                        if value_144:
                                                            with _roots.heap.statement_context:
                                                                value_160 = local_t2p_l12030_5bde7c95ff_1.get()
                                                                _roots.operands[-1].append(value_160)
                                                                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                                                _roots.operands[-1].append(value_161)
                                                                value_162 = _Cell(value_161)
                                                                _roots.operands[-1].append(value_162)
                                                                value_163 = local_t2p_l12039_4eeac89c65_132
                                                                value_164 = _Cell(value_163)
                                                                _roots.operands[-1].append(value_164)
                                                                value_165 = local_t2p_l12040_801b6ae84e_141.get()
                                                                _roots.operands[-1].append(value_165)
                                                                value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                                                                _roots.operands[-1].append(value_166)
                                                                value_167 = _Cell(value_166)
                                                                _roots.operands[-1].append(value_167)
                                                                value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_162, value_164, value_167)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l12040_801b6ae84e_141.get()
                                                        _roots.operands[-1].append(value_169)
                                                        value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                                        _roots.operands[-1].append(value_170)
                                                        value_171 = _Cell(value_170)
                                                        _roots.operands[-1].append(value_171)
                                                        value_172 = local_t2p_l12030_5bde7c95ff_1.get()
                                                        _roots.operands[-1].append(value_172)
                                                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                                                        _roots.operands[-1].append(value_173)
                                                        value_174 = _Cell(value_173)
                                                        _roots.operands[-1].append(value_174)
                                                        value_175 = _Cell(False)
                                                        _roots.operands[-1].append(value_175)
                                                        value_176 = local_t2p_l12032_9784542c36_3.get()
                                                        _roots.operands[-1].append(value_176)
                                                        value_177 = _Cell(value_176)
                                                        _roots.operands[-1].append(value_177)
                                                        value_178 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_171, value_174, value_175, value_177)
                                            value_126()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_179():
                                                nonlocal local_t2p_l12038_d57f8043ae_116
                                                try:
                                                    value_180 = local_t2p_l12038_d57f8043ae_116
                                                    value_181 = value_180 + 1.0
                                                    local_t2p_l12038_d57f8043ae_116 = value_181
                                                finally:
                                                    _roots.heap.poll()
                                            value_179()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except _Thrown as value_60:
                        raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            with _roots.heap.statement_context:
                                value_182 = local_t2p_l12032_9784542c36_3.get()
                                _roots.operands[-1].append(value_182)
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182.get()
                                _roots.operands[-1].append(value_183)
                                value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                                _roots.operands[-1].append(value_184)
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                _roots.operands[-1].append(value_185)
                                value_186 = _roots.keep(len(value_185.cells))
                                value_187 = int(value_186) & ((1 << 64) - 1)
                                value_188 = value_187 > 0
                                if value_188:
                                    with _roots.heap.statement_context:
                                        value_189 = local_t2p_l12032_9784542c36_3.get()
                                        _roots.operands[-1].append(value_189)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _roots.operands[-1].append(value_190)
                                        value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                        _roots.operands[-1].append(value_191)
                                        value_192 = local_t2p_l12032_9784542c36_3.get()
                                        _roots.operands[-1].append(value_192)
                                        if value_192 is None:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.get()
                                        _roots.operands[-1].append(value_193)
                                        value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                                        _roots.operands[-1].append(value_194)
                                        if value_194 is None:
                                            raise PortableFault(1, None)
                                        value_195 = value_194.get()
                                        _roots.operands[-1].append(value_195)
                                        value_196 = _roots.keep(len(value_195.cells))
                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                        value_198 = value_197 - 1
                                        value_199 = int(value_198) & ((1 << 64) - 1)
                                        if value_191 is None:
                                            raise PortableFault(1, None)
                                        value_200 = value_191.get()
                                        _roots.operands[-1].append(value_200)
                                        if value_199 < 0 or value_199 > len(value_200.cells):
                                            raise PortableFault(1, None)
                                        for value_201 in value_200.cells[value_199:]:
                                            value_201.clear()
                                        del value_200.cells[value_199:]
                                else:
                                    pass
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = False
def fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, local_t2p_l12041_d17cd4e0b4_0):
    "Generated function: fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55"
    global _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55 = True
    with state._heap.frame(state, (local_t2p_l12041_d17cd4e0b4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_3, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l12042_699ef0a408_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l12041_d17cd4e0b4_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l12042_699ef0a408_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l12043_1d260f60e4_17 = _roots.bind(_Cell(value_17))
                            finally:
                                _roots.heap.poll()
                            value_19 = _roots.keep(local_t2p_l12043_1d260f60e4_17)
                            value_20 = _roots.keep(value_19)
                        value_21 = _roots.keep(Type_t2p_rt_electron_dictionary_ts_Dictionary_a0bb691a50(value_20, 65536.0))
                        local_t2p_l12044_a2abfdc16b_21 = _roots.bind(_Cell(value_21))
                    value_23 = _roots.keep(local_t2p_l12044_a2abfdc16b_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = fn_t2p_rt_electron_dictionary_ts_visit_589__f351e42497(state, value_12, value_15, value_16, value_25)
            try:
                value_27 = local_t2p_l12042_699ef0a408_8.get()
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
