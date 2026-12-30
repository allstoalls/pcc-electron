# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6469616c6f675f7473_s4a734469616c6f67486f73745f363230"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_isWindow_cb4fb88ff8(self):
        return self._cell(1)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(2)

    @property
    def _slot_close_310ff20014(self):
        return self._cell(3)

class Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6469616c6f675f7473_s4a73456c656374726f6e4469616c6f675f373736"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(3)

    @property
    def _slot_normalizer_fbbb4f94f1(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = False
def fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03"
    global _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron dialog requires its native desktop host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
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

def fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5"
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
                            def invoke():
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _roots.keep(Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(value_2, value_4, value_6, value_8))
                        local_t2p_l0_f2d30b3280_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l0_f2d30b3280_9)
                    value_12 = value_11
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

_linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = False
def fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2):
    "Generated function: fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe"
    global _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2_2f5406a576_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4_683efe3e44_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_8)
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
                value_10 = local_t2p_l4_683efe3e44_8
                value_11 = value_10.tag
                value_12 = value_11 == 0
                if value_12:
                    value_14 = local_t2p_l3_4724bf89c3_2.get()
                    _stmt_stack[-1].append(value_14)
                    value_13 = value_14
                else:
                    value_15 = local_t2p_l4_683efe3e44_8
                    value_13 = value_15
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = False
def fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireString__849840766e"
    global _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 4
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l6_67104717c4_1.get()
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_7)
                        _stmt_stack[-1].append(value_8)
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

_linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = False
def fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a"
    global _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l8_73d7c64049_1.get()
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_7)
                        _stmt_stack[-1].append(value_8)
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

_linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = False
def fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, local_t2p_l9_48b1474cb7_0) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f"
    global _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("isArray")
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l9_48b1474cb7_0.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l10_bfb1783f2d_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l10_bfb1783f2d_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_3, value_4, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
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

_linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = False
def fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022"
    global _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022, unit_232313f05355, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_5 = local_t2p_l11_3de17e38ad_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_6)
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
                    except _Thrown as value_4:
                        if value_4.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l13_7c5e0b83ce_7 = _roots.bind(_Cell(value_4.value))
                        else:
                            raise
                except BaseException as value_4:
                    value_3 = value_4
                if not isinstance(value_3, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_3):
                            pass
                    except BaseException as value_4:
                        value_3 = value_4
                if value_3 is not None:
                    raise value_3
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
                value_9 = local_t2p_l12_ce5cecb714_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_10)
                _stmt_stack[-1].append(value_11)
                raise _Return(value_11)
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

_linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = False
def fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, local_t2p_l14_1e0578a88a_0):
    "Generated function: fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792"
    global _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 4
                if value_4:
                    try:
                        value_5 = local_t2p_l14_1e0578a88a_0.get()
                        _roots.operands[0].append(value_5)
                        return value_5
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
                value_6 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("replaceAll")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l15_c11a0aeb31_9 = value_9
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_9)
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
                value_11 = local_t2p_l15_c11a0aeb31_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("&(&?)")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("g")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("$1")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_18, value_21], 2))
                        local_t2p_l16_0ee134e0ea_22 = _roots.bind(_Cell(value_22))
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
                    value_24 = _roots.keep(local_t2p_l16_0ee134e0ea_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("e.replaceAll")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_12, value_14, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = False
def fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c"
    global _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l18_8601e4b9fd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_4, value_7)
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l17_abcbcd630c_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell("length")
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_14)
                    value_16 = value_15 > 1.0
                    value_9 = value_16
                if value_9:
                    value_17 = 1.0
                else:
                    value_17 = 0.0
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l19_4c1a73dcb3_19 = _roots.bind(_Cell(value_19))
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
                value_21 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("entries")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l20_414de710bd_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l20_414de710bd_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("n.entries")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l21_5df930dc86_35 = value_35
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_35)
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
                value_37 = local_t2p_l21_5df930dc86_35
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l22_ac72df1520_39 = _roots.bind(_Cell(value_39))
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
            with _roots.heap.statement_context:
                value_41 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l22_ac72df1520_39.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(0.0)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_44, value_45)
                            local_t2p_l23_70c7383ef8_46 = value_46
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
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_48 = local_t2p_l23_70c7383ef8_46
                                    value_49 = value_48 >= 0.0
                                    value_50 = value_49
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_50:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_51 = local_t2p_l22_ac72df1520_39.get()
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = local_t2p_l23_70c7383ef8_46
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_52, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_56)
                                            _stmt_stack[-1].append(value_57)
                                            local_t2p_l24_80c640f929_57 = _roots.bind(_Cell(value_57))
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
                                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                            _stmt_stack[-1].append(value_59)
                                            local_t2p_l25_e68f9c066f_59 = _roots.bind(_Cell(value_59))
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
                                            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                            _stmt_stack[-1].append(value_61)
                                            local_t2p_l26_3953cfda15_61 = _roots.bind(_Cell(value_61))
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
                                        with _roots.heap.statement_context:
                                            value_63 = None
                                            try:
                                                try:
                                                    def value_65():
                                                        nonlocal local_t2p_l23_70c7383ef8_46
                                                        with _roots.heap.statement_context:
                                                            value_66 = local_t2p_l24_80c640f929_57.get()
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_67, value_68)
                                                            local_t2p_l27_bbe1d21ecf_69 = value_69
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l27_bbe1d21ecf_69
                                                            value_72 = value_71 >= 0.0
                                                            if value_72:
                                                                with _roots.heap.statement_context:
                                                                    value_73 = local_t2p_l24_80c640f929_57.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = _Cell(value_73)
                                                                    _stmt_stack[-1].append(value_74)
                                                                    value_75 = local_t2p_l27_bbe1d21ecf_69
                                                                    value_76 = _Cell(value_75)
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_74, value_76)
                                                                    _stmt_stack[-1].append(value_77)
                                                                    local_t2p_l25_e68f9c066f_59.value = value_77
                                                                with _roots.heap.statement_context:
                                                                    value_78 = local_t2p_l24_80c640f929_57.get()
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = _Cell(value_78)
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_80 = local_t2p_l27_bbe1d21ecf_69
                                                                    value_81 = value_80 + 1.0
                                                                    value_82 = _Cell(value_81)
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_79, value_82)
                                                                    local_t2p_l28_fa5f01525c_83 = value_83
                                                                with _roots.heap.statement_context:
                                                                    value_85 = local_t2p_l28_fa5f01525c_83
                                                                    value_86 = value_85 >= 0.0
                                                                    if value_86:
                                                                        with _roots.heap.statement_context:
                                                                            value_87 = local_t2p_l24_80c640f929_57.get()
                                                                            _stmt_stack[-1].append(value_87)
                                                                            value_88 = _Cell(value_87)
                                                                            _stmt_stack[-1].append(value_88)
                                                                            value_89 = local_t2p_l28_fa5f01525c_83
                                                                            value_90 = _Cell(value_89)
                                                                            _stmt_stack[-1].append(value_90)
                                                                            value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_88, value_90)
                                                                            _stmt_stack[-1].append(value_91)
                                                                            local_t2p_l26_3953cfda15_61.value = value_91
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l24_80c640f929_57.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_93)
                                                    value_65()
                                                except _Thrown as value_64:
                                                    if value_64.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l29_4c5d1997b2_94 = _roots.bind(_Cell(value_64.value))
                                                            with _roots.heap.statement_context:
                                                                value_96 = local_t2p_l24_80c640f929_57.get()
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = _Cell(value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = local_t2p_l29_4c5d1997b2_94.get()
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_97, value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                    else:
                                                        raise
                                            except BaseException as value_64:
                                                value_63 = value_64
                                            if not isinstance(value_63, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_63):
                                                        pass
                                                except BaseException as value_64:
                                                    value_63 = value_64
                                            if value_63 is not None:
                                                raise value_63
                                        with _roots.heap.statement_context:
                                            value_101 = local_t2p_l26_3953cfda15_61.get()
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell("toLowerCase")
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = local_t2p_l26_3953cfda15_61.get()
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            def value_108():
                                                nonlocal local_t2p_l23_70c7383ef8_46
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_109 = _Vector([], 0)
                                                        local_t2p_l30_f4b3324412_109 = _roots.bind(_Cell(value_109))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_111 = _roots.keep(local_t2p_l30_f4b3324412_109)
                                                    value_112 = value_111
                                                return value_112
                                            value_113 = _roots.keep(value_108())
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell("t.toLowerCase")
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(True)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_105, value_107, value_114, value_115, value_116)
                                            _stmt_stack[-1].append(value_117)
                                            local_t2p_l31_c45a39a612_117 = value_117
                                            _roots.scopes[-1].append(local_t2p_l31_c45a39a612_117)
                                        with _roots.heap.statement_context:
                                            value_119 = local_t2p_l31_c45a39a612_117
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _Cell("cancel")
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = _Cell(value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_120, value_123)
                                            value_125 = value_124
                                            if not value_124:
                                                value_126 = local_t2p_l31_c45a39a612_117
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell("no")
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_127, value_130)
                                                value_125 = value_131
                                            if value_125:
                                                def value_132():
                                                    nonlocal local_t2p_l23_70c7383ef8_46
                                                    try:
                                                        value_133 = local_t2p_l25_e68f9c066f_59.get()
                                                        local_t2p_l19_4c1a73dcb3_19.value = value_133
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_134 = local_t2p_l22_ac72df1520_39.get()
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_135)
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l19_4c1a73dcb3_19.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        raise _Return(value_137)
                                                value_132()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_138 = local_t2p_l22_ac72df1520_39.get()
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = local_t2p_l23_70c7383ef8_46
                                            value_141 = value_140 + 1.0
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_139, value_142)
                                            local_t2p_l23_70c7383ef8_46 = value_143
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
                                    pass
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    except _Thrown as value_42:
                        if value_42.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l32_adacdc6612_143 = _roots.bind(_Cell(value_42.value))
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l22_ac72df1520_39.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l32_adacdc6612_143.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_146, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    raise _Return(value_149)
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
                            raise
                except BaseException as value_42:
                    value_41 = value_42
                if not isinstance(value_41, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_41):
                            pass
                    except BaseException as value_42:
                        value_41 = value_42
                if value_41 is not None:
                    raise value_41
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l19_4c1a73dcb3_19.get()
                _stmt_stack[-1].append(value_150)
                raise _Return(value_150)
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

_linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = False
def fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb"
    global _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb, unit_10a897eda7c4, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l36_817f2a98e4_3.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = value_9.tag
                    value_11 = value_10 == 1
                    value_8 = value_11
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l36_817f2a98e4_3.value = value_12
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
                        value_13 = local_t2p_l36_817f2a98e4_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("type")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("none")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_18)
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
                        value_20 = local_t2p_l36_817f2a98e4_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("message")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_21, value_22, value_25)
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
                value_27 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("buttons")
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l37_91a9f6584d_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l37_91a9f6584d_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_28, value_29, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l38_1ba6fabe56_37 = _roots.bind(_Cell(value_37))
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
                value_39 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("cancelId")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l39_f5e4bdac94_42 = _roots.bind(_Cell(value_42))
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
                value_44 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("signal")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l40_8779ef86a9_47 = value_47
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_47)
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
                value_49 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("checkboxLabel")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l41_2e65edf862_55 = value_55
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_55)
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
                value_57 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("checkboxChecked")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l42_cf6373f4d7_60 = value_60
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_60)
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
                value_62 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("defaultId")
                _stmt_stack[-1].append(value_64)
                value_65 = -(1.0)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_63, value_64, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l43_afdf41e8b9_69 = value_69
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_69)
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
                value_71 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("detail")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("")
                _stmt_stack[-1].append(value_74)
                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_72, value_73, value_76)
                _stmt_stack[-1].append(value_77)
                local_t2p_l44_98e87f3811_77 = value_77
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_77)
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
                value_79 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("icon")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_80, value_81, value_83)
                _stmt_stack[-1].append(value_84)
                local_t2p_l45_43479e4ff3_84 = value_84
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_84)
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
                value_86 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("textWidth")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(0.0)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_87, value_88, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l46_1d7e83e9bb_92 = value_92
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_92)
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
                value_94 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("noLink")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(False)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_95, value_96, value_99)
                _stmt_stack[-1].append(value_100)
                local_t2p_l47_e24738c294_100 = value_100
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_100)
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
                value_102 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("message")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("")
                _stmt_stack[-1].append(value_105)
                value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_103, value_104, value_107)
                _stmt_stack[-1].append(value_108)
                local_t2p_l48_6e13c3f6c3_108 = value_108
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_108)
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
                value_110 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("title")
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("")
                _stmt_stack[-1].append(value_113)
                value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                local_t2p_l49_dfa465f779_116 = value_116
                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_116)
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
                value_118 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("type")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("none")
                _stmt_stack[-1].append(value_121)
                value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_119, value_120, value_123)
                _stmt_stack[-1].append(value_124)
                local_t2p_l50_a93244f920_124 = value_124
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_124)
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
                        value_126 = []
                        for value_127 in (
                            ("none",),
                            ("info",),
                            ("warning",),
                            ("error",),
                            ("question",),
                        ):
                            value_128 = _Cell(value_127[0])
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_126.append(value_130)
                        value_131 = _roots.keep(_Vector(value_126, 5))
                        local_t2p_l51_495981ac44_131 = _roots.bind(_Cell(value_131))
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
                    value_133 = _roots.keep(local_t2p_l51_495981ac44_131)
                    value_134 = value_133
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_135)
                _stmt_stack[-1].append(value_136)
                local_t2p_l52_4223434bf1_136 = value_136
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_136)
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
                value_138 = local_t2p_l52_4223434bf1_136
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("indexOf")
                _stmt_stack[-1].append(value_140)
                value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                _stmt_stack[-1].append(value_141)
                local_t2p_l53_5fc9cb59f5_141 = value_141
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_141)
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
                value_143 = local_t2p_l53_5fc9cb59f5_141
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l52_4223434bf1_136
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    try:
                        value_147 = local_t2p_l50_a93244f920_124
                        value_148 = _Cell(value_147)
                        value_149 = _Vector([value_148], 1)
                        local_t2p_l54_0591951947_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l54_0591951947_149)
                    value_152 = value_151
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("[\"none\",\"info\",\"warning\",\"error\",\"question\"].indexOf")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(True)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_144, value_146, value_153, value_154, value_155)
                _stmt_stack[-1].append(value_156)
                local_t2p_l55_88de113ff7_156 = value_156
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_156)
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
                value_158 = local_t2p_l55_88de113ff7_156
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = -(1.0)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_159, value_163)
                if value_164:
                    _stmt_stack.append([])
                    try:
                        value_165 = _Cell("Invalid message box type")
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_165)
                        _stmt_stack[-1].append(value_166)
                        _roots.operands[0].append(value_166)
                        return value_166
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
                value_167 = local_t2p_l38_1ba6fabe56_37.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_168)
                value_170 = not (value_169)
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_171 = _Cell("Buttons must be an array")
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        _roots.operands[0].append(value_172)
                        return value_172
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
                value_173 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("normalizeAccessKeys")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_177)
                if value_178:
                    _stmt_stack.append([])
                    try:
                        value_179 = local_t2p_l38_1ba6fabe56_37.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell("map")
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = local_t2p_l38_1ba6fabe56_37.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = local_t2p_l33_2273933e52_0.get()
                                if value_186 is None:
                                    raise PortableFault(1, None)
                                value_187 = value_186.get()
                                value_188 = (value_187._fields[4].get() if value_187._addressed & (1 << 4) else value_187._fields[4])
                                value_189 = _Cell(value_188)
                                value_190 = _Vector([value_189], 1)
                                local_t2p_l56_3eec12e389_190 = _roots.bind(_Cell(value_190))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_192 = _roots.keep(local_t2p_l56_3eec12e389_190)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("n.map")
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(True)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_183, value_185, value_194, value_195, value_196)
                        _stmt_stack[-1].append(value_197)
                        local_t2p_l38_1ba6fabe56_37.value = value_197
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
                value_198 = local_t2p_l49_dfa465f779_116
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("Title must be a string")
                _stmt_stack[-1].append(value_200)
                value_201 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_199, value_200)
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
                value_202 = local_t2p_l47_e24738c294_100
                value_203 = value_202.tag
                value_204 = value_203 != 2
                if value_204:
                    _stmt_stack.append([])
                    try:
                        value_205 = _Cell("noLink must be a boolean")
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_205)
                        _stmt_stack[-1].append(value_206)
                        _roots.operands[0].append(value_206)
                        return value_206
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
                value_207 = local_t2p_l48_6e13c3f6c3_108
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("Message must be a string")
                _stmt_stack[-1].append(value_209)
                value_210 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_208, value_209)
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
                value_211 = local_t2p_l44_98e87f3811_77
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell("Detail must be a string")
                _stmt_stack[-1].append(value_213)
                value_214 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_212, value_213)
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
                value_215 = local_t2p_l41_2e65edf862_55
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("checkboxLabel must be a string")
                _stmt_stack[-1].append(value_217)
                value_218 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_216, value_217)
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
                value_219 = local_t2p_l42_cf6373f4d7_60
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                local_t2p_l57_b6d032597d_221 = value_221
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
                value_223 = local_t2p_l57_b6d032597d_221
                value_224 = value_223
                if value_223:
                    value_225 = local_t2p_l41_2e65edf862_55
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_226)
                    value_228 = not (value_227)
                    value_224 = value_228
                if value_224:
                    _stmt_stack.append([])
                    try:
                        value_229 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("checkboxChecked requires that checkboxLabel also be passed")
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_230, value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_233)
                        _stmt_stack[-1].append(value_234)
                        _roots.operands[0].append(value_234)
                        return value_234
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
                value_235 = local_t2p_l39_f5e4bdac94_42.get()
                _stmt_stack[-1].append(value_235)
                value_236 = value_235.tag
                value_237 = value_236 == 0
                value_238 = value_237
                if not value_237:
                    value_239 = local_t2p_l39_f5e4bdac94_42.get()
                    _stmt_stack[-1].append(value_239)
                    value_240 = value_239.tag
                    value_241 = value_240 == 1
                    value_238 = value_241
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l38_1ba6fabe56_37.get()
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = local_t2p_l43_afdf41e8b9_69
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, value_243, value_245)
                        _stmt_stack[-1].append(value_246)
                        local_t2p_l39_f5e4bdac94_42.value = value_246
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
                value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_247)
                local_t2p_l58_6c79e4146d_247 = _roots.bind(_Cell(value_247))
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
                value_249 = local_t2p_l40_8779ef86a9_47
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_250)
                if value_251:
                    with _roots.heap.scope_context:
                        try:
                            value_252 = None
                            try:
                                value_254 = local_t2p_l33_2273933e52_0.get()
                                if value_254 is None:
                                    raise PortableFault(1, None)
                                value_255 = value_254.get()
                                value_253 = value_255
                            except PortableFault as value_256:
                                value_252 = value_256
                                value_253 = None
                            value_257 = local_t2p_l33_2273933e52_0.get()
                            if value_257 is None:
                                raise PortableFault(1, None)
                            value_258 = value_257.get()
                            value_259 = (value_258._fields[2].get() if value_258._addressed & (1 << 2) else value_258._fields[2])
                            value_260 = value_259 + 1.0
                            if value_252 is not None:
                                raise value_252
                            value_253._cell(2).value = value_260
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_261 = local_t2p_l33_2273933e52_0.get()
                            if value_261 is None:
                                raise PortableFault(1, None)
                            value_262 = value_261.get()
                            value_263 = (value_262._fields[2].get() if value_262._addressed & (1 << 2) else value_262._fields[2])
                            local_t2p_l59_1390630493_263 = value_263
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_265 = local_t2p_l59_1390630493_263
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_266)
                            _stmt_stack[-1].append(value_267)
                            local_t2p_l58_6c79e4146d_247.value = value_267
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
                            value_268 = local_t2p_l40_8779ef86a9_47
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell("aborted")
                            _stmt_stack[-1].append(value_270)
                            value_271 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_269, value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_272)
                            if value_273:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_274 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_274)
                                        local_t2p_l60_9f8a8b22eb_274 = _roots.bind(_Cell(value_274))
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
                                        value_276 = local_t2p_l60_9f8a8b22eb_274.get()
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = _Cell(value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell("cancelId")
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = local_t2p_l39_f5e4bdac94_42.get()
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_280)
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
                                        value_282 = local_t2p_l60_9f8a8b22eb_274.get()
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = _Cell(value_282)
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = _Cell("checkboxChecked")
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = local_t2p_l57_b6d032597d_221
                                        value_286 = _Cell(value_285)
                                        _stmt_stack[-1].append(value_286)
                                        value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = _Cell(value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_283, value_284, value_288)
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
                                        value_290 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = _Cell("resolve")
                                        _stmt_stack[-1].append(value_292)
                                        def value_293():
                                            nonlocal local_t2p_l57_b6d032597d_221, local_t2p_l59_1390630493_263
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_294 = local_t2p_l60_9f8a8b22eb_274.get()
                                                    value_295 = _Cell(value_294)
                                                    value_296 = _Vector([value_295], 1)
                                                    local_t2p_l61_2f58a2b6a6_296 = _roots.bind(_Cell(value_296))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_298 = _roots.keep(local_t2p_l61_2f58a2b6a6_296)
                                                value_299 = value_298
                                            return value_299
                                        value_300 = _roots.keep(value_293())
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_291, value_292, value_301)
                                        _stmt_stack[-1].append(value_302)
                                        _roots.operands[0].append(value_302)
                                        return value_302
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
                            value_303 = _Cell("")
                            _stmt_stack[-1].append(value_303)
                            value_304 = _Cell(0.0)
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell("()=>s._closeMessageBox(_)")
                            _stmt_stack[-1].append(value_305)
                            value_306 = _Cell(False)
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(True)
                            _stmt_stack[-1].append(value_307)
                            value_308 = local_t2p_l33_2273933e52_0.get()
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = local_t2p_l59_1390630493_263
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            def value_312(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_313 = capture0.get()
                                    value_314 = _Cell(value_313)
                                    value_315 = capture1.get()
                                    value_316 = _Cell(value_315)
                                    return value_312(value_314, value_316)
                                return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1), (state, capture0, capture1,))
                            value_317 = _roots.keep(value_312(value_309, value_311))
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_303, value_304, value_305, value_306, value_307, value_318)
                            _stmt_stack[-1].append(value_319)
                            local_t2p_l62_b3013a9588_319 = value_319
                            _roots.scopes[-1].append(local_t2p_l62_b3013a9588_319)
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
                            value_321 = local_t2p_l40_8779ef86a9_47
                            value_322 = _Cell(value_321)
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell("addEventListener")
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_322, value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l40_8779ef86a9_47
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_328 = _Cell("abort")
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = local_t2p_l62_b3013a9588_319
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _roots.keep(_Vector([value_330, value_332], 2))
                                    local_t2p_l63_db453540ac_333 = _roots.bind(_Cell(value_333))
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
                                value_335 = _roots.keep(local_t2p_l63_db453540ac_333)
                                value_336 = value_335
                            value_337 = _Cell(value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell("a.addEventListener")
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(True)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_325, value_327, value_337, value_338, value_339)
                            _stmt_stack[-1].append(value_340)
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
                value_341 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_341)
                local_t2p_l64_adcd6ff785_341 = value_341
                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_341)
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
                value_343 = local_t2p_l64_adcd6ff785_341
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell("window")
                _stmt_stack[-1].append(value_345)
                value_346 = local_t2p_l35_b2aa569bbd_2.get()
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_347)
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
                value_349 = local_t2p_l64_adcd6ff785_341
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell("messageBoxType")
                _stmt_stack[-1].append(value_351)
                value_352 = local_t2p_l55_88de113ff7_156
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_350, value_351, value_353)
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
                value_355 = local_t2p_l64_adcd6ff785_341
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell("buttons")
                _stmt_stack[-1].append(value_357)
                value_358 = local_t2p_l38_1ba6fabe56_37.get()
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_356, value_357, value_359)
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
                value_361 = local_t2p_l64_adcd6ff785_341
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell("id")
                _stmt_stack[-1].append(value_363)
                value_364 = local_t2p_l58_6c79e4146d_247.get()
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_362, value_363, value_365)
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
                value_367 = local_t2p_l64_adcd6ff785_341
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell("defaultId")
                _stmt_stack[-1].append(value_369)
                value_370 = local_t2p_l43_afdf41e8b9_69
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_368, value_369, value_371)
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
                value_373 = local_t2p_l64_adcd6ff785_341
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = _Cell("cancelId")
                _stmt_stack[-1].append(value_375)
                value_376 = local_t2p_l39_f5e4bdac94_42.get()
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_374, value_375, value_377)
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
                value_379 = local_t2p_l64_adcd6ff785_341
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell("noLink")
                _stmt_stack[-1].append(value_381)
                value_382 = local_t2p_l47_e24738c294_100
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_380, value_381, value_383)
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
                value_385 = local_t2p_l64_adcd6ff785_341
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell("title")
                _stmt_stack[-1].append(value_387)
                value_388 = local_t2p_l49_dfa465f779_116
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_386, value_387, value_389)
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
                value_391 = local_t2p_l64_adcd6ff785_341
                value_392 = _Cell(value_391)
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell("message")
                _stmt_stack[-1].append(value_393)
                value_394 = local_t2p_l48_6e13c3f6c3_108
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_392, value_393, value_395)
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
                value_397 = local_t2p_l64_adcd6ff785_341
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("detail")
                _stmt_stack[-1].append(value_399)
                value_400 = local_t2p_l44_98e87f3811_77
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_398, value_399, value_401)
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
                value_403 = local_t2p_l64_adcd6ff785_341
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell("checkboxLabel")
                _stmt_stack[-1].append(value_405)
                value_406 = local_t2p_l41_2e65edf862_55
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_404, value_405, value_407)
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
                value_409 = local_t2p_l64_adcd6ff785_341
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell("checkboxChecked")
                _stmt_stack[-1].append(value_411)
                value_412 = local_t2p_l57_b6d032597d_221
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_410, value_411, value_415)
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
                value_417 = local_t2p_l64_adcd6ff785_341
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell("icon")
                _stmt_stack[-1].append(value_419)
                value_420 = local_t2p_l45_43479e4ff3_84
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_418, value_419, value_421)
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
                value_423 = local_t2p_l64_adcd6ff785_341
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell("textWidth")
                _stmt_stack[-1].append(value_425)
                value_426 = local_t2p_l46_1d7e83e9bb_92
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_424, value_425, value_427)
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
                value_429 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_429)
                if value_429 is None:
                    raise PortableFault(1, None)
                value_430 = value_429.get()
                _stmt_stack[-1].append(value_430)
                value_431 = (value_430._fields[1].get() if value_430._addressed & (1 << 1) else value_430._fields[1])
                _stmt_stack[-1].append(value_431)
                if value_431 is None:
                    raise PortableFault(1, None)
                value_432 = value_431.get()
                _stmt_stack[-1].append(value_432)
                value_433 = (value_432._fields[2].get() if value_432._addressed & (1 << 2) else value_432._fields[2])
                _stmt_stack[-1].append(value_433)
                value_434 = local_t2p_l34_ff37ecc8ca_1.get()
                value_435 = local_t2p_l64_adcd6ff785_341
                if value_433 is None:
                    raise PortableFault(1, None)
                value_436 = value_433.invoke(value_434, value_435)
                _stmt_stack[-1].append(value_436)
                _roots.operands[0].append(value_436)
                return value_436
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

_linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = False
def fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3"
    global _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_58f9b655bc45, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l66_5e235f308e_1.get()
                if value_3:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = [_Cell(item) for item in ("createDirectory", "showHiddenFiles", "treatPackageAsDirectory", "showOverwriteConfirmation", "dontAddToRecent",)]
                            value_6 = _Vector(value_5, 5)
                            local_t2p_l67_c324e1f797_6 = _roots.bind(_Cell(value_6))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_8 = _roots.keep(local_t2p_l67_c324e1f797_6)
                        value_9 = value_8
                    value_4 = value_9
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_10 = [_Cell(item) for item in ("openFile", "openDirectory", "multiSelections", "createDirectory", "showHiddenFiles", "promptToCreate", "noResolveAliases", "treatPackageAsDirectory", "dontAddToRecent",)]
                            value_11 = _Vector(value_10, 9)
                            local_t2p_l68_7c1e8a52bd_11 = _roots.bind(_Cell(value_11))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = _roots.keep(local_t2p_l68_7c1e8a52bd_11)
                        value_14 = value_13
                    value_4 = value_14
                local_t2p_l69_b7c6e616fa_14 = value_4
                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_14)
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
                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_16)
                local_t2p_l70_df915044d4_16 = _roots.bind(_Cell(value_16))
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
                local_t2p_l71_410ee583b3_17 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l72_8a8b358134_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l72_8a8b358134_18
                            value_21 = local_t2p_l69_b7c6e616fa_14
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l70_df915044d4_16.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l69_b7c6e616fa_14
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l72_8a8b358134_18
                                value_33 = value_32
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
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l71_410ee583b3_17
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_36, value_40)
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
                                value_42 = local_t2p_l70_df915044d4_16.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                with _roots.heap.scope_context:
                                    try:
                                        value_44 = local_t2p_l71_410ee583b3_17
                                        local_t2p_l73_0c46b7f83c_44 = value_44
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = local_t2p_l73_0c46b7f83c_44
                                    value_47 = value_46 == 0.0
                                    if value_47:
                                        value_48 = "0"
                                    else:
                                        value_49 = local_t2p_l73_0c46b7f83c_44
                                        value_50 = _roots.keep(_t2p_float_text(value_49, 64, "Decimal"))
                                        value_48 = value_50
                                    value_51 = _roots.keep(value_48)
                                value_52 = "" + value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l69_b7c6e616fa_14
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l72_8a8b358134_18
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
                                value_59 = value_55.cells[value_58].get()
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_53, value_62)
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
                                value_64 = local_t2p_l71_410ee583b3_17
                                value_65 = value_64 * 2.0
                                local_t2p_l71_410ee583b3_17 = value_65
                            finally:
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
                                value_66 = local_t2p_l72_8a8b358134_18
                                value_67 = value_66 + 1.0
                                local_t2p_l72_8a8b358134_18 = value_67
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
                value_68 = _Cell(0.0)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l74_dfd2936577_69 = _roots.bind(_Cell(value_69))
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
                value_71 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l75_8904cfc5f1_73 = value_73
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_73)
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
            with _roots.heap.statement_context:
                value_75 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l75_8904cfc5f1_73
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(0.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_78, value_79)
                            local_t2p_l76_7abea40ec6_80 = value_80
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
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_82 = local_t2p_l76_7abea40ec6_80
                                    value_83 = value_82 >= 0.0
                                    value_84 = value_83
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_84:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l75_8904cfc5f1_73
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = local_t2p_l76_7abea40ec6_80
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_86, value_88)
                                            _stmt_stack[-1].append(value_89)
                                            local_t2p_l77_93acd82ba8_89 = _roots.bind(_Cell(value_89))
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
                                        with _roots.heap.statement_context:
                                            value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("hasOwn")
                                            _stmt_stack[-1].append(value_93)
                                            def value_94():
                                                nonlocal local_t2p_l71_410ee583b3_17, local_t2p_l76_7abea40ec6_80
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_95 = local_t2p_l70_df915044d4_16.get()
                                                        value_96 = _Cell(value_95)
                                                        value_97 = local_t2p_l77_93acd82ba8_89.get()
                                                        value_98 = _Cell(value_97)
                                                        value_99 = _Vector([value_96, value_98], 2)
                                                        local_t2p_l78_74f2c69a00_99 = _roots.bind(_Cell(value_99))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_101 = _roots.keep(local_t2p_l78_74f2c69a00_99)
                                                    value_102 = value_101
                                                return value_102
                                            value_103 = _roots.keep(value_94())
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_92, value_93, value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                            if value_107:
                                                def value_108():
                                                    nonlocal local_t2p_l71_410ee583b3_17, local_t2p_l76_7abea40ec6_80
                                                    with _roots.heap.statement_context:
                                                        value_109 = local_t2p_l74_dfd2936577_69.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = local_t2p_l70_df915044d4_16.get()
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = local_t2p_l77_93acd82ba8_89.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_112, value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_110, value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        local_t2p_l74_dfd2936577_69.value = value_117
                                                value_108()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_118 = local_t2p_l75_8904cfc5f1_73
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = local_t2p_l76_7abea40ec6_80
                                            value_121 = value_120 + 1.0
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_119, value_122)
                                            local_t2p_l76_7abea40ec6_80 = value_123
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
                                    pass
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    except _Thrown as value_76:
                        if value_76.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l79_e582939d8a_123 = _roots.bind(_Cell(value_76.value))
                                _stmt_stack.append([])
                                try:
                                    value_125 = local_t2p_l75_8904cfc5f1_73
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l79_e582939d8a_123.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_126, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    raise _Return(value_129)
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
                            raise
                except BaseException as value_76:
                    value_75 = value_76
                if not isinstance(value_75, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_75):
                            pass
                    except BaseException as value_76:
                        value_75 = value_76
                if value_75 is not None:
                    raise value_75
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l74_dfd2936577_69.get()
                _stmt_stack[-1].append(value_130)
                raise _Return(value_130)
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

_linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = False
def fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4):
    "Generated function: fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468"
    global _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l83_8862fa430a_3.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l83_8862fa430a_3.value = value_13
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
                        value_14 = local_t2p_l83_8862fa430a_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("title")
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l84_b80febd6a6_4.get()
                        if value_17:
                            value_18 = "Save"
                        else:
                            value_18 = "Open"
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_15, value_16, value_21)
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
                        value_23 = local_t2p_l84_b80febd6a6_4.get()
                        value_24 = not (value_23)
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l83_8862fa430a_3.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell("properties")
                                _stmt_stack[-1].append(value_27)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_28 = _Cell("openFile")
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _roots.keep(_Vector([value_30], 1))
                                        local_t2p_l85_d19e62c43f_31 = _roots.bind(_Cell(value_31))
                                    value_33 = _roots.keep(local_t2p_l85_d19e62c43f_31)
                                    value_34 = value_33
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_26, value_27, value_37)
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
                value_39 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("buttonLabel")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_40, value_41, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l86_e42fdd540d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_45)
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
                value_47 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("defaultPath")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l87_b8501ed3b0_53 = value_53
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_53)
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
                value_55 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("filters")
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Vector([], 0)
                        local_t2p_l88_53a4f681e3_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l88_53a4f681e3_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_56, value_57, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l89_8ab40717a2_65 = value_65
                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_65)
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
                value_67 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("properties")
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l84_b80febd6a6_4.get()
                if value_70:
                    with _roots.heap.scope_context:
                        try:
                            value_72 = _Vector([], 0)
                            local_t2p_l90_7eadb0def4_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l90_7eadb0def4_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_71 = value_77
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("openFile")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_80], 1))
                            local_t2p_l91_73f9084c56_81 = _roots.bind(_Cell(value_81))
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
                        value_83 = _roots.keep(local_t2p_l91_73f9084c56_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_71 = value_86
                value_87 = _Cell(value_71)
                _stmt_stack[-1].append(value_87)
                value_88 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_68, value_69, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l92_887e886a3b_88 = value_88
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_88)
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
                value_90 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("title")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_91, value_92, value_95)
                _stmt_stack[-1].append(value_96)
                local_t2p_l93_bae8f70828_96 = value_96
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_96)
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
                value_98 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("message")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("")
                _stmt_stack[-1].append(value_101)
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_99, value_100, value_103)
                _stmt_stack[-1].append(value_104)
                local_t2p_l94_457d2acd90_104 = value_104
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_104)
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
                value_106 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("securityScopedBookmarks")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(False)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_107, value_108, value_111)
                _stmt_stack[-1].append(value_112)
                local_t2p_l95_83189293b8_112 = value_112
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_112)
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
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_114)
                local_t2p_l96_15cb31a92e_114 = _roots.bind(_Cell(value_114))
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
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_116)
                local_t2p_l97_710aa6b62f_116 = _roots.bind(_Cell(value_116))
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
                value_118 = local_t2p_l84_b80febd6a6_4.get()
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l83_8862fa430a_3.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("nameFieldLabel")
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("")
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_120, value_121, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l96_15cb31a92e_114.value = value_125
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
                        value_126 = local_t2p_l83_8862fa430a_3.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("showsTagField")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(True)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_127, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l97_710aa6b62f_116.value = value_132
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
                        value_133 = local_t2p_l92_887e886a3b_88
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_134)
                        value_136 = not (value_135)
                        if value_136:
                            _stmt_stack.append([])
                            try:
                                value_137 = _Cell("Properties must be an array")
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_137)
                                _stmt_stack[-1].append(value_138)
                                _roots.operands[0].append(value_138)
                                return value_138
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
                value_139 = local_t2p_l93_bae8f70828_96
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("Title must be a string")
                _stmt_stack[-1].append(value_141)
                value_142 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_140, value_141)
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
                value_143 = local_t2p_l86_e42fdd540d_45
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("Button label must be a string")
                _stmt_stack[-1].append(value_145)
                value_146 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_144, value_145)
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
                value_147 = local_t2p_l87_b8501ed3b0_53
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("Default path must be a string")
                _stmt_stack[-1].append(value_149)
                value_150 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_148, value_149)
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
                value_151 = local_t2p_l94_457d2acd90_104
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("Message must be a string")
                _stmt_stack[-1].append(value_153)
                value_154 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_152, value_153)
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
                value_155 = local_t2p_l84_b80febd6a6_4.get()
                if value_155:
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l96_15cb31a92e_114.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell("Name field label must be a string")
                        _stmt_stack[-1].append(value_158)
                        value_159 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_157, value_158)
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
                value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_160)
                local_t2p_l98_fb80d8a83a_160 = value_160
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_160)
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
                value_162 = local_t2p_l84_b80febd6a6_4.get()
                value_163 = not (value_162)
                if value_163:
                    _stmt_stack.append([])
                    try:
                        value_164 = local_t2p_l98_fb80d8a83a_160
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("title")
                        _stmt_stack[-1].append(value_166)
                        value_167 = local_t2p_l93_bae8f70828_96
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_165, value_166, value_168)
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
                value_170 = local_t2p_l98_fb80d8a83a_160
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("buttonLabel")
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l86_e42fdd540d_45
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_171, value_172, value_174)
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
                value_176 = local_t2p_l98_fb80d8a83a_160
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("defaultPath")
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l87_b8501ed3b0_53
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_180)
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
                value_182 = local_t2p_l98_fb80d8a83a_160
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("filters")
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l89_8ab40717a2_65
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_183, value_184, value_186)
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
                value_188 = local_t2p_l84_b80febd6a6_4.get()
                if value_188:
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l98_fb80d8a83a_160
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell("title")
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l93_bae8f70828_96
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_193)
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
                value_195 = local_t2p_l98_fb80d8a83a_160
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell("message")
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l94_457d2acd90_104
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_196, value_197, value_199)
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
                value_201 = local_t2p_l98_fb80d8a83a_160
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("securityScopedBookmarks")
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l95_83189293b8_112
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_202, value_203, value_205)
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
                value_207 = local_t2p_l84_b80febd6a6_4.get()
                if value_207:
                    _stmt_stack.append([])
                    try:
                        value_208 = local_t2p_l98_fb80d8a83a_160
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("nameFieldLabel")
                        _stmt_stack[-1].append(value_210)
                        value_211 = local_t2p_l96_15cb31a92e_114.get()
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_209, value_210, value_212)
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
                        value_214 = local_t2p_l98_fb80d8a83a_160
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("showsTagField")
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l97_710aa6b62f_116.get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_215, value_216, value_218)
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
                value_220 = local_t2p_l98_fb80d8a83a_160
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell("window")
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l82_620cd159b2_2.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_221, value_222, value_224)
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
                value_226 = local_t2p_l98_fb80d8a83a_160
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("properties")
                _stmt_stack[-1].append(value_228)
                value_229 = local_t2p_l92_887e886a3b_88
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l84_b80febd6a6_4.get()
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, value_230, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_227, value_228, value_234)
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
                value_236 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_236)
                if value_236 is None:
                    raise PortableFault(1, None)
                value_237 = value_236.get()
                _stmt_stack[-1].append(value_237)
                value_238 = (value_237._fields[1].get() if value_237._addressed & (1 << 1) else value_237._fields[1])
                _stmt_stack[-1].append(value_238)
                if value_238 is None:
                    raise PortableFault(1, None)
                value_239 = value_238.get()
                _stmt_stack[-1].append(value_239)
                value_240 = (value_239._fields[2].get() if value_239._addressed & (1 << 2) else value_239._fields[2])
                _stmt_stack[-1].append(value_240)
                value_241 = local_t2p_l81_ac80d6242e_1.get()
                value_242 = local_t2p_l98_fb80d8a83a_160
                if value_240 is None:
                    raise PortableFault(1, None)
                value_243 = value_240.invoke(value_241, value_242)
                _stmt_stack[-1].append(value_243)
                _roots.operands[0].append(value_243)
                return value_243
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

_linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = False
def fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2):
    "Generated function: fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718"
    global _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: Electron dialog owner has retired")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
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
                value_10 = local_t2p_l100_b145b592de_1.get()
                value_11 = value_10 == "showErrorBox"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l99_92f082e013_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l100_b145b592de_1.get()
                        value_18 = local_t2p_l101_11840e347f_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_21 = value_16.invoke(value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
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
                value_22 = local_t2p_l101_11840e347f_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l102_cfdbf1cea5_25 = value_25
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_25)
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
                value_27 = local_t2p_l102_cfdbf1cea5_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l99_92f082e013_0.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l102_cfdbf1cea5_25
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_38 = value_36.invoke(value_37)
                    value_31 = value_38
                local_t2p_l103_c6600a5705_38 = value_31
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
                value_40 = local_t2p_l103_c6600a5705_38
                if value_40:
                    value_42 = local_t2p_l102_cfdbf1cea5_25
                    value_41 = value_42
                else:
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                    _stmt_stack[-1].append(value_43)
                    value_41 = value_43
                local_t2p_l104_7e36effbcb_43 = value_41
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_43)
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
                value_45 = local_t2p_l103_c6600a5705_38
                if value_45:
                    value_47 = local_t2p_l101_11840e347f_2.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(1.0)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_48, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_46 = value_50
                else:
                    value_51 = local_t2p_l102_cfdbf1cea5_25
                    value_46 = value_51
                local_t2p_l105_94afa48e74_51 = value_46
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_51)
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
                value_53 = local_t2p_l100_b145b592de_1.get()
                value_54 = value_53 == "showCertificateTrustDialog"
                if value_54:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l105_94afa48e74_51
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("options must be an object")
                            _stmt_stack[-1].append(value_57)
                            value_58 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_56, value_57)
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
                            value_59 = local_t2p_l105_94afa48e74_51
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("certificate")
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l106_ce297db04e_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l106_ce297db04e_62)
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
                            value_64 = local_t2p_l105_94afa48e74_51
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("message")
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell("")
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_65, value_66, value_69)
                            _stmt_stack[-1].append(value_70)
                            local_t2p_l107_4e12ac27c8_70 = value_70
                            _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_70)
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
                            value_72 = local_t2p_l106_ce297db04e_62
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("certificate must be an object")
                            _stmt_stack[-1].append(value_74)
                            value_75 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_73, value_74)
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
                            value_76 = local_t2p_l107_4e12ac27c8_70
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("message must be a string")
                            _stmt_stack[-1].append(value_78)
                            value_79 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_77, value_78)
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
                            value_80 = local_t2p_l99_92f082e013_0.get()
                            _stmt_stack[-1].append(value_80)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l100_b145b592de_1.get()
                            with _roots.heap.scope_context:
                                try:
                                    value_86 = local_t2p_l104_7e36effbcb_43
                                    value_87 = _Cell(value_86)
                                    value_88 = local_t2p_l106_ce297db04e_62
                                    value_89 = _Cell(value_88)
                                    value_90 = local_t2p_l107_4e12ac27c8_70
                                    value_91 = _Cell(value_90)
                                    value_92 = _Vector([value_87, value_89, value_91], 3)
                                    local_t2p_l108_d9cd7b3475_92 = _roots.bind(_Cell(value_92))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = _roots.keep(local_t2p_l108_d9cd7b3475_92)
                                value_95 = value_94
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_98 = value_84.invoke(value_85, value_97)
                            _stmt_stack[-1].append(value_98)
                            _roots.operands[0].append(value_98)
                            return value_98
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
                value_99 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_99)
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _stmt_stack[-1].append(value_100)
                value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                _stmt_stack[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _stmt_stack[-1].append(value_102)
                value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                _stmt_stack[-1].append(value_103)
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103.invoke()
                value_105 = not (value_104)
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("dialog module can only be used after app is ready")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_110)
                        _stmt_stack[-1].append(value_111)
                        _roots.operands[0].append(value_111)
                        return value_111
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
                value_112 = local_t2p_l100_b145b592de_1.get()
                value_113 = value_112 == "showMessageBox"
                value_114 = value_113
                if not value_113:
                    value_115 = local_t2p_l100_b145b592de_1.get()
                    value_116 = value_115 == "showMessageBoxSync"
                    value_114 = value_116
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l99_92f082e013_0.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l100_b145b592de_1.get()
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l104_7e36effbcb_43
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l105_94afa48e74_51
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, value_118, value_120, value_122, value_124)
                        _stmt_stack[-1].append(value_125)
                        _roots.operands[0].append(value_125)
                        return value_125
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
                value_126 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l100_b145b592de_1.get()
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l104_7e36effbcb_43
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l105_94afa48e74_51
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l100_b145b592de_1.get()
                value_135 = value_134 == "showSaveDialog"
                value_136 = value_135
                if not value_135:
                    value_137 = local_t2p_l100_b145b592de_1.get()
                    value_138 = value_137 == "showSaveDialogSync"
                    value_136 = value_138
                value_139 = _Cell(value_136)
                _stmt_stack[-1].append(value_139)
                value_140 = fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, value_127, value_129, value_131, value_133, value_139)
                _stmt_stack[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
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

_linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = False
def fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc"
    global _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c77450a116b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_dialog_metadata_71cb60024d as unit_c77450a116b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_d9a3fdf536(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l109_9cb708f1bd_1 = value_1
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_1)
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
                value_3 = local_t2p_l109_9cb708f1bd_1
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l109_9cb708f1bd_1
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l109_9cb708f1bd_1
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l109_9cb708f1bd_1
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_10, value_14, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l110_ea352cdc7a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_23)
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
                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_25)
                local_t2p_l111_90fcc95819_25 = value_25
                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_25)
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
                        value_27 = local_t2p_l111_90fcc95819_25
                        value_28 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l110_ea352cdc7a_23
                        value_30 = _roots.keep(Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(value_27, value_28, 0.0, True, value_29))
                        local_t2p_l112_d2555c70f0_30 = _roots.bind(_Cell(value_30))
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
                    value_32 = _roots.keep(local_t2p_l112_d2555c70f0_30)
                    value_33 = value_32
                local_t2p_l113_2af19f2002_33 = value_33
                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_33)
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
                value_35 = local_t2p_l111_90fcc95819_25
                value_36 = value_35.tag
                value_37 = value_36 == 7
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l111_90fcc95819_25
                        if value_38.tag != 7:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("__esModule")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_40, value_41, value_44, value_45, value_46, value_47)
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
                value_49 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_f7f1cb0825(state)
                _stmt_stack[-1].append(value_49)
                local_t2p_l114_c1b047f1d0_49 = value_49
                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_49)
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
                    local_t2p_l115_7d3eede67d_50 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_52 = local_t2p_l115_7d3eede67d_50
                            value_53 = local_t2p_l114_c1b047f1d0_49
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = len(value_54.cells)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = float(value_56)
                            value_58 = value_52 < value_57
                            value_59 = value_58
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_59:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_60 = local_t2p_l114_c1b047f1d0_49
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    value_62 = local_t2p_l115_7d3eede67d_50
                                    value_63 = value_62
                                    if math.isnan(value_63):
                                        value_63 = 0
                                    elif math.isinf(value_63):
                                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                    else:
                                        value_63 = int(value_63)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    if value_64 < 0 or value_64 >= len(value_61.cells):
                                        raise PortableFault(1, None)
                                    value_65 = value_61.cells[value_64].get()
                                    local_t2p_l116_1b5eaeac14_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_65)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l111_90fcc95819_25
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l116_1b5eaeac14_65
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l116_1b5eaeac14_65
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l116_1b5eaeac14_65
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l116_1b5eaeac14_65
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l116_1b5eaeac14_65
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(True)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l113_2af19f2002_33
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l116_1b5eaeac14_65
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    def value_94(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_95 = capture0.get()
                                            value_96 = _Cell(value_95)
                                            value_97 = capture1.get()
                                            value_98 = _Cell(value_97)
                                            return value_94(value_96, value_98)
                                        return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9), (state, capture0, capture1,))
                                    value_99 = _roots.keep(value_94(value_91, value_93))
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_76, value_80, value_84, value_88, value_89, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_72, value_102)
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
                                value_104 = local_t2p_l115_7d3eede67d_50
                                value_105 = value_104 + 1.0
                                local_t2p_l115_7d3eede67d_50 = value_105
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
            try:
                value_106 = local_t2p_l113_2af19f2002_33
                _roots.operands[0].append(value_106)
                return value_106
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

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e"
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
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
                    try:
                        return None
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
                value_8 = None
                try:
                    value_10 = local_t2p_l117_eddef7ff3e_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l118_0f6ac37989_1.get()
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, local_t2p_l119_ee62bc8e3f_0) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b"
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l119_ee62bc8e3f_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(3).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l119_ee62bc8e3f_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
                _stmt_stack[-1].append(value_12)
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_12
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

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _stmt_stack[-1].append(value_1)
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
                return False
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

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, local_t2p_l120_83e9545801_0) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949"
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _stmt_stack[-1].append(value_2)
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
                return False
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

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999"
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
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

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, local_t2p_l123_b768544202_0) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a"
    with state._heap.frame(state, (local_t2p_l123_b768544202_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _stmt_stack[-1].append(value_2)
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

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1"
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = True
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l124_90f030d837_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l125_dfc203f750_1.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_13 = value_11.invoke(value_12)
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
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc"
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, value_9)
                _stmt_stack[-1].append(value_10)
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

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, local_t2p_l138_ca7e7b6362_4, local_t2p_l139_5521bc3a57_5):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9"
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, local_t2p_l138_ca7e7b6362_4, local_t2p_l139_5521bc3a57_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l134_a802cd0be7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l135_096085a258_1.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l139_5521bc3a57_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, value_8, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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
