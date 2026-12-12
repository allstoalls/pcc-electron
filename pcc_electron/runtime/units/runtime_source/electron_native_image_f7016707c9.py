# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_native_image_ts_JsNative_947fa7a561(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663665363137343639373636353566363936643631363736353566373437335f73346137333465363137343639373636353439366436313637363534383666373337343566333833373338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(0)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_native_image_ts_JsNative_4b93d07a6b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663665363137343639373636353566363936643631363736353566373437335f73346137333465363137343639373636353439366436313637363534643635373436383666363435663331333033333330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_electron_native_image_ts_JsElectr_3932eeb120(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663665363137343639373636353566363936643631363736353566373437335f7334613733343536633635363337343732366636653465363137343639373636353439366436313637363535663331333033393334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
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
    def _slot_methods_3f3867313a(self):
        return self._cell(4)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(7)

_linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529 = False
def fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_missing__062f9d9529"
    global _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron nativeImage requires its native image host")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1, argument2):
                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_native_image_ts_JsNative_947fa7a561(value_2, value_4, value_6))
                        local_t2p_l13471_0e9bd12208_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l13471_0e9bd12208_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = False
def fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, local_t2p_l13472_52ace86c7d_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea"
    global _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = True
    with state._heap.frame(state, (local_t2p_l13472_52ace86c7d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13472_52ace86c7d_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: Electron nativeImage owner has retired")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, local_t2p_l13473_abdf4a23cb_0, local_t2p_l13474_0accd906eb_1) -> bool:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da"
    with state._heap.frame(state, (local_t2p_l13473_abdf4a23cb_0, local_t2p_l13474_0accd906eb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13474_0accd906eb_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l13473_abdf4a23cb_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _roots.operands[-1].append(value_9)
                    value_10 = local_t2p_l13474_0accd906eb_1.get()
                    _roots.operands[-1].append(value_10)
                    if value_10.tag != 6:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _roots.operands[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, local_t2p_l13475_1c655cd8f2_0, local_t2p_l13476_4a5c2adfc3_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = True
    with state._heap.frame(state, (local_t2p_l13475_1c655cd8f2_0, local_t2p_l13476_4a5c2adfc3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13475_1c655cd8f2_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13476_4a5c2adfc3_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 == 6
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l13475_1c655cd8f2_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                    _roots.operands[-1].append(value_12)
                    value_13 = local_t2p_l13476_4a5c2adfc3_1.get()
                    _roots.operands[-1].append(value_13)
                    if value_13.tag != 6:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _roots.operands[-1].append(value_14)
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_15 = id(value_14) in value_12.entries
                    value_9 = value_15
                if value_9:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l13475_1c655cd8f2_0.get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l13476_4a5c2adfc3_1.get()
                        _roots.operands[-1].append(value_19)
                        if value_19.tag != 6:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_21)
                        if not isinstance(value_18, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                        value_22 = _roots.keep(value_18.entries.get(id(value_20)))
                        if value_22 is None:
                            value_23 = value_21
                        else:
                            value_24 = _storage._copy_37f69ecb266d05(value_22[1], False)
                            _roots.operands[-1].append(value_24)
                            value_23 = value_24
                        value_25 = _roots.keep(value_23)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = _Cell("Illegal invocation: Function must be called on an object of type NativeImage")
                _roots.operands[-1].append(value_26)
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = False
def fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, local_t2p_l13477_6dd02e9c0f_0, local_t2p_l13478_7ba2d39732_1, local_t2p_l13479_5c2a83e06e_2, local_t2p_l13480_650cbed04f_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135"
    global _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135, unit_6ec0dbd18efc, unit_73e301235121, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = True
    with state._heap.frame(state, (local_t2p_l13477_6dd02e9c0f_0, local_t2p_l13478_7ba2d39732_1, local_t2p_l13479_5c2a83e06e_2, local_t2p_l13480_650cbed04f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13477_6dd02e9c0f_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13478_7ba2d39732_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l13481_3e85be5da7_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l13482_6b017b278a_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l13482_6b017b278a_12)
                    value_15 = _roots.keep(value_14)
                local_t2p_l13483_43a183acf2_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l13479_5c2a83e06e_2.get()
                value_18 = value_17 == "setTemplateImage"
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l13479_5c2a83e06e_2.get()
                    value_21 = value_20 == "isMacTemplateImage.set"
                    value_19 = value_21
                if value_19:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l13483_43a183acf2_15.get()
                        _roots.operands[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l13480_650cbed04f_3.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(0.0)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_25, value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(value_23.capacity)
                        try:
                            value_23.cells.append(_Cell(value_31))
                            value_33 = _roots.keep(len(value_23.cells))
                            value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                            if value_23.capacity != value_32:
                                value_23.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l13479_5c2a83e06e_2.get()
                        value_35 = value_34 == "getSize"
                        value_36 = value_35
                        if not value_35:
                            value_37 = local_t2p_l13479_5c2a83e06e_2.get()
                            value_38 = value_37 == "getAspectRatio"
                            value_36 = value_38
                        if value_36:
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l13480_650cbed04f_3.get()
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _roots.keep(len(value_40.cells))
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                value_43 = float(value_42)
                                value_44 = value_43 > 0.0
                                value_45 = value_44
                                if value_44:
                                    value_46 = local_t2p_l13480_650cbed04f_3.get()
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _roots.keep(0.0)
                                    if math.isnan(value_48):
                                        value_48 = 0
                                    elif math.isinf(value_48):
                                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                    else:
                                        value_48 = int(value_48)
                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                    if value_49 < 0 or value_49 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_50 = value_47.cells[value_49].get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                                    value_52 = value_51 != 0
                                    value_45 = value_52
                                if value_45:
                                    with _roots.heap.statement_context:
                                        value_53 = _Cell("t2p: nativeImage scale selection needs its representation protocol")
                                        _roots.operands[-1].append(value_53)
                                        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_53)
                                        _roots.operands[-1].append(value_54)
                                        _roots.operands[0].append(value_54)
                                        return value_54
                                else:
                                    pass
                        else:
                            with _roots.heap.statement_context:
                                value_55 = local_t2p_l13479_5c2a83e06e_2.get()
                                value_56 = value_55 != "isEmpty"
                                value_57 = value_56
                                if value_56:
                                    value_58 = local_t2p_l13479_5c2a83e06e_2.get()
                                    value_59 = value_58 != "getScaleFactors"
                                    value_57 = value_59
                                value_60 = value_57
                                if value_57:
                                    value_61 = local_t2p_l13479_5c2a83e06e_2.get()
                                    value_62 = value_61 != "isTemplateImage"
                                    value_60 = value_62
                                value_63 = value_60
                                if value_60:
                                    value_64 = local_t2p_l13479_5c2a83e06e_2.get()
                                    value_65 = value_64 != "isMacTemplateImage.get"
                                    value_63 = value_65
                                if value_63:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l13479_5c2a83e06e_2.get()
                                        value_67 = "t2p: nativeImage." + value_66
                                        value_68 = value_67 + " requires its original native value protocol"
                                        value_69 = _Cell(value_68)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_69)
                                        _roots.operands[-1].append(value_70)
                                        _roots.operands[0].append(value_70)
                                        return value_70
                                else:
                                    pass
            with _roots.heap.statement_context:
                value_71 = local_t2p_l13479_5c2a83e06e_2.get()
                value_72 = value_71 == "isMacTemplateImage.get"
                if value_72:
                    value_73 = "isTemplateImage"
                else:
                    value_74 = local_t2p_l13479_5c2a83e06e_2.get()
                    value_75 = value_74 == "isMacTemplateImage.set"
                    if value_75:
                        value_76 = "setTemplateImage"
                    else:
                        value_77 = local_t2p_l13479_5c2a83e06e_2.get()
                        value_76 = value_77
                    value_73 = value_76
                local_t2p_l13484_d49c2db40b_77 = value_73
            with _roots.heap.statement_context:
                value_79 = local_t2p_l13477_6dd02e9c0f_0.get()
                _roots.operands[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _roots.operands[-1].append(value_80)
                value_81 = (value_80._fields[6].get() if value_80._addressed & (1 << 6) else value_80._fields[6])
                _roots.operands[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _roots.operands[-1].append(value_82)
                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l13484_d49c2db40b_77
                value_85 = local_t2p_l13481_3e85be5da7_10.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l13483_43a183acf2_15.get()
                _roots.operands[-1].append(value_87)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_88 = value_83.invoke(value_84, value_86, value_87)
                _roots.operands[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = False
def fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, local_t2p_l13485_68b0a7fbc2_0, local_t2p_l13486_672c8bc270_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8"
    global _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8, unit_232313f05355, unit_6ec0dbd18efc, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = True
    with state._heap.frame(state, (local_t2p_l13485_68b0a7fbc2_0, local_t2p_l13486_672c8bc270_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13486_672c8bc270_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l13487_69ea66e2c2_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l13487_69ea66e2c2_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("NativeImage.instance")
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l13485_68b0a7fbc2_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_14, value_15, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l13487_69ea66e2c2_10.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                value_26 = value_25 == 6
                if value_26:
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l13487_69ea66e2c2_10.get()
                            if value_29.tag != 6:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_28 = value_31
                        except PortableFault as value_32:
                            value_27 = value_32
                            value_28 = None
                        if value_27 is not None:
                            raise value_27
                        value_28._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_33 = local_t2p_l13487_69ea66e2c2_10.get()
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, local_t2p_l13488_a857fe2998_0, local_t2p_l13489_87f3ed31df_1, local_t2p_l13490_52e276513f_2):
    "Generated function: fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6"
    with state._heap.frame(state, (local_t2p_l13488_a857fe2998_0, local_t2p_l13489_87f3ed31df_1, local_t2p_l13490_52e276513f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13488_a857fe2998_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13488_a857fe2998_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13489_87f3ed31df_1.get()
                value_13 = local_t2p_l13490_52e276513f_2.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_14 = value_11.invoke(value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l13491_a0442928d7_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l13488_a857fe2998_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13488_a857fe2998_0.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_17, value_22)
                _roots.operands[-1].append(value_23)
                local_t2p_l13492_ff7a837c04_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                value_25 = local_t2p_l13492_ff7a837c04_23.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                value_27 = value_26 == 6
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l13488_a857fe2998_0.get()
                        _roots.operands[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l13492_ff7a837c04_23.get()
                        _roots.operands[-1].append(value_31)
                        if value_31.tag != 6:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l13491_a0442928d7_14.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        if not isinstance(value_30, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_30.check(state._heap, value_32, 1, "t2p: invalid weak-table handle")
                        value_30.set_entry(value_32, value_34)
                else:
                    pass
            try:
                value_35 = local_t2p_l13492_ff7a837c04_23.get()
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, local_t2p_l13493_4187ca3768_0, local_t2p_l13494_70369eb1d6_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = True
    with state._heap.frame(state, (local_t2p_l13493_4187ca3768_0, local_t2p_l13494_70369eb1d6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13493_4187ca3768_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13494_70369eb1d6_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 == 4
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l13494_70369eb1d6_1.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l13494_70369eb1d6_1.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(True)
                            _roots.operands[-1].append(value_16)
                            value_17 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_15, value_16)
                            local_t2p_l13495_8e4bc036da_17 = value_17
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l13493_4187ca3768_0.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell("createFromPath")
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l13495_8e4bc036da_17
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_20, value_21, value_23)
                            _roots.operands[-1].append(value_24)
                            local_t2p_l13496_ce76586235_24 = _roots.bind(_Cell(value_24))
                        with _roots.heap.statement_context:
                            value_26 = local_t2p_l13493_4187ca3768_0.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = local_t2p_l13496_ce76586235_24.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell("isEmpty")
                            _roots.operands[-1].append(value_31)
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l13497_9ab5d215bf_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    _roots.heap.poll()
                                value_34 = _roots.keep(local_t2p_l13497_9ab5d215bf_32)
                                value_35 = _roots.keep(value_34)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_27, value_30, value_31, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_38)
                            if value_39:
                                with _roots.heap.statement_context:
                                    value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = local_t2p_l13495_8e4bc036da_17
                                    value_43 = "Failed to load image from path '" + value_42
                                    value_44 = value_43 + "'"
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_41, value_45)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_47)
                                    _roots.operands[-1].append(value_48)
                                    _roots.operands[0].append(value_48)
                                    return value_48
                            else:
                                pass
                        try:
                            value_49 = local_t2p_l13496_ce76586235_24.get()
                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                            _roots.operands[0].append(value_50)
                            return value_50
                        finally:
                            _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l13493_4187ca3768_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l13494_70369eb1d6_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, value_52, value_55)
                if value_56:
                    try:
                        value_57 = local_t2p_l13494_70369eb1d6_1.get()
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[0].append(value_58)
                        return value_58
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("Argument must be a file path or a NativeImage")
                _roots.operands[-1].append(value_61)
                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_60, value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_63)
                _roots.operands[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101, unit_be1e21d1ef0d
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalObject_6264____196262e3da(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, local_t2p_l13498_c5f14af6c7_0):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = True
    with state._heap.frame(state, (local_t2p_l13498_c5f14af6c7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l13499_89e2cd2025_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13499_89e2cd2025_2.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l13498_c5f14af6c7_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l13500_84b2ecb1cc_10 = _roots.bind(_Cell(value_10))
                            finally:
                                _roots.heap.poll()
                            value_12 = _roots.keep(local_t2p_l13500_84b2ecb1cc_10)
                            value_13 = _roots.keep(value_12)
                        value_14 = _roots.keep(_WeakMap(state._heap))
                        value_15 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(Type_t2p_rt_electron_native_image_ts_JsElectr_3932eeb120(value_4, value_5, value_7, value_9, value_13, value_14, value_15, True))
                        local_t2p_l13501_acb61442ca_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l13501_acb61442ca_16)
                    value_19 = _roots.keep(value_18)
                local_t2p_l13502_ca8d9edcfc_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = _roots.keep(None)
                try:
                    value_23 = local_t2p_l13502_ca8d9edcfc_19.get()
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _roots.operands[-1].append(value_24)
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                value_26 = _Cell("NativeImage")
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l13499_89e2cd2025_2.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _Cell(value_36)
                        return value_32(value_35, value_37)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3), (state, capture0, capture1,))
                value_38 = _roots.keep(value_32(value_29, value_31))
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, value_26, value_39)
                _roots.operands[-1].append(value_40)
                if value_21 is not None:
                    raise value_21
                value_22._cell(1).value = _storage._store_37f69ecb266d05(value_22._cell(1).value, value_40)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("prototype")
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l13499_89e2cd2025_2.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(True)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(False)
                _roots.operands[-1].append(value_52)
                value_53 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_45, value_46, value_49, value_50, value_51, value_52)
            with _roots.heap.statement_context:
                value_54 = local_t2p_l13499_89e2cd2025_2.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("constructor")
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _roots.operands[-1].append(value_59)
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(True)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(True)
                _roots.operands[-1].append(value_65)
                value_66 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_56, value_57, value_62, value_63, value_64, value_65)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_67 = [_Cell(item) for item in ("toPNG", "toJPEG", "toBitmap", "getBitmap", "getScaleFactors", "getNativeHandle", "toDataURL", "isEmpty", "getSize", "setTemplateImage", "isTemplateImage", "isMacTemplateImage.get", "isMacTemplateImage.set", "resize", "crop", "getAspectRatio", "addRepresentation",)]
                        value_68 = _Vector(value_67, 17)
                        local_t2p_l13503_5f5482c076_68 = _roots.bind(_Cell(value_68))
                    finally:
                        _roots.heap.poll()
                    value_70 = _roots.keep(local_t2p_l13503_5f5482c076_68)
                    value_71 = _roots.keep(value_70)
                local_t2p_l13504_8b3535292d_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13505_7b66825744_72 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_74 = local_t2p_l13505_7b66825744_72
                            value_75 = local_t2p_l13504_8b3535292d_71.get()
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            value_77 = len(value_76.cells)
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_74 < value_79
                            value_81 = value_80
                        finally:
                            _roots.heap.poll()
                        if not value_81:
                            break
                        try:
                            try:
                                value_82 = local_t2p_l13504_8b3535292d_71.get()
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                value_84 = local_t2p_l13505_7b66825744_72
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
                                value_87 = value_83.cells[value_86].get()
                                local_t2p_l13506_c7e8e8da4f_87 = value_87
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_89 = local_t2p_l13502_ca8d9edcfc_19.get()
                                _roots.operands[-1].append(value_89)
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                                _roots.operands[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _roots.operands[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_93 = local_t2p_l13506_c7e8e8da4f_87
                                        value_94 = local_t2p_l13506_c7e8e8da4f_87
                                        value_95 = "NativeImage.instance." + value_94
                                        value_96 = _Cell(value_95)
                                        _roots.operands[-1].append(value_96)
                                        value_97 = local_t2p_l13502_ca8d9edcfc_19.get()
                                        _roots.operands[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _roots.operands[-1].append(value_98)
                                        value_99 = local_t2p_l13506_c7e8e8da4f_87
                                        value_100 = _Cell(value_99)
                                        _roots.operands[-1].append(value_100)
                                        def value_101(capture0, capture1):
                                            def invoke(argument2, argument3):
                                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                value_102 = capture0.get()
                                                value_103 = _Cell(value_102)
                                                value_104 = capture1.get()
                                                value_105 = _Cell(value_104)
                                                return value_101(value_103, value_105)
                                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2), (state, capture0, capture1,))
                                        value_106 = _roots.keep(value_101(value_98, value_100))
                                        value_107 = _Cell(value_106)
                                        _roots.operands[-1].append(value_107)
                                        value_108 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_96, value_107)
                                        _roots.operands[-1].append(value_108)
                                        value_109 = _roots.keep(Type_t2p_rt_electron_native_image_ts_JsNative_4b93d07a6b(value_93, value_108))
                                        local_t2p_l13507_9e1affbfde_109 = _roots.bind(_Cell(value_109))
                                    value_111 = _roots.keep(local_t2p_l13507_9e1affbfde_109)
                                    value_112 = _roots.keep(value_111)
                                value_113 = _roots.keep(value_92.capacity)
                                try:
                                    value_92.cells.append(_Cell(value_112))
                                    value_114 = _roots.keep(len(value_92.cells))
                                    value_92.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                    if value_92.capacity != value_113:
                                        value_92.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_115 = local_t2p_l13505_7b66825744_72
                                value_116 = value_115 + 1.0
                                local_t2p_l13505_7b66825744_72 = value_116
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_117 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[-1].append(value_117)
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _roots.operands[-1].append(value_118)
                value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                _roots.operands[-1].append(value_119)
                value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell("nativeImage")
                _roots.operands[-1].append(value_122)
                value_123 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                def value_125(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb(state, capture0, _Cell(argument1))
                    def clone():
                        value_126 = capture0.get()
                        value_127 = _Cell(value_126)
                        return value_125(value_127)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb), (state, capture0,))
                value_128 = _roots.keep(value_125(value_124))
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_121, value_122, value_129)
            try:
                value_131 = local_t2p_l13502_ca8d9edcfc_19.get()
                _roots.operands[0].append(value_131)
                return value_131
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594(state, local_t2p_l13508_6de44b6c92_0, local_t2p_l13509_6f8d8983f1_1) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594"
    with state._heap.frame(state, (local_t2p_l13508_6de44b6c92_0, local_t2p_l13509_6f8d8983f1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13508_6de44b6c92_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l13508_6de44b6c92_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l13509_6f8d8983f1_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(6).value = value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, local_t2p_l13510_5bcf76b315_0):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7"
    with state._heap.frame(state, (local_t2p_l13510_5bcf76b315_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13510_5bcf76b315_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l13510_5bcf76b315_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(7).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l13510_5bcf76b315_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = _roots.keep(_WeakMap(state._heap))
                if value_13 is not None:
                    raise value_13
                value_14._cell(5).value = value_18
            try:
                value_19 = local_t2p_l13510_5bcf76b315_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
                local_t2p_l13511_9525553b46_21 = _roots.bind(_Cell(value_21))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_23 = _roots.keep(None)
                try:
                    value_25 = local_t2p_l13510_5bcf76b315_0.get()
                    _roots.operands[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _roots.operands[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
                _roots.operands[-1].append(value_28)
                if value_23 is not None:
                    raise value_23
                value_24._cell(6).value = value_28
            with _roots.heap.statement_context:
                value_29 = local_t2p_l13511_9525553b46_21.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0(state, capture0)
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1(state, local_t2p_l13512_b6b2f554b6_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1"
    with state._heap.frame(state, (local_t2p_l13512_b6b2f554b6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13512_b6b2f554b6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l13513_64b5c0621f_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13513_64b5c0621f_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660(state, local_t2p_l13514_e29abc4e4e_0, local_t2p_l13515_c6c4424af1_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660"
    with state._heap.frame(state, (local_t2p_l13514_e29abc4e4e_0, local_t2p_l13515_c6c4424af1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63(state, local_t2p_l13516_58b47ffa40_0, local_t2p_l13517_1990d45283_1, local_t2p_l13518_8a928d8172_2):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63"
    with state._heap.frame(state, (local_t2p_l13516_58b47ffa40_0, local_t2p_l13517_1990d45283_1, local_t2p_l13518_8a928d8172_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf(state, local_t2p_l13519_ef7cbc937f_0, local_t2p_l13520_93a7f83238_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = True
    with state._heap.frame(state, (local_t2p_l13519_ef7cbc937f_0, local_t2p_l13520_93a7f83238_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13521_996f70a8f1_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l13521_996f70a8f1_2
                            value_5 = local_t2p_l13519_ef7cbc937f_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l13519_ef7cbc937f_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l13521_996f70a8f1_2
                                value_19 = _roots.keep(value_18)
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l13520_93a7f83238_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l13519_ef7cbc937f_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l13521_996f70a8f1_2
                                        value_31 = value_30
                                        if math.isnan(value_31):
                                            value_31 = 0
                                        elif math.isinf(value_31):
                                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                        else:
                                            value_31 = int(value_31)
                                        value_32 = int(value_31) & ((1 << 64) - 1)
                                        if value_32 < 0 or value_32 >= len(value_29.cells):
                                            raise PortableFault(1, None)
                                        value_33 = value_29.cells[value_32].get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                        _roots.operands[0].append(value_36)
                                        return value_36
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
                                value_37 = local_t2p_l13521_996f70a8f1_2
                                value_38 = value_37 + 1.0
                                local_t2p_l13521_996f70a8f1_2 = value_38
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_39 = _Cell("t2p: native image member was not installed")
                _roots.operands[-1].append(value_39)
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_39)
                _roots.operands[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, local_t2p_l13522_7ca9df55a5_0, local_t2p_l13523_f05d0d3454_1, local_t2p_l13524_42e5cb6dd8_2, local_t2p_l13525_1c44873957_3, local_t2p_l13526_8c8b67ad2f_4, local_t2p_l13527_9be226ad61_5):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, unit_232313f05355, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = True
    with state._heap.frame(state, (local_t2p_l13522_7ca9df55a5_0, local_t2p_l13523_f05d0d3454_1, local_t2p_l13524_42e5cb6dd8_2, local_t2p_l13525_1c44873957_3, local_t2p_l13526_8c8b67ad2f_4, local_t2p_l13527_9be226ad61_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13525_1c44873957_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    value_11 = local_t2p_l13526_8c8b67ad2f_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l13523_f05d0d3454_1.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_13, value_18)
                    _roots.operands[-1].append(value_19)
                    value_10 = value_19
                else:
                    value_20 = local_t2p_l13523_f05d0d3454_1.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = local_t2p_l13525_1c44873957_3.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = local_t2p_l13524_42e5cb6dd8_2.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_24, value_27)
                    value_29 = _roots.keep(not (value_28))
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l13526_8c8b67ad2f_4.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                        value_33 = value_32 == 6
                        value_30 = value_33
                    if value_30:
                        value_35 = local_t2p_l13526_8c8b67ad2f_4.get()
                        _roots.operands[-1].append(value_35)
                        if value_35.tag != 6:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_34 = value_39
                    else:
                        value_40 = local_t2p_l13522_7ca9df55a5_0.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_34 = value_41
                    value_42 = _Cell(value_34)
                    _roots.operands[-1].append(value_42)
                    value_43 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_21, value_42)
                    _roots.operands[-1].append(value_43)
                    value_10 = value_43
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2(state, local_t2p_l13528_50c8ef2691_0, local_t2p_l13529_08e7537958_1, local_t2p_l13530_9dfe02dbb5_2, local_t2p_l13531_1490b72aae_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2"
    with state._heap.frame(state, (local_t2p_l13528_50c8ef2691_0, local_t2p_l13529_08e7537958_1, local_t2p_l13530_9dfe02dbb5_2, local_t2p_l13531_1490b72aae_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13528_50c8ef2691_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13530_9dfe02dbb5_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13529_08e7537958_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13531_1490b72aae_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_6, value_9, value_11, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad(state, local_t2p_l13532_27c75f946d_0, local_t2p_l13533_71b1a76ab7_1, local_t2p_l13534_40c44b869f_2, local_t2p_l13535_4a5e6733c6_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad, unit_6ec0dbd18efc, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = True
    with state._heap.frame(state, (local_t2p_l13532_27c75f946d_0, local_t2p_l13533_71b1a76ab7_1, local_t2p_l13534_40c44b869f_2, local_t2p_l13535_4a5e6733c6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13533_71b1a76ab7_1.get()
                value_6 = value_5 == "createEmpty"
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l13532_27c75f946d_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l13533_71b1a76ab7_1.get()
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("")
                        _roots.operands[-1].append(value_11)
                        value_12 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_8, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l13533_71b1a76ab7_1.get()
                value_14 = value_13 == "createFromPath"
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l13532_27c75f946d_0.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l13533_71b1a76ab7_1.get()
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l13535_4a5e6733c6_3.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(0.0)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(True)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_16, value_18, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l13533_71b1a76ab7_1.get()
                value_29 = "t2p: nativeImage." + value_28
                value_30 = value_29 + " requires its original native value protocol"
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb(state, local_t2p_l13536_74464cc068_0, local_t2p_l13537_79705e40d1_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = True
    with state._heap.frame(state, (local_t2p_l13536_74464cc068_0, local_t2p_l13537_79705e40d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13537_79705e40d1_1.get()
                value_4 = "nativeImage." + value_3
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13536_74464cc068_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13537_79705e40d1_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_5, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0(state, local_t2p_l13538_b772a251b8_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0"
    with state._heap.frame(state, (local_t2p_l13538_b772a251b8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13538_b772a251b8_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            return None
        except _Return as returned:
            return returned.value
