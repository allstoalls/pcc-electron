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
    global _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_missing__062f9d9529 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron nativeImage requires its native image host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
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
                        local_t2p_l24550_a4388215b3_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l24550_a4388215b3_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = False
def fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, local_t2p_l24551_bfda9f9a9c_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea"
    global _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea = True
    with state._heap.frame(state, (local_t2p_l24551_bfda9f9a9c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24551_bfda9f9a9c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron nativeImage owner has retired")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, local_t2p_l24552_eab541dd15_0, local_t2p_l24553_e01cd26dc0_1) -> bool:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da"
    with state._heap.frame(state, (local_t2p_l24552_eab541dd15_0, local_t2p_l24553_e01cd26dc0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24553_e01cd26dc0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l24552_eab541dd15_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l24553_e01cd26dc0_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, local_t2p_l24554_b7527c909b_0, local_t2p_l24555_4ca39eeb8b_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57 = True
    with state._heap.frame(state, (local_t2p_l24554_b7527c909b_0, local_t2p_l24555_4ca39eeb8b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24554_b7527c909b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24555_4ca39eeb8b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l24554_b7527c909b_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l24555_4ca39eeb8b_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_15 = id(value_14) in value_12.entries
                    value_9 = value_15
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l24554_b7527c909b_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l24555_4ca39eeb8b_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_21)
                        if not isinstance(value_18, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                        value_22 = _roots.keep(value_18.entries.get(id(value_20)))
                        if value_22 is None:
                            value_23 = value_21
                        else:
                            value_24 = _storage._copy_722c8d56560652(value_22[1], False)
                            _stmt_stack[-1].append(value_24)
                            value_23 = value_24
                        value_25 = _roots.keep(value_23)
                        _roots.operands[0].append(value_25)
                        return value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("Illegal invocation: Function must be called on an object of type NativeImage")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = False
def fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, local_t2p_l24556_b35c933977_0, local_t2p_l24557_99cf766380_1, local_t2p_l24558_ff5b4eb3e7_2, local_t2p_l24559_dcc359df2d_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135"
    global _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135 = True
    with state._heap.frame(state, (local_t2p_l24556_b35c933977_0, local_t2p_l24557_99cf766380_1, local_t2p_l24558_ff5b4eb3e7_2, local_t2p_l24559_dcc359df2d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24556_b35c933977_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24557_99cf766380_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l24560_36df48f87e_10 = value_10
                _roots.scopes[-1].append(local_t2p_l24560_36df48f87e_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l24561_b6500414ec_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l24561_b6500414ec_12)
                    value_15 = value_14
                local_t2p_l24562_a1b8f0c477_15 = value_15
                _roots.scopes[-1].append(local_t2p_l24562_a1b8f0c477_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l24558_ff5b4eb3e7_2.get()
                value_18 = value_17 == "setTemplateImage"
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l24558_ff5b4eb3e7_2.get()
                    value_21 = value_20 == "isMacTemplateImage.set"
                    value_19 = value_21
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l24562_a1b8f0c477_15
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l24559_dcc359df2d_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(0.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = value_23.capacity
                        try:
                            value_23.cells.append(_Cell(value_31))
                            value_33 = len(value_23.cells)
                            value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                            if value_23.capacity != value_32:
                                value_23.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l24558_ff5b4eb3e7_2.get()
                        value_35 = value_34 == "getSize"
                        value_36 = value_35
                        if not value_35:
                            value_37 = local_t2p_l24558_ff5b4eb3e7_2.get()
                            value_38 = value_37 == "getAspectRatio"
                            value_36 = value_38
                        if value_36:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l24559_dcc359df2d_3.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = len(value_40.cells)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                value_43 = float(value_42)
                                value_44 = value_43 > 0.0
                                value_45 = value_44
                                if value_44:
                                    value_46 = local_t2p_l24559_dcc359df2d_3.get()
                                    _stmt_stack[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = 0.0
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
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                                    value_52 = value_51 != 0
                                    value_45 = value_52
                                if value_45:
                                    with _roots.heap.statement_context:
                                        value_53 = _Cell("t2p: nativeImage scale selection needs its representation protocol")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        _roots.operands[0].append(value_54)
                                        return value_54
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l24558_ff5b4eb3e7_2.get()
                                value_56 = value_55 != "isEmpty"
                                value_57 = value_56
                                if value_56:
                                    value_58 = local_t2p_l24558_ff5b4eb3e7_2.get()
                                    value_59 = value_58 != "getScaleFactors"
                                    value_57 = value_59
                                value_60 = value_57
                                if value_57:
                                    value_61 = local_t2p_l24558_ff5b4eb3e7_2.get()
                                    value_62 = value_61 != "isTemplateImage"
                                    value_60 = value_62
                                value_63 = value_60
                                if value_60:
                                    value_64 = local_t2p_l24558_ff5b4eb3e7_2.get()
                                    value_65 = value_64 != "isMacTemplateImage.get"
                                    value_63 = value_65
                                if value_63:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l24558_ff5b4eb3e7_2.get()
                                        value_67 = "t2p: nativeImage." + value_66
                                        value_68 = value_67 + " requires its original native value protocol"
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        _roots.operands[0].append(value_70)
                                        return value_70
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l24558_ff5b4eb3e7_2.get()
                value_72 = value_71 == "isMacTemplateImage.get"
                if value_72:
                    value_73 = "isTemplateImage"
                else:
                    value_74 = local_t2p_l24558_ff5b4eb3e7_2.get()
                    value_75 = value_74 == "isMacTemplateImage.set"
                    if value_75:
                        value_76 = "setTemplateImage"
                    else:
                        value_77 = local_t2p_l24558_ff5b4eb3e7_2.get()
                        value_76 = value_77
                    value_73 = value_76
                local_t2p_l24563_4dbe8f7992_77 = value_73
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l24556_b35c933977_0.get()
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[6].get() if value_80._addressed & (1 << 6) else value_80._fields[6])
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l24563_4dbe8f7992_77
                value_85 = local_t2p_l24560_36df48f87e_10
                value_86 = _storage._copy_722c8d56560652(value_85, False)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l24562_a1b8f0c477_15
                if value_83 is None:
                    raise PortableFault(1, None)
                value_88 = value_83.invoke(value_84, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = False
def fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, local_t2p_l24564_53875b45ff_0, local_t2p_l24565_bd07ec261f_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8"
    global _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8 = True
    with state._heap.frame(state, (local_t2p_l24564_53875b45ff_0, local_t2p_l24565_bd07ec261f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24565_bd07ec261f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l24566_cce90dce4f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l24566_cce90dce4f_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l24566_cce90dce4f_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("NativeImage.instance")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l24564_53875b45ff_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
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
                _stmt_stack[-1].append(value_22)
                value_23 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_14, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l24566_cce90dce4f_10
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 7
                if value_26:
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l24566_cce90dce4f_10
                            if value_29.tag != 7:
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
                        value_28._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = local_t2p_l24566_cce90dce4f_10
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, local_t2p_l24567_47ff1803ed_0, local_t2p_l24568_a89ca42421_1, local_t2p_l24569_d0688e66ff_2):
    "Generated function: fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6"
    with state._heap.frame(state, (local_t2p_l24567_47ff1803ed_0, local_t2p_l24568_a89ca42421_1, local_t2p_l24569_d0688e66ff_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24567_47ff1803ed_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24567_47ff1803ed_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24568_a89ca42421_1.get()
                value_13 = local_t2p_l24569_d0688e66ff_2.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_14 = value_11.invoke(value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l24570_94c1dbe370_14 = value_14
                _roots.scopes[-1].append(local_t2p_l24570_94c1dbe370_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l24567_47ff1803ed_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24567_47ff1803ed_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l24571_0713b15fc9_23 = value_23
                _roots.scopes[-1].append(local_t2p_l24571_0713b15fc9_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l24571_0713b15fc9_23
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 7
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l24567_47ff1803ed_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l24571_0713b15fc9_23
                        if value_31.tag != 7:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l24570_94c1dbe370_14
                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        if not isinstance(value_30, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_30.check(state._heap, value_32, 1, "t2p: invalid weak-table handle")
                        value_30.set_entry(value_32, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = local_t2p_l24571_0713b15fc9_23
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, local_t2p_l24572_7172efe893_0, local_t2p_l24573_9ff96be730_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266, unit_4d89f1d7a209, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266 = True
    with state._heap.frame(state, (local_t2p_l24572_7172efe893_0, local_t2p_l24573_9ff96be730_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24572_7172efe893_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24573_9ff96be730_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 4
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l24573_9ff96be730_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l24573_9ff96be730_1.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._copy_722c8d56560652(value_13, False)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(True)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_15, value_16)
                            local_t2p_l24574_18791b735b_17 = value_17
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l24572_7172efe893_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell("createFromPath")
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l24574_18791b735b_17
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_20, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l24575_154d3819a2_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l24575_154d3819a2_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l24572_7172efe893_0.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l24575_154d3819a2_24
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("isEmpty")
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l24576_d02c930ca0_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l24576_d02c930ca0_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_27, value_30, value_31, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38)
                            if value_39:
                                _stmt_stack.append([])
                                try:
                                    value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l24574_18791b735b_17
                                    value_43 = "Failed to load image from path '" + value_42
                                    value_44 = value_43 + "'"
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_41, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    _roots.operands[0].append(value_48)
                                    return value_48
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_49 = local_t2p_l24575_154d3819a2_24
                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                            _roots.operands[0].append(value_50)
                            return value_50
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l24572_7172efe893_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l24573_9ff96be730_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_electron_native_image_ts_jsElectr_3d37e3b9da(state, value_52, value_55)
                if value_56:
                    try:
                        value_57 = local_t2p_l24573_9ff96be730_1.get()
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _roots.operands[0].append(value_58)
                        return value_58
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("Argument must be a file path or a NativeImage")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101(state):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_0a72e5e101 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4807____1ab82e4ab7(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = False
def fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87(state, local_t2p_l24577_cb3c1f4fc4_0):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87"
    global _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87, unit_232313f05355, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_native_image_ts_jsElectr_2969963b87 = True
    with state._heap.frame(state, (local_t2p_l24577_cb3c1f4fc4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l24578_53ea8e5c82_2 = value_2
                _roots.scopes[-1].append(local_t2p_l24578_53ea8e5c82_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24578_53ea8e5c82_2
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24577_cb3c1f4fc4_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l24579_cde2cc135e_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l24579_cde2cc135e_10)
                            value_13 = value_12
                        value_14 = _roots.keep(_WeakMap(state._heap))
                        value_15 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(Type_t2p_rt_electron_native_image_ts_JsElectr_3932eeb120(value_4, value_5, value_7, value_9, value_13, value_14, value_15, True))
                        local_t2p_l24580_0cbda2d5b0_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l24580_0cbda2d5b0_16)
                    value_19 = value_18
                local_t2p_l24581_74797f2520_19 = value_19
                _roots.scopes[-1].append(local_t2p_l24581_74797f2520_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l24581_74797f2520_19
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                value_26 = _Cell("NativeImage")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l24578_53ea8e5c82_2
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l24581_74797f2520_19
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_722c8d56560652(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _Cell(value_36)
                        return value_32(value_35, value_37)
                    return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3), (state, capture0, capture1,))
                value_38 = _roots.keep(value_32(value_29, value_31))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, value_26, value_39)
                _stmt_stack[-1].append(value_40)
                if value_21 is not None:
                    raise value_21
                value_22._cell(1).value = _storage._store_722c8d56560652(value_22._cell(1).value, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l24581_74797f2520_19
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l24578_53ea8e5c82_2
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_45, value_46, value_49, value_50, value_51, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l24578_53ea8e5c82_2
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("constructor")
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l24581_74797f2520_19
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_56, value_57, value_62, value_63, value_64, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_67 = [_Cell(item) for item in ("toPNG", "toJPEG", "toBitmap", "getBitmap", "getScaleFactors", "getNativeHandle", "toDataURL", "isEmpty", "getSize", "setTemplateImage", "isTemplateImage", "isMacTemplateImage.get", "isMacTemplateImage.set", "resize", "crop", "getAspectRatio", "addRepresentation",)]
                        value_68 = _Vector(value_67, 17)
                        local_t2p_l24582_5019d10bc9_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l24582_5019d10bc9_68)
                    value_71 = value_70
                local_t2p_l24583_df3a3c9dec_71 = value_71
                _roots.scopes[-1].append(local_t2p_l24583_df3a3c9dec_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24584_9d270eba27_72 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_74 = local_t2p_l24584_9d270eba27_72
                            value_75 = local_t2p_l24583_df3a3c9dec_71
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            value_77 = len(value_76.cells)
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_74 < value_79
                            value_81 = value_80
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_81:
                            break
                        try:
                            try:
                                value_82 = local_t2p_l24583_df3a3c9dec_71
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                value_84 = local_t2p_l24584_9d270eba27_72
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
                                local_t2p_l24585_e6a9cb5943_87 = value_87
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l24581_74797f2520_19
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_93 = local_t2p_l24585_e6a9cb5943_87
                                        value_94 = local_t2p_l24585_e6a9cb5943_87
                                        value_95 = "NativeImage.instance." + value_94
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l24581_74797f2520_19
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = local_t2p_l24585_e6a9cb5943_87
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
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
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_96, value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _roots.keep(Type_t2p_rt_electron_native_image_ts_JsNative_4b93d07a6b(value_93, value_108))
                                        local_t2p_l24586_f8dc149ebb_109 = _roots.bind(_Cell(value_109))
                                    value_111 = _roots.keep(local_t2p_l24586_f8dc149ebb_109)
                                    value_112 = value_111
                                value_113 = value_92.capacity
                                try:
                                    value_92.cells.append(_Cell(value_112))
                                    value_114 = len(value_92.cells)
                                    value_92.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                    if value_92.capacity != value_113:
                                        value_92.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_115 = local_t2p_l24584_9d270eba27_72
                                value_116 = value_115 + 1.0
                                local_t2p_l24584_9d270eba27_72 = value_116
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l24581_74797f2520_19
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                _stmt_stack[-1].append(value_119)
                value_120 = _storage._copy_722c8d56560652(value_119, False)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("nativeImage")
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l24581_74797f2520_19
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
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
                _stmt_stack[-1].append(value_129)
                value_130 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_121, value_122, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_131 = local_t2p_l24581_74797f2520_19
                _roots.operands[0].append(value_131)
                return value_131
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594(state, local_t2p_l24587_b9dac1a071_0, local_t2p_l24588_a20660440c_1) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_aacfa55594"
    with state._heap.frame(state, (local_t2p_l24587_b9dac1a071_0, local_t2p_l24588_a20660440c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24587_b9dac1a071_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_native_image_ts_ensure_1_d986cfeeea(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l24587_b9dac1a071_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l24588_a20660440c_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(6).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, local_t2p_l24589_e0089f5b52_0):
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7"
    with state._heap.frame(state, (local_t2p_l24589_e0089f5b52_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24589_e0089f5b52_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9, invoke, clone, state._function_code(fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l24589_e0089f5b52_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l24589_e0089f5b52_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = _roots.keep(_WeakMap(state._heap))
                if value_13 is not None:
                    raise value_13
                value_14._cell(5).value = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = local_t2p_l24589_e0089f5b52_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
                local_t2p_l24590_be6cdd6d3c_21 = value_21
                _roots.scopes[-1].append(local_t2p_l24590_be6cdd6d3c_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l24589_e0089f5b52_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = fn_t2p_rt_electron_native_image_ts_absent_1_c7effcd38f(state)
                _stmt_stack[-1].append(value_28)
                if value_23 is not None:
                    raise value_23
                value_24._cell(6).value = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l24590_be6cdd6d3c_21
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1(state, local_t2p_l24591_1a2027538c_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_jsElectr_0f00c1e5b1"
    with state._heap.frame(state, (local_t2p_l24591_1a2027538c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24591_1a2027538c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_native_image_ts_jsElectr_49a5e03ff7(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l24592_e58566f1f6_4 = value_4
                _roots.scopes[-1].append(local_t2p_l24592_e58566f1f6_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24592_e58566f1f6_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660(state, local_t2p_l24593_f069dbe2fa_0, local_t2p_l24594_a9c766c906_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b1eecf1660"
    with state._heap.frame(state, (local_t2p_l24593_f069dbe2fa_0, local_t2p_l24594_a9c766c906_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63(state, local_t2p_l24595_bf13cfa5dd_0, local_t2p_l24596_f08ff584d8_1, local_t2p_l24597_ad049ff245_2):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_20708c9b63"
    with state._heap.frame(state, (local_t2p_l24595_bf13cfa5dd_0, local_t2p_l24596_f08ff584d8_1, local_t2p_l24597_ad049ff245_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_electron_native_image_ts_missing__062f9d9529(state)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_4c4960354a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf(state, local_t2p_l24598_58da39650b_0, local_t2p_l24599_0ffc3ed440_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_b72d55c0bf = True
    with state._heap.frame(state, (local_t2p_l24598_58da39650b_0, local_t2p_l24599_0ffc3ed440_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24600_059b84603d_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l24600_059b84603d_2
                            value_5 = local_t2p_l24598_58da39650b_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l24598_58da39650b_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l24600_059b84603d_2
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l24599_0ffc3ed440_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l24598_58da39650b_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l24600_059b84603d_2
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
                                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                                        _roots.operands[0].append(value_36)
                                        return value_36
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l24600_059b84603d_2
                                value_38 = value_37 + 1.0
                                local_t2p_l24600_059b84603d_2 = value_38
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("t2p: native image member was not installed")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3(state, local_t2p_l24601_5bc732a7b5_0, local_t2p_l24602_4ec9e21009_1, local_t2p_l24603_c2e3d4e947_2, local_t2p_l24604_28bbebc0d6_3, local_t2p_l24605_a54e8fa753_4, local_t2p_l24606_935031e8a1_5):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3, unit_6ec0dbd18efc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_119934aaf3 = True
    with state._heap.frame(state, (local_t2p_l24601_5bc732a7b5_0, local_t2p_l24602_4ec9e21009_1, local_t2p_l24603_c2e3d4e947_2, local_t2p_l24604_28bbebc0d6_3, local_t2p_l24605_a54e8fa753_4, local_t2p_l24606_935031e8a1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24604_28bbebc0d6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    value_11 = local_t2p_l24605_a54e8fa753_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l24602_4ec9e21009_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_13, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_10 = value_19
                else:
                    value_20 = local_t2p_l24602_4ec9e21009_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l24604_28bbebc0d6_3.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l24603_c2e3d4e947_2.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_24, value_27)
                    value_29 = not (value_28)
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l24605_a54e8fa753_4.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                        value_33 = value_32 == 7
                        value_30 = value_33
                    if value_30:
                        value_35 = local_t2p_l24605_a54e8fa753_4.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35.tag != 7:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_34 = value_39
                    else:
                        value_40 = local_t2p_l24601_5bc732a7b5_0.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_34 = value_41
                    value_42 = _Cell(value_34)
                    _stmt_stack[-1].append(value_42)
                    value_43 = fn_t2p_rt_electron_native_image_ts_object_3_7446ba47a8(state, value_21, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_10 = value_43
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2(state, local_t2p_l24607_bbbcfddb37_0, local_t2p_l24608_945ea82b5b_1, local_t2p_l24609_7dea436afc_2, local_t2p_l24610_99a8d330c1_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_00e2d2ebe2"
    with state._heap.frame(state, (local_t2p_l24607_bbbcfddb37_0, local_t2p_l24608_945ea82b5b_1, local_t2p_l24609_7dea436afc_2, local_t2p_l24610_99a8d330c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24607_bbbcfddb37_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24609_7dea436afc_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24608_945ea82b5b_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24610_99a8d330c1_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_native_image_ts_invoke_2_8b515b4135(state, value_6, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad(state, local_t2p_l24611_cf01ab1c4f_0, local_t2p_l24612_dbc0991fa5_1, local_t2p_l24613_b7bdb373fd_2, local_t2p_l24614_afedf6ba14_3):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_dd219687ad = True
    with state._heap.frame(state, (local_t2p_l24611_cf01ab1c4f_0, local_t2p_l24612_dbc0991fa5_1, local_t2p_l24613_b7bdb373fd_2, local_t2p_l24614_afedf6ba14_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24612_dbc0991fa5_1.get()
                value_6 = value_5 == "createEmpty"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l24611_cf01ab1c4f_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l24612_dbc0991fa5_1.get()
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_8, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l24612_dbc0991fa5_1.get()
                value_14 = value_13 == "createFromPath"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l24611_cf01ab1c4f_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24612_dbc0991fa5_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l24614_afedf6ba14_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(0.0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(True)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = fn_t2p_rt_electron_native_image_ts_create_3_d75153f5d6(state, value_16, value_18, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l24612_dbc0991fa5_1.get()
                value_29 = "t2p: nativeImage." + value_28
                value_30 = value_29 + " requires its original native value protocol"
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = False
def fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb(state, local_t2p_l24615_209b69633e_0, local_t2p_l24616_57c17d9b8f_1):
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb"
    global _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_native_image_ts_t2p_stat_77c491e1bb = True
    with state._heap.frame(state, (local_t2p_l24615_209b69633e_0, local_t2p_l24616_57c17d9b8f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24616_57c17d9b8f_1.get()
                value_4 = "nativeImage." + value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24615_209b69633e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24616_57c17d9b8f_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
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
                _stmt_stack[-1].append(value_16)
                value_17 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_5, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9(state) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_6de9754bd9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0(state, local_t2p_l24617_c6ee954072_0) -> None:
    "Generated function: fn_t2p_rt_electron_native_image_ts_t2p_stat_d1636dfde0"
    with state._heap.frame(state, (local_t2p_l24617_c6ee954072_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24617_c6ee954072_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
