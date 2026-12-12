# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663665373436353738373435663632373236393634363736353566373437335f7334613733343237323639363436373635353736663732366336343566333533323337"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663665373436353738373435663632373236393634363736353566373437335f7334323732363936343637363534333666373037393566333533393332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_from_75857a4589(self):
        return self._cell(0)

    @property
    def _slot_to_663ea1bfff(self):
        return self._cell(1)

    @property
    def _slot_sources_878a52fc5f(self):
        return self._cell(2)

    @property
    def _slot_copies_c62d184346(self):
        return self._cell(3)

def fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, local_t2p_l9963_a542ab422f_0, local_t2p_l9964_18964034fc_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_state_685____bf40623515"
    with state._heap.frame(state, (local_t2p_l9963_a542ab422f_0, local_t2p_l9964_18964034fc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l9963_a542ab422f_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = local_t2p_l9964_18964034fc_1.get()
                        _roots.operands[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l9965_b0a4fc03b6_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l9965_b0a4fc03b6_5)
                            value_8 = _roots.keep(value_7)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l9966_3bb57944b4_9 = _roots.bind(_Cell(value_9))
                            finally:
                                _roots.heap.poll()
                            value_11 = _roots.keep(local_t2p_l9966_3bb57944b4_9)
                            value_12 = _roots.keep(value_11)
                        value_13 = _roots.keep(Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(value_3, value_4, value_8, value_12))
                        local_t2p_l9967_b6984b4ddf_13 = _roots.bind(_Cell(value_13))
                    value_15 = _roots.keep(local_t2p_l9967_b6984b4ddf_13)
                    value_16 = _roots.keep(value_15)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = False
def fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, local_t2p_l9968_8a2adc6a7b_0, local_t2p_l9969_c9099f10c8_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840"
    global _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840, unit_73e301235121, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = True
    with state._heap.frame(state, (local_t2p_l9968_8a2adc6a7b_0, local_t2p_l9969_c9099f10c8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9968_8a2adc6a7b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l9968_8a2adc6a7b_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_798546d244897c(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 12
                    value_6 = value_13
                if value_6:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: contextBridge non-Error throws need original conversion evidence")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l9968_8a2adc6a7b_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("message")
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_21)
                local_t2p_l9970_802667464b_22 = value_22
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9969_c9099f10c8_1.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l9970_802667464b_22
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, capture0)
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                if value_26 is None:
                    raise PortableFault(1, None)
                value_33 = value_26.invoke(value_32)
                _roots.operands[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = False
def fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, local_t2p_l9971_b12d431788_0, local_t2p_l9972_847cd9c376_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19"
    global _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_894a00b7c76c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d6b98c02d7a7, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = True
    with state._heap.frame(state, (local_t2p_l9971_b12d431788_0, local_t2p_l9972_847cd9c376_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9972_847cd9c376_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: contextBridge Symbol transport needs original conversion evidence")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9972_847cd9c376_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    try:
                        value_11 = local_t2p_l9972_847cd9c376_1.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[0].append(value_12)
                        return value_12
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9973_95eaf662c9_12 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l9973_95eaf662c9_12
                            value_15 = local_t2p_l9971_b12d431788_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_14 < value_21
                            value_23 = value_22
                        finally:
                            _roots.heap.poll()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l9971_b12d431788_0.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = local_t2p_l9973_95eaf662c9_12
                                value_29 = _roots.keep(value_28)
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _roots.operands[-1].append(value_31)
                                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l9972_847cd9c376_1.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_33, value_36)
                                if value_37:
                                    try:
                                        value_38 = local_t2p_l9971_b12d431788_0.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = local_t2p_l9973_95eaf662c9_12
                                        value_43 = value_42
                                        if math.isnan(value_43):
                                            value_43 = 0
                                        elif math.isinf(value_43):
                                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                        else:
                                            value_43 = int(value_43)
                                        value_44 = int(value_43) & ((1 << 64) - 1)
                                        if value_44 < 0 or value_44 >= len(value_41.cells):
                                            raise PortableFault(1, None)
                                        value_45 = value_41.cells[value_44].get()
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _roots.operands[0].append(value_46)
                                        return value_46
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l9973_95eaf662c9_12
                                value_48 = value_47 + 1.0
                                local_t2p_l9973_95eaf662c9_12 = value_48
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_49)
                local_t2p_l9974_6ba20927df_49 = _roots.bind(_Cell(value_49))
            with _roots.heap.statement_context:
                value_51 = local_t2p_l9972_847cd9c376_1.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_53)
                if value_54:
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l9971_b12d431788_0.get()
                        _roots.operands[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                        _roots.operands[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l9971_b12d431788_0.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l9972_847cd9c376_1.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        def value_65(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, capture0, capture1)
                            def clone():
                                value_66 = capture0.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture1.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                                value_70 = _Cell(value_69)
                                return value_65(value_67, value_70)
                            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26), (state, capture0, capture1,))
                        value_71 = _roots.keep(value_65(value_61, value_64))
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_72 = value_59.invoke(value_71)
                        _roots.operands[-1].append(value_72)
                        local_t2p_l9974_6ba20927df_49.value = _storage._store_37f69ecb266d05(local_t2p_l9974_6ba20927df_49.value, value_72)
                else:
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l9972_847cd9c376_1.get()
                        _roots.operands[-1].append(value_73)
                        if value_73.tag != 6:
                            raise PortableFault(1, None)
                        value_74 = value_73._read(0)
                        _roots.operands[-1].append(value_74)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                        _roots.operands[-1].append(value_76)
                        value_77 = _storage._copy_798546d244897c(value_76, False)
                        _roots.operands[-1].append(value_77)
                        value_78 = value_77.tag
                        value_79 = value_78 == 23
                        if value_79:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_80 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                    _roots.operands[-1].append(value_80)
                                    local_t2p_l9975_efb6cad55b_80 = _roots.bind(_Cell(value_80))
                                try:
                                    value_82 = local_t2p_l9975_efb6cad55b_80.get()
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                    value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                    local_t2p_l9974_6ba20927df_49.value = _storage._store_37f69ecb266d05(local_t2p_l9974_6ba20927df_49.value, value_85)
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_86 = local_t2p_l9972_847cd9c376_1.get()
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _Cell("")
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(1.0)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = local_t2p_l9971_b12d431788_0.get()
                                    _roots.operands[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = local_t2p_l9975_efb6cad55b_80.get()
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _roots.operands[-1].append(value_94)
                                    def value_95(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_96 = capture0.get()
                                            value_97 = _Cell(value_96)
                                            value_98 = capture1.get()
                                            value_99 = _Cell(value_98)
                                            return value_95(value_97, value_99)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb), (state, capture0, capture1,))
                                    value_100 = _roots.keep(value_95(value_92, value_94))
                                    value_101 = _Cell(value_100)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_89, value_90, value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _Cell("")
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell(1.0)
                                    _roots.operands[-1].append(value_105)
                                    value_106 = local_t2p_l9971_b12d431788_0.get()
                                    _roots.operands[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _roots.operands[-1].append(value_107)
                                    value_108 = local_t2p_l9975_efb6cad55b_80.get()
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _roots.operands[-1].append(value_109)
                                    def value_110(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_111 = capture0.get()
                                            value_112 = _Cell(value_111)
                                            value_113 = capture1.get()
                                            value_114 = _Cell(value_113)
                                            return value_110(value_112, value_114)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34), (state, capture0, capture1,))
                                    value_115 = _roots.keep(value_110(value_107, value_109))
                                    value_116 = _Cell(value_115)
                                    _roots.operands[-1].append(value_116)
                                    value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_104, value_105, value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_88, value_103, value_118)
                        else:
                            with _roots.heap.statement_context:
                                value_120 = local_t2p_l9972_847cd9c376_1.get()
                                _roots.operands[-1].append(value_120)
                                if value_120.tag != 6:
                                    raise PortableFault(1, None)
                                value_121 = value_120._read(0)
                                _roots.operands[-1].append(value_121)
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _roots.operands[-1].append(value_122)
                                value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                                _roots.operands[-1].append(value_123)
                                value_124 = _storage._copy_798546d244897c(value_123, False)
                                _roots.operands[-1].append(value_124)
                                value_125 = value_124.tag
                                value_126 = value_125 == 12
                                if value_126:
                                    with _roots.heap.statement_context:
                                        value_127 = local_t2p_l9972_847cd9c376_1.get()
                                        _roots.operands[-1].append(value_127)
                                        value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                        _roots.operands[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _roots.operands[-1].append(value_129)
                                        value_130 = local_t2p_l9971_b12d431788_0.get()
                                        _roots.operands[-1].append(value_130)
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        _roots.operands[-1].append(value_131)
                                        value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                                        _roots.operands[-1].append(value_132)
                                        value_133 = _Cell(value_132)
                                        _roots.operands[-1].append(value_133)
                                        value_134 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_129, value_133)
                                        _roots.operands[-1].append(value_134)
                                        local_t2p_l9974_6ba20927df_49.value = _storage._store_37f69ecb266d05(local_t2p_l9974_6ba20927df_49.value, value_134)
                                else:
                                    with _roots.heap.statement_context:
                                        value_135 = local_t2p_l9972_847cd9c376_1.get()
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _roots.operands[-1].append(value_137)
                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_137)
                                        if value_138:
                                            def value_139():
                                                with _roots.heap.statement_context:
                                                    value_140 = local_t2p_l9971_b12d431788_0.get()
                                                    _roots.operands[-1].append(value_140)
                                                    if value_140 is None:
                                                        raise PortableFault(1, None)
                                                    value_141 = value_140.get()
                                                    _roots.operands[-1].append(value_141)
                                                    value_142 = (value_141._fields[1].get() if value_141._addressed & (1 << 1) else value_141._fields[1])
                                                    _roots.operands[-1].append(value_142)
                                                    if value_142 is None:
                                                        raise PortableFault(1, None)
                                                    value_143 = value_142.get()
                                                    _roots.operands[-1].append(value_143)
                                                    value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                                                    _roots.operands[-1].append(value_144)
                                                    def value_145():
                                                        def invoke():
                                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state)
                                                        def clone():
                                                            return value_145()
                                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134), (state, ))
                                                    value_146 = _roots.keep(value_145())
                                                    if value_144 is None:
                                                        raise PortableFault(1, None)
                                                    value_147 = value_144.invoke(value_146)
                                                    _roots.operands[-1].append(value_147)
                                                    local_t2p_l9974_6ba20927df_49.value = _storage._store_37f69ecb266d05(local_t2p_l9974_6ba20927df_49.value, value_147)
                                            value_139()
                                        else:
                                            def value_148():
                                                with _roots.heap.statement_context:
                                                    value_149 = local_t2p_l9972_847cd9c376_1.get()
                                                    _roots.operands[-1].append(value_149)
                                                    if value_149.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_150 = value_149._read(0)
                                                    _roots.operands[-1].append(value_150)
                                                    if value_150 is None:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150.get()
                                                    _roots.operands[-1].append(value_151)
                                                    value_152 = (value_151._fields[5].get() if value_151._addressed & (1 << 5) else value_151._fields[5])
                                                    _roots.operands[-1].append(value_152)
                                                    value_153 = _storage._copy_798546d244897c(value_152, False)
                                                    _roots.operands[-1].append(value_153)
                                                    value_154 = value_153.tag
                                                    value_155 = value_154 == 0
                                                    if value_155:
                                                        with _roots.heap.statement_context:
                                                            value_156 = local_t2p_l9971_b12d431788_0.get()
                                                            _roots.operands[-1].append(value_156)
                                                            if value_156 is None:
                                                                raise PortableFault(1, None)
                                                            value_157 = value_156.get()
                                                            _roots.operands[-1].append(value_157)
                                                            value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                                                            _roots.operands[-1].append(value_158)
                                                            if value_158 is None:
                                                                raise PortableFault(1, None)
                                                            value_159 = value_158.get()
                                                            _roots.operands[-1].append(value_159)
                                                            value_160 = (value_159._fields[0].get() if value_159._addressed & (1 << 0) else value_159._fields[0])
                                                            _roots.operands[-1].append(value_160)
                                                            def value_161():
                                                                def invoke():
                                                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state)
                                                                def clone():
                                                                    return value_161()
                                                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70), (state, ))
                                                            value_162 = _roots.keep(value_161())
                                                            if value_160 is None:
                                                                raise PortableFault(1, None)
                                                            value_163 = value_160.invoke(value_162)
                                                            _roots.operands[-1].append(value_163)
                                                            local_t2p_l9974_6ba20927df_49.value = _storage._store_37f69ecb266d05(local_t2p_l9974_6ba20927df_49.value, value_163)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_164 = _Cell("t2p: contextBridge native object transport is not qualified")
                                                            _roots.operands[-1].append(value_164)
                                                            value_165 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_164)
                                                            _roots.operands[-1].append(value_165)
                                                            raise _Return(value_165)
                                            value_148()
            with _roots.heap.statement_context:
                value_166 = local_t2p_l9971_b12d431788_0.get()
                _roots.operands[-1].append(value_166)
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _roots.operands[-1].append(value_167)
                value_168 = (value_167._fields[2].get() if value_167._addressed & (1 << 2) else value_167._fields[2])
                _roots.operands[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _roots.operands[-1].append(value_169)
                value_170 = local_t2p_l9972_847cd9c376_1.get()
                _roots.operands[-1].append(value_170)
                value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                _roots.operands[-1].append(value_171)
                value_172 = _roots.keep(value_169.capacity)
                try:
                    value_169.cells.append(_Cell(value_171))
                    value_173 = _roots.keep(len(value_169.cells))
                    value_169.capacity = value_172 if value_173 <= value_172 else max(value_173, max(1, value_172 * 2))
                    if value_169.capacity != value_172:
                        value_169.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_174 = local_t2p_l9971_b12d431788_0.get()
                _roots.operands[-1].append(value_174)
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174.get()
                _roots.operands[-1].append(value_175)
                value_176 = (value_175._fields[3].get() if value_175._addressed & (1 << 3) else value_175._fields[3])
                _roots.operands[-1].append(value_176)
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _roots.operands[-1].append(value_177)
                value_178 = local_t2p_l9974_6ba20927df_49.get()
                _roots.operands[-1].append(value_178)
                value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                _roots.operands[-1].append(value_179)
                value_180 = _roots.keep(value_177.capacity)
                try:
                    value_177.cells.append(_Cell(value_179))
                    value_181 = _roots.keep(len(value_177.cells))
                    value_177.capacity = value_180 if value_181 <= value_180 else max(value_181, max(1, value_180 * 2))
                    if value_177.capacity != value_180:
                        value_177.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_182 = local_t2p_l9972_847cd9c376_1.get()
                _roots.operands[-1].append(value_182)
                value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_184)
                if value_185:
                    with _roots.heap.statement_context:
                        value_186 = local_t2p_l9972_847cd9c376_1.get()
                        _roots.operands[-1].append(value_186)
                        value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                        _roots.operands[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _roots.operands[-1].append(value_188)
                        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_188)
                        local_t2p_l9976_6d5c37baa6_189 = value_189
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9977_b32018a829_190 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_192 = local_t2p_l9977_b32018a829_190
                                    value_193 = local_t2p_l9976_6d5c37baa6_189
                                    value_194 = value_192 < value_193
                                    value_195 = value_194
                                finally:
                                    _roots.heap.poll()
                                if not value_195:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_196 = local_t2p_l9974_6ba20927df_49.get()
                                        _roots.operands[-1].append(value_196)
                                        value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                                        _roots.operands[-1].append(value_197)
                                        value_198 = _Cell(value_197)
                                        _roots.operands[-1].append(value_198)
                                        def value_199():
                                            nonlocal local_t2p_l9976_6d5c37baa6_189, local_t2p_l9977_b32018a829_190
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_200 = local_t2p_l9977_b32018a829_190
                                                    local_t2p_l9978_a6635bf0ea_200 = value_200
                                                finally:
                                                    _roots.heap.poll()
                                                value_202 = local_t2p_l9978_a6635bf0ea_200
                                                value_203 = value_202 == 0.0
                                                if value_203:
                                                    value_204 = "0"
                                                else:
                                                    value_205 = local_t2p_l9978_a6635bf0ea_200
                                                    value_206 = _roots.keep(_t2p_float_text(value_205, 64, "Decimal"))
                                                    value_204 = value_206
                                                value_207 = _roots.keep(value_204)
                                            return value_207
                                        value_208 = _roots.keep(value_199())
                                        value_209 = "" + value_208
                                        value_210 = _Cell(value_209)
                                        _roots.operands[-1].append(value_210)
                                        value_211 = local_t2p_l9971_b12d431788_0.get()
                                        _roots.operands[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _roots.operands[-1].append(value_212)
                                        value_213 = local_t2p_l9972_847cd9c376_1.get()
                                        _roots.operands[-1].append(value_213)
                                        value_214 = _storage._copy_37f69ecb266d05(value_213, False)
                                        _roots.operands[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _roots.operands[-1].append(value_215)
                                        def value_216():
                                            nonlocal local_t2p_l9976_6d5c37baa6_189, local_t2p_l9977_b32018a829_190
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_217 = local_t2p_l9977_b32018a829_190
                                                    local_t2p_l9979_ee11d5bb56_217 = value_217
                                                finally:
                                                    _roots.heap.poll()
                                                value_219 = local_t2p_l9979_ee11d5bb56_217
                                                value_220 = value_219 == 0.0
                                                if value_220:
                                                    value_221 = "0"
                                                else:
                                                    value_222 = local_t2p_l9979_ee11d5bb56_217
                                                    value_223 = _roots.keep(_t2p_float_text(value_222, 64, "Decimal"))
                                                    value_221 = value_223
                                                value_224 = _roots.keep(value_221)
                                            return value_224
                                        value_225 = _roots.keep(value_216())
                                        value_226 = "" + value_225
                                        value_227 = _Cell(value_226)
                                        _roots.operands[-1].append(value_227)
                                        value_228 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_215, value_227)
                                        _roots.operands[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _roots.operands[-1].append(value_229)
                                        value_230 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_212, value_229)
                                        _roots.operands[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _roots.operands[-1].append(value_231)
                                        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_198, value_210, value_231)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_233 = local_t2p_l9977_b32018a829_190
                                        value_234 = value_233 + 1.0
                                        local_t2p_l9977_b32018a829_190 = value_234
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    with _roots.heap.statement_context:
                        value_235 = local_t2p_l9972_847cd9c376_1.get()
                        _roots.operands[-1].append(value_235)
                        value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                        _roots.operands[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _roots.operands[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_237)
                        value_239 = _roots.keep(not (value_238))
                        value_240 = value_239
                        if value_239:
                            value_241 = local_t2p_l9972_847cd9c376_1.get()
                            _roots.operands[-1].append(value_241)
                            if value_241.tag != 6:
                                raise PortableFault(1, None)
                            value_242 = value_241._read(0)
                            _roots.operands[-1].append(value_242)
                            if value_242 is None:
                                raise PortableFault(1, None)
                            value_243 = value_242.get()
                            _roots.operands[-1].append(value_243)
                            value_244 = (value_243._fields[5].get() if value_243._addressed & (1 << 5) else value_243._fields[5])
                            _roots.operands[-1].append(value_244)
                            value_245 = _storage._copy_798546d244897c(value_244, False)
                            _roots.operands[-1].append(value_245)
                            value_246 = value_245.tag
                            value_247 = value_246 == 0
                            value_240 = value_247
                        if value_240:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_248 = local_t2p_l9972_847cd9c376_1.get()
                                    _roots.operands[-1].append(value_248)
                                    value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                    _roots.operands[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _roots.operands[-1].append(value_250)
                                    value_251 = unit_73e301235121.fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, value_250)
                                    _roots.operands[-1].append(value_251)
                                    local_t2p_l9980_422a2135b4_251 = _roots.bind(_Cell(value_251))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9981_91c699ab33_252 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_254 = local_t2p_l9981_91c699ab33_252
                                                value_255 = local_t2p_l9980_422a2135b4_251.get()
                                                if value_255 is None:
                                                    raise PortableFault(1, None)
                                                value_256 = value_255.get()
                                                value_257 = len(value_256.cells)
                                                value_258 = int(value_257) & ((1 << 64) - 1)
                                                value_259 = float(value_258)
                                                value_260 = value_254 < value_259
                                                value_261 = value_260
                                            finally:
                                                _roots.heap.poll()
                                            if not value_261:
                                                break
                                            try:
                                                def value_262():
                                                    nonlocal local_t2p_l9981_91c699ab33_252
                                                    with _roots.heap.statement_context:
                                                        value_263 = local_t2p_l9974_6ba20927df_49.get()
                                                        _roots.operands[-1].append(value_263)
                                                        value_264 = _storage._copy_37f69ecb266d05(value_263, False)
                                                        _roots.operands[-1].append(value_264)
                                                        value_265 = _Cell(value_264)
                                                        _roots.operands[-1].append(value_265)
                                                        value_266 = local_t2p_l9980_422a2135b4_251.get()
                                                        _roots.operands[-1].append(value_266)
                                                        if value_266 is None:
                                                            raise PortableFault(1, None)
                                                        value_267 = value_266.get()
                                                        _roots.operands[-1].append(value_267)
                                                        value_268 = local_t2p_l9981_91c699ab33_252
                                                        value_269 = _roots.keep(value_268)
                                                        if math.isnan(value_269):
                                                            value_269 = 0
                                                        elif math.isinf(value_269):
                                                            value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                                                        else:
                                                            value_269 = int(value_269)
                                                        value_270 = int(value_269) & ((1 << 64) - 1)
                                                        if value_270 < 0 or value_270 >= len(value_267.cells):
                                                            raise PortableFault(1, None)
                                                        value_271 = value_267.cells[value_270].get()
                                                        value_272 = _Cell(value_271)
                                                        _roots.operands[-1].append(value_272)
                                                        value_273 = local_t2p_l9971_b12d431788_0.get()
                                                        _roots.operands[-1].append(value_273)
                                                        value_274 = _Cell(value_273)
                                                        _roots.operands[-1].append(value_274)
                                                        value_275 = local_t2p_l9972_847cd9c376_1.get()
                                                        _roots.operands[-1].append(value_275)
                                                        value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                                        _roots.operands[-1].append(value_276)
                                                        value_277 = _Cell(value_276)
                                                        _roots.operands[-1].append(value_277)
                                                        value_278 = local_t2p_l9980_422a2135b4_251.get()
                                                        _roots.operands[-1].append(value_278)
                                                        if value_278 is None:
                                                            raise PortableFault(1, None)
                                                        value_279 = value_278.get()
                                                        _roots.operands[-1].append(value_279)
                                                        value_280 = local_t2p_l9981_91c699ab33_252
                                                        value_281 = _roots.keep(value_280)
                                                        if math.isnan(value_281):
                                                            value_281 = 0
                                                        elif math.isinf(value_281):
                                                            value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                                                        else:
                                                            value_281 = int(value_281)
                                                        value_282 = int(value_281) & ((1 << 64) - 1)
                                                        if value_282 < 0 or value_282 >= len(value_279.cells):
                                                            raise PortableFault(1, None)
                                                        value_283 = value_279.cells[value_282].get()
                                                        value_284 = _Cell(value_283)
                                                        _roots.operands[-1].append(value_284)
                                                        value_285 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_277, value_284)
                                                        _roots.operands[-1].append(value_285)
                                                        value_286 = _Cell(value_285)
                                                        _roots.operands[-1].append(value_286)
                                                        value_287 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_274, value_286)
                                                        _roots.operands[-1].append(value_287)
                                                        value_288 = _Cell(value_287)
                                                        _roots.operands[-1].append(value_288)
                                                        value_289 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_265, value_272, value_288)
                                                value_262()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_290():
                                                    nonlocal local_t2p_l9981_91c699ab33_252
                                                    try:
                                                        value_291 = local_t2p_l9981_91c699ab33_252
                                                        value_292 = value_291 + 1.0
                                                        local_t2p_l9981_91c699ab33_252 = value_292
                                                    finally:
                                                        _roots.heap.poll()
                                                value_290()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_293 = local_t2p_l9974_6ba20927df_49.get()
                value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                _roots.operands[0].append(value_294)
                return value_294
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561(state, local_t2p_l9982_1e14d91b4f_0, local_t2p_l9983_c8fc8c99d6_1, local_t2p_l9984_270179a5e7_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561"
    with state._heap.frame(state, (local_t2p_l9982_1e14d91b4f_0, local_t2p_l9983_c8fc8c99d6_1, local_t2p_l9984_270179a5e7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9983_c8fc8c99d6_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9982_1e14d91b4f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9983_c8fc8c99d6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l9984_270179a5e7_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, capture0, capture1, capture2)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_14(value_17, value_19, value_21)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_14(value_9, value_11, value_13))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_23 = value_6.invoke(value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = False
def fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, local_t2p_l9985_2ad50a3b7a_0, local_t2p_l9986_6f12282526_1, local_t2p_l9987_209f6dc9d6_2, local_t2p_l9988_6017defe51_3, local_t2p_l9989_e94dbf540a_4) -> None:
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3"
    global _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = True
    with state._heap.frame(state, (local_t2p_l9985_2ad50a3b7a_0, local_t2p_l9986_6f12282526_1, local_t2p_l9987_209f6dc9d6_2, local_t2p_l9988_6017defe51_3, local_t2p_l9989_e94dbf540a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9985_2ad50a3b7a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 6
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: contextBridge needs its selected main-world object")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l9985_2ad50a3b7a_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l9986_6f12282526_1.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_13, value_15)
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("Cannot bind an API on top of an existing property on the window object")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        raise _Thrown("_exception_37f69ecb266d05", value_20, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l9988_6017defe51_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l9989_e94dbf540a_4.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_22, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l9990_bc93a18985_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l9988_6017defe51_3.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l9987_209f6dc9d6_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l9990_bc93a18985_25.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, capture0, capture1)
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        return value_35(value_38, value_40)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e), (state, capture0, capture1,))
                value_41 = _roots.keep(value_35(value_32, value_34))
                if value_29 is None:
                    raise PortableFault(1, None)
                value_42 = value_29.invoke(value_41)
                _roots.operands[-1].append(value_42)
                local_t2p_l9991_488c03e9bc_42 = _roots.bind(_Cell(value_42))
            with _roots.heap.statement_context:
                try:
                    value_44 = local_t2p_l9990_bc93a18985_25.get()
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_50 - 1.0
                    local_t2p_l9992_f3d16de50a_51 = value_51
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_53 = local_t2p_l9992_f3d16de50a_51
                            value_54 = value_53 >= 0.0
                            value_55 = value_54
                        finally:
                            _roots.heap.poll()
                        if not value_55:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_56 = local_t2p_l9990_bc93a18985_25.get()
                                _roots.operands[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                _roots.operands[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = local_t2p_l9992_f3d16de50a_51
                                value_61 = _roots.keep(value_60)
                                if math.isnan(value_61):
                                    value_61 = 0
                                elif math.isinf(value_61):
                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                else:
                                    value_61 = int(value_61)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                if value_62 < 0 or value_62 >= len(value_59.cells):
                                    raise PortableFault(1, None)
                                value_63 = value_59.cells[value_62].get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54(state, value_65)
                                _roots.operands[-1].append(value_66)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_67 = local_t2p_l9992_f3d16de50a_51
                                value_68 = value_67 - 1.0
                                local_t2p_l9992_f3d16de50a_51 = value_68
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_69 = local_t2p_l9985_2ad50a3b7a_0.get()
                _roots.operands[-1].append(value_69)
                if value_69.tag != 6:
                    raise PortableFault(1, None)
                value_70 = value_69._read(0)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l9986_6f12282526_1.get()
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l9991_488c03e9bc_42.get()
                _roots.operands[-1].append(value_74)
                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(True)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(False)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(False)
                _roots.operands[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_71, value_73, value_76, value_77, value_78, value_79)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, local_t2p_l9993_4e3a1dcb6f_0):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, unit_8bbb157562b1, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = True
    with state._heap.frame(state, (local_t2p_l9993_4e3a1dcb6f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l9993_4e3a1dcb6f_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, local_t2p_l9994_cd6e6e572f_0, local_t2p_l9995_17e9e7bcae_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = True
    with state._heap.frame(state, (local_t2p_l9994_cd6e6e572f_0, local_t2p_l9995_17e9e7bcae_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9994_cd6e6e572f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l9995_17e9e7bcae_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_5, value_7, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, local_t2p_l9996_1d63bb1be5_0, local_t2p_l9997_daba96127b_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377"
    with state._heap.frame(state, (local_t2p_l9996_1d63bb1be5_0, local_t2p_l9997_daba96127b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9996_1d63bb1be5_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l9996_1d63bb1be5_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_6, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l9997_daba96127b_1.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, local_t2p_l9998_f4bca07cb5_0, local_t2p_l9999_fb13b37a78_1, local_t2p_l10000_3951375c97_2, local_t2p_l10001_5cbef794c0_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = True
    with state._heap.frame(state, (local_t2p_l9998_f4bca07cb5_0, local_t2p_l9999_fb13b37a78_1, local_t2p_l10000_3951375c97_2, local_t2p_l10001_5cbef794c0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9998_f4bca07cb5_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9998_f4bca07cb5_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_8, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l10002_2b67838b50_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l10003_0da41068ed_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l10003_0da41068ed_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l10004_524315ea6b_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10005_6a3e45888f_19 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l10005_6a3e45888f_19
                            value_22 = local_t2p_l10001_5cbef794c0_3.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            _roots.heap.poll()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l10004_524315ea6b_18.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l10002_2b67838b50_13.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l10001_5cbef794c0_3.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l10005_6a3e45888f_19
                                value_36 = _roots.keep(value_35)
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_34.cells[value_37].get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_32, value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = _roots.keep(value_30.capacity)
                                try:
                                    value_30.cells.append(_Cell(value_41))
                                    value_43 = _roots.keep(len(value_30.cells))
                                    value_30.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                    if value_30.capacity != value_42:
                                        value_30.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_44 = local_t2p_l10005_6a3e45888f_19
                                value_45 = value_44 + 1.0
                                local_t2p_l10005_6a3e45888f_19 = value_45
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_46)
                local_t2p_l10006_13fc0f2d3c_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_50 = local_t2p_l9998_f4bca07cb5_0.get()
                            _roots.operands[-1].append(value_50)
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            _roots.operands[-1].append(value_51)
                            value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                            _roots.operands[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                            _roots.operands[-1].append(value_54)
                            value_55 = local_t2p_l9999_fb13b37a78_1.get()
                            _roots.operands[-1].append(value_55)
                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = local_t2p_l10004_524315ea6b_18.get()
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            def value_60(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, capture0, capture1)
                                def clone():
                                    value_61 = capture0.get()
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, True)
                                    value_63 = _Cell(value_62)
                                    value_64 = capture1.get()
                                    value_65 = _Cell(value_64)
                                    return value_60(value_63, value_65)
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765), (state, capture0, capture1,))
                            value_66 = _roots.keep(value_60(value_57, value_59))
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_67 = value_54.invoke(value_66)
                            _roots.operands[-1].append(value_67)
                            local_t2p_l10006_13fc0f2d3c_46.value = _storage._store_37f69ecb266d05(local_t2p_l10006_13fc0f2d3c_46.value, value_67)
                    except _Thrown as value_49:
                        if value_49.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l10007_fee7bfe55d_67 = _roots.bind(_Cell(value_49.value))
                                with _roots.heap.statement_context:
                                    value_69 = local_t2p_l10007_fee7bfe55d_67.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = local_t2p_l9998_f4bca07cb5_0.get()
                                    _roots.operands[-1].append(value_72)
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    _roots.operands[-1].append(value_73)
                                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_71, value_75)
                                    _roots.operands[-1].append(value_76)
                                    raise _Thrown("_exception_37f69ecb266d05", value_76, True)
                        else:
                            raise
                except BaseException as value_49:
                    value_48 = value_49
                if not isinstance(value_48, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_48):
                            pass
                    except BaseException as value_49:
                        value_48 = value_49
                if value_48 is not None:
                    raise value_48
            with _roots.heap.statement_context:
                value_77 = local_t2p_l9998_f4bca07cb5_0.get()
                _roots.operands[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _roots.operands[-1].append(value_78)
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                _roots.operands[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _roots.operands[-1].append(value_80)
                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l9998_f4bca07cb5_0.get()
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _roots.keep(local_t2p_l10006_13fc0f2d3c_46)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                def value_86(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, capture0, capture1)
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture1.get()
                        value_90 = _Cell(value_89)
                        return value_86(value_88, value_90)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377), (state, capture0, capture1,))
                value_91 = _roots.keep(value_86(value_83, value_85))
                if value_81 is None:
                    raise PortableFault(1, None)
                value_92 = value_81.invoke(value_91)
                _roots.operands[-1].append(value_92)
                raise _Return(value_92)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, local_t2p_l10008_202e7af225_0, local_t2p_l10009_4fb56220fe_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = True
    with state._heap.frame(state, (local_t2p_l10008_202e7af225_0, local_t2p_l10009_4fb56220fe_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(0.0)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10008_202e7af225_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10009_4fb56220fe_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, True)
                        value_15 = _Cell(value_14)
                        return value_10(value_12, value_15)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_6, value_9))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_3, value_4, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, local_t2p_l10010_9e9912cac3_0, local_t2p_l10011_11798f5644_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433"
    with state._heap.frame(state, (local_t2p_l10010_9e9912cac3_0, local_t2p_l10011_11798f5644_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10010_9e9912cac3_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10010_9e9912cac3_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_6, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l10011_11798f5644_1.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = _roots.keep(0.0)
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_17 = value_14.cells[value_16].get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, local_t2p_l10012_bb4fd76dcd_0, local_t2p_l10013_2b79b0de21_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = True
    with state._heap.frame(state, (local_t2p_l10012_bb4fd76dcd_0, local_t2p_l10013_2b79b0de21_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10012_bb4fd76dcd_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l10013_2b79b0de21_1.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l10014_a784addf44_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l10014_a784addf44_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, local_t2p_l10015_14d4c11b2d_0, local_t2p_l10016_0579901475_1, local_t2p_l10017_1849bbce52_2, local_t2p_l10018_d6f694f71e_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = True
    with state._heap.frame(state, (local_t2p_l10015_14d4c11b2d_0, local_t2p_l10016_0579901475_1, local_t2p_l10017_1849bbce52_2, local_t2p_l10018_d6f694f71e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                local_t2p_l10019_6deff3b298_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l10015_14d4c11b2d_0.get()
                            _roots.operands[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                            _roots.operands[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            _roots.operands[-1].append(value_13)
                            value_14 = local_t2p_l10015_14d4c11b2d_0.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l10018_d6f694f71e_3.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            def value_18(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, capture0, capture1)
                                def clone():
                                    value_19 = capture0.get()
                                    value_20 = _Cell(value_19)
                                    value_21 = capture1.get()
                                    value_22 = _Cell(value_21)
                                    return value_18(value_20, value_22)
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433), (state, capture0, capture1,))
                            value_23 = _roots.keep(value_18(value_15, value_17))
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_24 = value_13.invoke(value_23)
                            _roots.operands[-1].append(value_24)
                            local_t2p_l10019_6deff3b298_5.value = _storage._store_37f69ecb266d05(local_t2p_l10019_6deff3b298_5.value, value_24)
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l10020_1f9226723c_24 = _roots.bind(_Cell(value_8.value))
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l10016_0579901475_1.get()
                                    _roots.operands[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                    _roots.operands[-1].append(value_28)
                                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _roots.operands[-1].append(value_30)
                                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _roots.operands[-1].append(value_32)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = local_t2p_l10020_1f9226723c_24.get()
                                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                            value_35 = _Cell(value_34)
                                            value_36 = _Vector([value_35], 1)
                                            local_t2p_l10021_b7f2bb8b50_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            _roots.heap.poll()
                                        value_38 = _roots.keep(local_t2p_l10021_b7f2bb8b50_36)
                                        value_39 = _roots.keep(value_38)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_30, value_32, value_40)
                                    _roots.operands[-1].append(value_41)
                                    raise _Return(value_41)
                        else:
                            raise
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            with _roots.heap.statement_context:
                value_42 = local_t2p_l10015_14d4c11b2d_0.get()
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l10016_0579901475_1.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _roots.keep(local_t2p_l10019_6deff3b298_5)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, capture0, capture1)
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        return value_51(value_53, value_55)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532), (state, capture0, capture1,))
                value_56 = _roots.keep(value_51(value_48, value_50))
                if value_46 is None:
                    raise PortableFault(1, None)
                value_57 = value_46.invoke(value_56)
                _roots.operands[-1].append(value_57)
                raise _Return(value_57)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, local_t2p_l10022_de08e5a228_0, local_t2p_l10023_0ba0599160_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = True
    with state._heap.frame(state, (local_t2p_l10022_de08e5a228_0, local_t2p_l10023_0ba0599160_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10022_de08e5a228_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l10023_0ba0599160_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l10024_5d7d12f124_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l10024_5d7d12f124_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, local_t2p_l10025_762198bc9a_0, local_t2p_l10026_01f51d0649_1, local_t2p_l10027_30fabf5238_2, local_t2p_l10028_fc67e10808_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34"
    with state._heap.frame(state, (local_t2p_l10025_762198bc9a_0, local_t2p_l10026_01f51d0649_1, local_t2p_l10027_30fabf5238_2, local_t2p_l10028_fc67e10808_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10028_fc67e10808_3.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = _roots.keep(0.0)
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_6.cells):
                    raise PortableFault(1, None)
                value_9 = value_6.cells[value_8].get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l10025_762198bc9a_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_11, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l10029_168670a37c_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l10025_762198bc9a_0.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10026_01f51d0649_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l10029_168670a37c_16.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, capture0, capture1)
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _storage._copy_37f69ecb266d05(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_28(value_30, value_33)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72), (state, capture0, capture1,))
                value_34 = _roots.keep(value_28(value_24, value_27))
                if value_22 is None:
                    raise PortableFault(1, None)
                value_35 = value_22.invoke(value_34)
                _roots.operands[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l10030_9f6d354c8c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l10030_9f6d354c8c_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, local_t2p_l10031_ef50412a97_0, local_t2p_l10032_9b0cfde441_1, local_t2p_l10033_c2097fe1a7_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512"
    with state._heap.frame(state, (local_t2p_l10031_ef50412a97_0, local_t2p_l10032_9b0cfde441_1, local_t2p_l10033_c2097fe1a7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10032_9b0cfde441_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l10033_c2097fe1a7_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l10031_ef50412a97_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, local_t2p_l10034_198dd690b7_0, local_t2p_l10035_763209a05e_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e"
    with state._heap.frame(state, (local_t2p_l10034_198dd690b7_0, local_t2p_l10035_763209a05e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10035_763209a05e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10034_198dd690b7_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_4, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value
