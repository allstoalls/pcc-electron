# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4a73497063526571756573745f363330"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_channel_69e36568cd(self):
        return self._cell(1)

    @property
    def _slot_arguments_b192017da4(self):
        return self._cell(2)

class Type_t2p_rt_electron_ipc_ts_Pending_708____7682936b1e(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s50656e64696e675f373038"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_capability_38a5be91af(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

class Type_t2p_rt_electron_ipc_ts_Listener_791____135e198b35(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4c697374656e65725f373931"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_channel_69e36568cd(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

class Type_t2p_rt_electron_ipc_ts_JsIpcRenderer_851_ad7eaee5f1(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4a7349706352656e64657265725f383531"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(3)

    @property
    def _slot_listeners_0353e1fbeb(self):
        return self._cell(4)

    @property
    def _slot_send_27ce1d1bf4(self):
        return self._cell(5)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(6)

_linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7 = False
def fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7"
    global _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l1_135d58562b_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1_135d58562b_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l1_135d58562b_5
                value_8 = value_7.tag
                value_9 = value_8 != 4
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: ipcRenderer channel conversion needs original native argument evidence")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return ""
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
                value_12 = local_t2p_l1_135d58562b_5
                if value_12.tag != 4:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                return value_13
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = False
def fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Electron ipcRenderer")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Cell("invoke")
                        value_9 = _Cell("on")
                        value_10 = _Cell("removeListener")
                        value_11 = _Vector([value_8, value_9, value_10], 3)
                        local_t2p_l4_683efe3e44_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l4_683efe3e44_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_6, value_7, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l5_b0cb50bf84_17 = value_17
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_17)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l5_b0cb50bf84_17
                        value_20 = local_t2p_l2_2f5406a576_0.get()
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = _Vector([], 0)
                                local_t2p_l6_67104717c4_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l6_67104717c4_21)
                            value_24 = value_23
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l7_cf2c831fd4_25)
                            value_28 = value_27
                        value_29 = local_t2p_l3_4724bf89c3_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(Type_t2p_rt_electron_ipc_ts_JsIpcRenderer_851_ad7eaee5f1(value_19, value_20, 0.0, value_24, value_28, value_29, True))
                        local_t2p_l8_73d7c64049_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l8_73d7c64049_30)
                    value_33 = value_32
                local_t2p_l9_48b1474cb7_33 = value_33
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l5_b0cb50bf84_17
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("invoke")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("invoke")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l9_48b1474cb7_33
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        return value_42(value_44)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99), (state, capture0,))
                value_45 = _roots.keep(value_42(value_41))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_38, value_39, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l5_b0cb50bf84_17
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("on")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("addListener")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(2.0)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9_48b1474cb7_33
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        return value_57(value_59)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706), (state, capture0,))
                value_60 = _roots.keep(value_57(value_56))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_53, value_54, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_51, value_52, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l5_b0cb50bf84_17
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("removeListener")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("removeListener")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(2.0)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l9_48b1474cb7_33
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        return value_72(value_74)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c), (state, capture0,))
                value_75 = _roots.keep(value_72(value_71))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_68, value_69, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l9_48b1474cb7_33
                _roots.operands[0].append(value_80)
                return value_80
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = False
def fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: ipcRenderer completion after owner retirement")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14_1e0578a88a_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l14_1e0578a88a_10
                            value_13 = local_t2p_l10_bfb1783f2d_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_12 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l10_bfb1783f2d_0.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l14_1e0578a88a_10
                                    value_27 = value_26
                                    if math.isnan(value_27):
                                        value_27 = 0
                                    elif math.isinf(value_27):
                                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                    else:
                                        value_27 = int(value_27)
                                    value_28 = int(value_27) & ((1 << 64) - 1)
                                    if value_28 < 0 or value_28 >= len(value_25.cells):
                                        raise PortableFault(1, None)
                                    value_29 = value_25.cells[value_28].get()
                                    local_t2p_l15_c11a0aeb31_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l15_c11a0aeb31_29.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                    value_36 = local_t2p_l11_3de17e38ad_1.get()
                                    value_37 = value_35 == value_36
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l15_c11a0aeb31_29.get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_38 = value_41
                                    if value_38:
                                        def value_42():
                                            nonlocal local_t2p_l14_1e0578a88a_10
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_43 = None
                                                    try:
                                                        value_45 = local_t2p_l15_c11a0aeb31_29.get()
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        value_44 = value_46
                                                    except PortableFault as value_47:
                                                        value_43 = value_47
                                                        value_44 = None
                                                    if value_43 is not None:
                                                        raise value_43
                                                    value_44._cell(2).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_48 = _Vector([], 0)
                                                            local_t2p_l16_0ee134e0ea_48 = _roots.bind(_Cell(value_48))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_50 = _roots.keep(local_t2p_l16_0ee134e0ea_48)
                                                        value_51 = value_50
                                                    local_t2p_l17_abcbcd630c_51 = value_51
                                                    _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_51)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l18_8601e4b9fd_52 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_54 = local_t2p_l18_8601e4b9fd_52
                                                                value_55 = local_t2p_l10_bfb1783f2d_0.get()
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                                                if value_57 is None:
                                                                    raise PortableFault(1, None)
                                                                value_58 = value_57.get()
                                                                value_59 = len(value_58.cells)
                                                                value_60 = int(value_59) & ((1 << 64) - 1)
                                                                value_61 = float(value_60)
                                                                value_62 = value_54 < value_61
                                                                value_63 = value_62
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_63:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_64 = local_t2p_l10_bfb1783f2d_0.get()
                                                                    _stmt_stack[-1].append(value_64)
                                                                    if value_64 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_65 = value_64.get()
                                                                    _stmt_stack[-1].append(value_65)
                                                                    value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                                                                    _stmt_stack[-1].append(value_66)
                                                                    if value_66 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_67 = value_66.get()
                                                                    _stmt_stack[-1].append(value_67)
                                                                    value_68 = local_t2p_l18_8601e4b9fd_52
                                                                    value_69 = value_68
                                                                    if math.isnan(value_69):
                                                                        value_69 = 0
                                                                    elif math.isinf(value_69):
                                                                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                                                    else:
                                                                        value_69 = int(value_69)
                                                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                                                    if value_70 < 0 or value_70 >= len(value_67.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_71 = value_67.cells[value_70].get()
                                                                    _stmt_stack[-1].append(value_71)
                                                                    if value_71 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_72 = value_71.get()
                                                                    _stmt_stack[-1].append(value_72)
                                                                    value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                                                                    if value_73:
                                                                        with _roots.heap.statement_context:
                                                                            value_74 = local_t2p_l17_abcbcd630c_51
                                                                            if value_74 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_75 = value_74.get()
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = local_t2p_l10_bfb1783f2d_0.get()
                                                                            _stmt_stack[-1].append(value_76)
                                                                            if value_76 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_77 = value_76.get()
                                                                            _stmt_stack[-1].append(value_77)
                                                                            value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                                                                            _stmt_stack[-1].append(value_78)
                                                                            if value_78 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_79 = value_78.get()
                                                                            _stmt_stack[-1].append(value_79)
                                                                            value_80 = local_t2p_l18_8601e4b9fd_52
                                                                            value_81 = value_80
                                                                            if math.isnan(value_81):
                                                                                value_81 = 0
                                                                            elif math.isinf(value_81):
                                                                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                                            else:
                                                                                value_81 = int(value_81)
                                                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                                                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_83 = value_79.cells[value_82].get()
                                                                            _stmt_stack[-1].append(value_83)
                                                                            value_84 = value_75.capacity
                                                                            try:
                                                                                value_75.cells.append(_Cell(value_83))
                                                                                value_85 = len(value_75.cells)
                                                                                value_75.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                                                                if value_75.capacity != value_84:
                                                                                    value_75.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_86 = local_t2p_l18_8601e4b9fd_52
                                                                    value_87 = value_86 + 1.0
                                                                    local_t2p_l18_8601e4b9fd_52 = value_87
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                try:
                                                    value_88 = None
                                                    try:
                                                        value_90 = local_t2p_l10_bfb1783f2d_0.get()
                                                        if value_90 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_90.get()
                                                        value_89 = value_91
                                                    except PortableFault as value_92:
                                                        value_88 = value_92
                                                        value_89 = None
                                                    value_93 = local_t2p_l17_abcbcd630c_51
                                                    if value_88 is not None:
                                                        raise value_88
                                                    value_89._cell(3).value = value_93
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_94 = local_t2p_l10_bfb1783f2d_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                                    _stmt_stack[-1].append(value_96)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = local_t2p_l12_ce5cecb714_2.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l13_7c5e0b83ce_3.get()
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = local_t2p_l15_c11a0aeb31_29.get()
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    def value_105(capture0, capture1, capture2):
                                                        def invoke():
                                                            return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, capture0, capture1, capture2)
                                                        def clone():
                                                            value_106 = capture0.get()
                                                            value_107 = _Cell(value_106)
                                                            value_108 = capture1.get()
                                                            value_109 = _Cell(value_108)
                                                            value_110 = capture2.get()
                                                            value_111 = _Cell(value_110)
                                                            return value_105(value_107, value_109, value_111)
                                                        return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05), (state, capture0, capture1, capture2,))
                                                    value_112 = _roots.keep(value_105(value_100, value_102, value_104))
                                                    if value_98 is None:
                                                        raise PortableFault(1, None)
                                                    value_113 = value_98.invoke(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(None)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_42()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_114 = local_t2p_l14_1e0578a88a_10
                                value_115 = value_114 + 1.0
                                local_t2p_l14_1e0578a88a_10 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_116 = _Cell("t2p: ipcRenderer completion has no live request")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_116)
                _stmt_stack[-1].append(value_117)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = False
def fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer event after owner retirement")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
                        _stmt_stack[-1].append(value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l20_414de710bd_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l21_5df930dc86_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, capture0, capture1, capture2)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                if value_14 is None:
                    raise PortableFault(1, None)
                value_29 = value_14.invoke(value_28)
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, local_t2p_l22_ac72df1520_0) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785"
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l22_ac72df1520_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l22_ac72df1520_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l23_70c7383ef8_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l23_70c7383ef8_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(4).value = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = None
                try:
                    value_18 = local_t2p_l22_ac72df1520_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l24_80c640f929_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l24_80c640f929_21)
                    value_24 = value_23
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99, unit_15889def3e77, unit_276a81d31fb4, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99 = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer owner is retired")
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
                value_10 = local_t2p_l27_bbe1d21ecf_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_11)
                local_t2p_l28_fa5f01525c_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = _Vector([], 0)
                        local_t2p_l29_4c5d1997b2_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l29_4c5d1997b2_14)
                    value_17 = value_16
                local_t2p_l30_f4b3324412_17 = value_17
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_17)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l31_c45a39a612_18 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l31_c45a39a612_18
                            value_21 = local_t2p_l27_bbe1d21ecf_2.get()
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
                                value_28 = local_t2p_l30_f4b3324412_17
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l27_bbe1d21ecf_2.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l31_c45a39a612_18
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
                                _stmt_stack[-1].append(value_35)
                                value_36 = value_29.capacity
                                try:
                                    value_29.cells.append(_Cell(value_35))
                                    value_37 = len(value_29.cells)
                                    value_29.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                                    if value_29.capacity != value_36:
                                        value_29.owner = object()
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
                                value_38 = local_t2p_l31_c45a39a612_18
                                value_39 = value_38 + 1.0
                                local_t2p_l31_c45a39a612_18 = value_39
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
                value_40 = local_t2p_l30_f4b3324412_17
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_3e9bd0a505(state, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l32_adacdc6612_44 = value_44
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_46)
                local_t2p_l33_2273933e52_46 = value_46
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l32_adacdc6612_44
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                value_51 = not (value_50)
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l33_2273933e52_46
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("An object could not be cloned.")
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_59, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _roots.keep(_Vector([value_62], 1))
                                local_t2p_l34_ff37ecc8ca_63 = _roots.bind(_Cell(value_63))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = _roots.keep(local_t2p_l34_ff37ecc8ca_63)
                            value_66 = value_65
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_55, value_57, value_67)
                        _stmt_stack[-1].append(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l33_2273933e52_46
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                        _roots.operands[0].append(value_71)
                        return value_71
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
                value_72 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                value_75 = value_74 >= 9007199254740991.0
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = _Cell("t2p: ipcRenderer request identity exhausted")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        _roots.operands[0].append(value_77)
                        return value_77
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = None
                try:
                    value_80 = local_t2p_l25_e68f9c066f_0.get()
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l25_e68f9c066f_0.get()
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                value_86 = value_85 + 1.0
                if value_78 is not None:
                    raise value_78
                value_79._cell(2).value = value_86
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_87 = local_t2p_l25_e68f9c066f_0.get()
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                        value_90 = local_t2p_l28_fa5f01525c_12
                        value_91 = local_t2p_l32_adacdc6612_44
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                        value_94 = Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(value_89, value_90, value_93)
                        local_t2p_l35_b2aa569bbd_94 = _roots.bind(_Cell(value_94))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l35_b2aa569bbd_94)
                    value_97 = value_96
                local_t2p_l36_817f2a98e4_97 = value_97
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_97)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_99)
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _stmt_stack[-1].append(value_100)
                value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                _stmt_stack[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _stmt_stack[-1].append(value_102)
                with _roots.heap.scope_context:
                    try:
                        value_103 = local_t2p_l36_817f2a98e4_97
                        value_104 = local_t2p_l33_2273933e52_46
                        value_105 = Type_t2p_rt_electron_ipc_ts_Pending_708____7682936b1e(value_103, value_104, True)
                        local_t2p_l37_91a9f6584d_105 = _roots.bind(_Cell(value_105))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = _roots.keep(local_t2p_l37_91a9f6584d_105)
                    value_108 = value_107
                value_109 = value_102.capacity
                try:
                    value_102.cells.append(_Cell(value_108))
                    value_110 = len(value_102.cells)
                    value_102.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                    if value_102.capacity != value_109:
                        value_102.owner = object()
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
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = (value_112._fields[5].get() if value_112._addressed & (1 << 5) else value_112._fields[5])
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l36_817f2a98e4_97
                if value_113 is None:
                    raise PortableFault(1, None)
                value_115 = value_113.invoke(value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l33_2273933e52_46
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                _roots.operands[0].append(value_118)
                return value_118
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer owner is retired")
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
                value_10 = local_t2p_l40_8779ef86a9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_11)
                local_t2p_l41_2e65edf862_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l40_8779ef86a9_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l42_cf6373f4d7_17 = value_17
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l42_cf6373f4d7_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_20)
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("ipcRenderer listener must be a function")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l41_2e65edf862_12
                        value_30 = local_t2p_l42_cf6373f4d7_17
                        value_31 = Type_t2p_rt_electron_ipc_ts_Listener_791____135e198b35(value_29, value_30)
                        local_t2p_l43_afdf41e8b9_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l43_afdf41e8b9_31)
                    value_34 = value_33
                value_35 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_34))
                    value_36 = len(value_28.cells)
                    value_28.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                    if value_28.capacity != value_35:
                        value_28.owner = object()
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
            try:
                value_37 = local_t2p_l39_f5e4bdac94_1.get()
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, unit_232313f05355, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l46_1d7e83e9bb_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_5)
                local_t2p_l47_e24738c294_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l46_1d7e83e9bb_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l48_6e13c3f6c3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l48_6e13c3f6c3_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_14)
                value_16 = not (value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("ipcRenderer listener must be a function")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = -(1.0)
                local_t2p_l49_dfa465f779_19 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l50_a93244f920_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l50_a93244f920_20
                            value_23 = local_t2p_l44_98e87f3811_0.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_22 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l44_98e87f3811_0.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l50_a93244f920_20
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                value_42 = local_t2p_l47_e24738c294_6
                                value_43 = value_41 == value_42
                                value_44 = value_43
                                if value_43:
                                    value_45 = local_t2p_l44_98e87f3811_0.get()
                                    _stmt_stack[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                                    _stmt_stack[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l50_a93244f920_20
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
                                    value_52 = value_48.cells[value_51].get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l48_6e13c3f6c3_11
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_55, value_57)
                                    value_44 = value_58
                                if value_44:
                                    try:
                                        value_59 = local_t2p_l50_a93244f920_20
                                        local_t2p_l49_dfa465f779_19 = value_59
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
                                value_60 = local_t2p_l50_a93244f920_20
                                value_61 = value_60 + 1.0
                                local_t2p_l50_a93244f920_20 = value_61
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
            with _roots.heap.statement_context:
                value_62 = local_t2p_l49_dfa465f779_19
                value_63 = value_62 >= 0.0
                if value_63:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_64 = _Vector([], 0)
                                    local_t2p_l51_495981ac44_64 = _roots.bind(_Cell(value_64))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_66 = _roots.keep(local_t2p_l51_495981ac44_64)
                                value_67 = value_66
                            local_t2p_l52_4223434bf1_67 = _roots.bind(_Cell(value_67))
                        except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                local_t2p_l53_5fc9cb59f5_68 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_70 = local_t2p_l53_5fc9cb59f5_68
                                        value_71 = local_t2p_l44_98e87f3811_0.get()
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        value_75 = len(value_74.cells)
                                        value_76 = int(value_75) & ((1 << 64) - 1)
                                        value_77 = float(value_76)
                                        value_78 = value_70 < value_77
                                        value_79 = value_78
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_79:
                                        break
                                    try:
                                        def value_80():
                                            nonlocal local_t2p_l47_e24738c294_6, local_t2p_l49_dfa465f779_19, local_t2p_l53_5fc9cb59f5_68
                                            with _roots.heap.statement_context:
                                                value_81 = local_t2p_l53_5fc9cb59f5_68
                                                value_82 = local_t2p_l49_dfa465f779_19
                                                value_83 = value_81 != value_82
                                                if value_83:
                                                    with _roots.heap.statement_context:
                                                        value_84 = local_t2p_l52_4223434bf1_67.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = local_t2p_l44_98e87f3811_0.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        if value_86 is None:
                                                            raise PortableFault(1, None)
                                                        value_87 = value_86.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                                                        _stmt_stack[-1].append(value_88)
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = local_t2p_l53_5fc9cb59f5_68
                                                        value_91 = value_90
                                                        if math.isnan(value_91):
                                                            value_91 = 0
                                                        elif math.isinf(value_91):
                                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                        else:
                                                            value_91 = int(value_91)
                                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                                        if value_92 < 0 or value_92 >= len(value_89.cells):
                                                            raise PortableFault(1, None)
                                                        value_93 = value_89.cells[value_92].get()
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = value_85.capacity
                                                        try:
                                                            value_85.cells.append(_Cell(value_93))
                                                            value_95 = len(value_85.cells)
                                                            value_85.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                                            if value_85.capacity != value_94:
                                                                value_85.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_80()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_96():
                                            nonlocal local_t2p_l47_e24738c294_6, local_t2p_l49_dfa465f779_19, local_t2p_l53_5fc9cb59f5_68
                                            try:
                                                value_97 = local_t2p_l53_5fc9cb59f5_68
                                                value_98 = value_97 + 1.0
                                                local_t2p_l53_5fc9cb59f5_68 = value_98
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_96()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_99 = None
                            try:
                                value_101 = local_t2p_l44_98e87f3811_0.get()
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                value_100 = value_102
                            except PortableFault as value_103:
                                value_99 = value_103
                                value_100 = None
                            value_104 = local_t2p_l52_4223434bf1_67.get()
                            if value_99 is not None:
                                raise value_99
                            value_100._cell(4).value = value_104
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_105 = local_t2p_l45_43479e4ff3_1.get()
                _roots.operands[0].append(value_105)
                return value_105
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, unit_15889def3e77, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l55_88de113ff7_1.get()
                value_5 = value_4 != ""
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l56_3eec12e389_2.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l56_3eec12e389_2.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                value_21 = "Error invoking remote method '" + value_20
                                value_22 = value_21 + "': "
                                value_23 = local_t2p_l55_88de113ff7_1.get()
                                value_24 = value_22 + value_23
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_15, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _roots.keep(_Vector([value_27], 1))
                                local_t2p_l57_b6d032597d_28 = _roots.bind(_Cell(value_28))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l57_b6d032597d_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l56_3eec12e389_2.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l54_0591951947_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_45], 1))
                        local_t2p_l58_6c79e4146d_46 = _roots.bind(_Cell(value_46))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l58_6c79e4146d_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_39, value_41, value_50)
                _stmt_stack[-1].append(value_51)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94, unit_15889def3e77, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94 = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l61_2f58a2b6a6_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l62_b3013a9588_6 = value_6
                _roots.scopes[-1].append(local_t2p_l62_b3013a9588_6)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("Electron IpcRendererEvent")
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l63_db453540ac_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l63_db453540ac_13)
                            value_16 = value_15
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_11, value_12, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_20], 1))
                        local_t2p_l64_adcd6ff785_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l64_adcd6ff785_21)
                    value_24 = value_23
                local_t2p_l65_f9c133897b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l62_b3013a9588_6
                value_27 = value_26.tag
                value_28 = value_27 != 7
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l62_b3013a9588_6
                    if value_30.tag != 7:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._read_tag_1ace6f09ebc9cd(value_33, _roots.operands[-1])
                    value_35 = value_34 != 3
                    value_29 = value_35
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("t2p: ipcRenderer event needs an argument-array snapshot")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l62_b3013a9588_6
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("length")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l66_5e235f308e_41 = value_41
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l66_5e235f308e_41
                value_44 = value_43.tag
                value_45 = value_44 != 3
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: ipcRenderer event argument length is not numeric")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l67_c324e1f797_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l67_c324e1f797_47
                            value_50 = local_t2p_l66_5e235f308e_41
                            if value_50.tag != 3:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            value_52 = value_49 < value_51
                            value_53 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_53:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l65_f9c133897b_24
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l62_b3013a9588_6
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                with _roots.heap.scope_context:
                                    try:
                                        value_58 = local_t2p_l67_c324e1f797_47
                                        local_t2p_l68_7c1e8a52bd_58 = value_58
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_60 = local_t2p_l68_7c1e8a52bd_58
                                    value_61 = value_60 == 0.0
                                    if value_61:
                                        value_62 = "0"
                                    else:
                                        value_63 = local_t2p_l68_7c1e8a52bd_58
                                        value_64 = _roots.keep(_t2p_float_text(value_63, 64, "Decimal"))
                                        value_62 = value_64
                                    value_65 = _roots.keep(value_62)
                                value_66 = "" + value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = value_55.capacity
                                try:
                                    value_55.cells.append(_Cell(value_68))
                                    value_70 = len(value_55.cells)
                                    value_55.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                    if value_55.capacity != value_69:
                                        value_55.owner = object()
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
                                value_71 = local_t2p_l67_c324e1f797_47
                                value_72 = value_71 + 1.0
                                local_t2p_l67_c324e1f797_47 = value_72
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
                with _roots.heap.scope_context:
                    try:
                        value_73 = _Vector([], 0)
                        local_t2p_l69_b7c6e616fa_73 = _roots.bind(_Cell(value_73))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l69_b7c6e616fa_73)
                    value_76 = value_75
                local_t2p_l70_df915044d4_76 = value_76
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_76)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l71_410ee583b3_77 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_79 = local_t2p_l71_410ee583b3_77
                            value_80 = local_t2p_l59_1390630493_0.get()
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_79 < value_86
                            value_88 = value_87
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_88:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l59_1390630493_0.get()
                                _stmt_stack[-1].append(value_89)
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
                                value_93 = local_t2p_l71_410ee583b3_77
                                value_94 = value_93
                                if math.isnan(value_94):
                                    value_94 = 0
                                elif math.isinf(value_94):
                                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                else:
                                    value_94 = int(value_94)
                                value_95 = int(value_94) & ((1 << 64) - 1)
                                if value_95 < 0 or value_95 >= len(value_92.cells):
                                    raise PortableFault(1, None)
                                value_96 = value_92.cells[value_95].get()
                                _stmt_stack[-1].append(value_96)
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                value_99 = local_t2p_l60_9f8a8b22eb_1.get()
                                value_100 = value_98 == value_99
                                if value_100:
                                    with _roots.heap.statement_context:
                                        value_101 = local_t2p_l70_df915044d4_76
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = local_t2p_l59_1390630493_0.get()
                                        _stmt_stack[-1].append(value_103)
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = (value_104._fields[4].get() if value_104._addressed & (1 << 4) else value_104._fields[4])
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l71_410ee583b3_77
                                        value_108 = value_107
                                        if math.isnan(value_108):
                                            value_108 = 0
                                        elif math.isinf(value_108):
                                            value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                        else:
                                            value_108 = int(value_108)
                                        value_109 = int(value_108) & ((1 << 64) - 1)
                                        if value_109 < 0 or value_109 >= len(value_106.cells):
                                            raise PortableFault(1, None)
                                        value_110 = value_106.cells[value_109].get()
                                        _stmt_stack[-1].append(value_110)
                                        if value_110 is None:
                                            raise PortableFault(1, None)
                                        value_111 = value_110.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = value_102.capacity
                                        try:
                                            value_102.cells.append(_Cell(value_112))
                                            value_114 = len(value_102.cells)
                                            value_102.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                            if value_102.capacity != value_113:
                                                value_102.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_115 = local_t2p_l71_410ee583b3_77
                                value_116 = value_115 + 1.0
                                local_t2p_l71_410ee583b3_77 = value_116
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
                try:
                    local_t2p_l72_8a8b358134_116 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_118 = local_t2p_l72_8a8b358134_116
                            value_119 = local_t2p_l70_df915044d4_76
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_121 = len(value_120.cells)
                            value_122 = int(value_121) & ((1 << 64) - 1)
                            value_123 = float(value_122)
                            value_124 = value_118 < value_123
                            value_125 = value_124
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_125:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l70_df915044d4_76
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = local_t2p_l72_8a8b358134_116
                                value_129 = value_128
                                if math.isnan(value_129):
                                    value_129 = 0
                                elif math.isinf(value_129):
                                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                else:
                                    value_129 = int(value_129)
                                value_130 = int(value_129) & ((1 << 64) - 1)
                                if value_130 < 0 or value_130 >= len(value_127.cells):
                                    raise PortableFault(1, None)
                                value_131 = value_127.cells[value_130].get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l59_1390630493_0.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l65_f9c133897b_24
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_132, value_136, value_138)
                                _stmt_stack[-1].append(value_139)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_140 = local_t2p_l72_8a8b358134_116
                                value_141 = value_140 + 1.0
                                local_t2p_l72_8a8b358134_116 = value_141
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
                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_142)
                _roots.operands[0].append(value_142)
                return value_142
            except (_Return, _Thrown) as _stmt_error:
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
