# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_ipc_ts_Handler_798__171d884cad(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436313639366535663639373036333566373437335f7334383631366536343663363537323566333733393338"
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

class Type_t2p_rt_electron_main_ipc_ts_JsIpcMain_11_a534ea5907(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436313639366535663639373036333566373437335f7334613733343937303633346436313639366535663331333133323333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(1)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(2)

    @property
    def _slot_tasks_085154084c(self):
        return self._cell(3)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(4)

class Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436313639366535663639373036333566373437335f7335343631373336623566333833343335"
    __slots__ = ()

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, local_t2p_l21734_6a25dd3fa0_0, local_t2p_l21735_31d1738bc3_1):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = True
    with state._heap.frame(state, (local_t2p_l21734_6a25dd3fa0_0, local_t2p_l21735_31d1738bc3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21734_6a25dd3fa0_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l21736_8491d99946_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21736_8491d99946_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l21736_8491d99946_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = value_9 == ""
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l21734_6a25dd3fa0_0.get()
                        value_12 = "t2p: Electron main native callable metadata missing: " + value_11
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_15 = local_t2p_l21736_8491d99946_5
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l21736_8491d99946_5
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21736_8491d99946_5
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l21735_31d1738bc3_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = value_32.clone() if value_32 is not None else None
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201), (state, capture0,))
                value_35 = _roots.keep(value_31(value_30))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_18, value_22, value_26, value_27, value_28, value_36)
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

_linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = False
def fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, local_t2p_l21737_9ede316f62_0) -> str:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = True
    with state._heap.frame(state, (local_t2p_l21737_9ede316f62_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21737_9ede316f62_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l21738_f958bc9458_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21738_f958bc9458_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l21738_f958bc9458_5
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 4
                if value_9:
                    try:
                        value_10 = local_t2p_l21738_f958bc9458_5
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        return value_11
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
                value_12 = _Cell("t2p: non-string main IPC keys need their original native protocol")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                _stmt_stack[-1].append(value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, local_t2p_l21739_689d05e2c2_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = True
    with state._heap.frame(state, (local_t2p_l21739_689d05e2c2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Electron ipcMain")
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Cell("handle")
                        value_8 = _Cell("removeHandler")
                        value_9 = _Vector([value_7, value_8], 2)
                        local_t2p_l21740_1cf6cf6dcd_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l21740_1cf6cf6dcd_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_5, value_6, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l21741_35e63cdc58_15 = value_15
                _roots.scopes[-1].append(local_t2p_l21741_35e63cdc58_15)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l21741_35e63cdc58_15
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l21739_689d05e2c2_0.get()
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l21742_3459ad0c43_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l21742_3459ad0c43_20)
                            value_23 = value_22
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l21743_fbfcc3e522_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l21743_fbfcc3e522_24)
                            value_27 = value_26
                        value_28 = _roots.keep(Type_t2p_rt_electron_main_ipc_ts_JsIpcMain_11_a534ea5907(value_18, value_19, value_23, value_27, True))
                        local_t2p_l21744_27eef2046f_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l21744_27eef2046f_28)
                    value_31 = value_30
                local_t2p_l21745_988b448313_31 = value_31
                _roots.scopes[-1].append(local_t2p_l21745_988b448313_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l21741_35e63cdc58_15
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("handle")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("handle")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l21745_988b448313_31
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        return value_40(value_42)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc), (state, capture0,))
                value_43 = _roots.keep(value_40(value_39))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_37, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, value_36, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l21741_35e63cdc58_15
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("removeHandler")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("removeHandler")
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l21741_35e63cdc58_15
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l21745_988b448313_31
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _storage._copy_722c8d56560652(value_59, True)
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        return value_58(value_61, value_63)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1), (state, capture0, capture1,))
                value_64 = _roots.keep(value_58(value_55, value_57))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_52, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, value_51, value_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l21745_988b448313_31
                _roots.operands[0].append(value_69)
                return value_69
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

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, local_t2p_l21746_00f31da6ce_0, local_t2p_l21747_bd9c828f2e_1, local_t2p_l21748_ee181acbc2_2, local_t2p_l21749_bcdbcffc7d_3, local_t2p_l21750_95d93a4420_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = True
    with state._heap.frame(state, (local_t2p_l21746_00f31da6ce_0, local_t2p_l21747_bd9c828f2e_1, local_t2p_l21748_ee181acbc2_2, local_t2p_l21749_bcdbcffc7d_3, local_t2p_l21750_95d93a4420_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21746_00f31da6ce_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: IPC main owner is retired")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l21746_00f31da6ce_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l21747_bd9c828f2e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l21748_ee181acbc2_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l21749_bcdbcffc7d_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21750_95d93a4420_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(0, [value_17, value_19, value_22, value_25])
                _stmt_stack[-1].append(value_26)
                value_27 = value_15.capacity
                try:
                    value_15.cells.append(_Cell(value_26))
                    value_28 = len(value_15.cells)
                    value_15.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_15.capacity != value_27:
                        value_15.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55(state, local_t2p_l21751_13cdb72556_0, local_t2p_l21752_ef54a114e4_1, local_t2p_l21753_b3228d208f_2, local_t2p_l21754_daa6a65968_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55"
    with state._heap.frame(state, (local_t2p_l21751_13cdb72556_0, local_t2p_l21752_ef54a114e4_1, local_t2p_l21753_b3228d208f_2, local_t2p_l21754_daa6a65968_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21754_daa6a65968_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l21755_c42ecd3a6d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21755_c42ecd3a6d_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l21751_13cdb72556_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21752_ef54a114e4_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = value_13
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21753_b3228d208f_2.get()
                value_16 = value_15
                value_17 = local_t2p_l21755_c42ecd3a6d_7
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(2, (value_14, value_16, value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = value_12.capacity
                try:
                    value_12.cells.append(_Cell(value_19))
                    value_21 = len(value_12.cells)
                    value_12.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_12.capacity != value_20:
                        value_12.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, local_t2p_l21756_6377efdec1_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856, unit_15889def3e77, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = True
    with state._heap.frame(state, (local_t2p_l21756_6377efdec1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21756_6377efdec1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l21757_ffd7511945_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21757_ffd7511945_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l21757_ffd7511945_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("An object could not be cloned.")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        raise _Thrown("_exception_722c8d56560652", value_15, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l21757_ffd7511945_6
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _stmt_stack[-1].append(value_18)
                raise _Return(value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = False
def fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, local_t2p_l21758_24ec6b073b_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = True
    with state._heap.frame(state, (local_t2p_l21758_24ec6b073b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21758_24ec6b073b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_3)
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

_linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = False
def fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, local_t2p_l21759_88a3fa3b0a_0, local_t2p_l21760_416b5bbfe0_1, local_t2p_l21761_0b0faf33f3_2, local_t2p_l21762_8b97c473e0_3, local_t2p_l21763_e28c66c831_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550, unit_15889def3e77, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = True
    with state._heap.frame(state, (local_t2p_l21759_88a3fa3b0a_0, local_t2p_l21760_416b5bbfe0_1, local_t2p_l21761_0b0faf33f3_2, local_t2p_l21762_8b97c473e0_3, local_t2p_l21763_e28c66c831_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21763_e28c66c831_4.get()
                value_7 = value_6 == ""
                if value_7:
                    value_9 = local_t2p_l21762_8b97c473e0_3.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                else:
                    value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_11)
                    value_8 = value_11
                value_12 = _Cell(value_8)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l21764_4c12d4b475_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21764_4c12d4b475_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l21764_4c12d4b475_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = not (value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l21759_88a3fa3b0a_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l21760_416b5bbfe0_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l21761_0b0faf33f3_2.get()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("Error: An object could not be cloned.")
                        _stmt_stack[-1].append(value_27)
                        value_28 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_20, value_22, value_24, value_26, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l21759_88a3fa3b0a_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l21760_416b5bbfe0_1.get()
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                    value_32 = value_35
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l21759_88a3fa3b0a_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l21760_416b5bbfe0_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = value_40
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l21761_0b0faf33f3_2.get()
                        value_43 = value_42
                        value_44 = local_t2p_l21764_4c12d4b475_13
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        _stmt_stack[-1].append(value_46)
                        value_47 = value_46
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l21763_e28c66c831_4.get()
                        value_49 = value_48
                        value_50 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(1, (value_41, value_43, value_47, value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = value_39.capacity
                        try:
                            value_39.cells.append(_Cell(value_50))
                            value_52 = len(value_39.cells)
                            value_39.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                            if value_39.capacity != value_51:
                                value_39.owner = object()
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

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, local_t2p_l21765_0fb0bd8c41_0) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = True
    with state._heap.frame(state, (local_t2p_l21765_0fb0bd8c41_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21765_0fb0bd8c41_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l21765_0fb0bd8c41_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = len(value_10.cells)
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_13 == 0.0
                    value_6 = value_14
                if value_6:
                    try:
                        return False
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
                value_15 = local_t2p_l21765_0fb0bd8c41_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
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
                value_21 = value_18.cells[value_20].get()
                value_22 = _storage._copy_7501f75791393d(value_21, False)
                local_t2p_l21766_76006ce8db_22 = value_22
                _roots.scopes[-1].append(local_t2p_l21766_76006ce8db_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_24 = _Vector([], 0)
                        local_t2p_l21767_6dcd75f1c0_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l21767_6dcd75f1c0_24)
                    value_27 = value_26
                local_t2p_l21768_e1e7227469_27 = value_27
                _roots.scopes[-1].append(local_t2p_l21768_e1e7227469_27)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21769_59b590a525_28 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l21769_59b590a525_28
                            value_31 = local_t2p_l21765_0fb0bd8c41_0.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_30 < value_37
                            value_39 = value_38
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_39:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l21768_e1e7227469_27
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l21765_0fb0bd8c41_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l21769_59b590a525_28
                                value_47 = value_46
                                if math.isnan(value_47):
                                    value_47 = 0
                                elif math.isinf(value_47):
                                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                else:
                                    value_47 = int(value_47)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                if value_48 < 0 or value_48 >= len(value_45.cells):
                                    raise PortableFault(1, None)
                                value_49 = value_45.cells[value_48].get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _storage._copy_7501f75791393d(value_49, False)
                                _stmt_stack[-1].append(value_50)
                                value_51 = value_41.capacity
                                try:
                                    value_41.cells.append(_Cell(value_50))
                                    value_52 = len(value_41.cells)
                                    value_41.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                    if value_41.capacity != value_51:
                                        value_41.owner = object()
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
                                value_53 = local_t2p_l21769_59b590a525_28
                                value_54 = value_53 + 1.0
                                local_t2p_l21769_59b590a525_28 = value_54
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
                value_55 = None
                try:
                    value_57 = local_t2p_l21765_0fb0bd8c41_0.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l21768_e1e7227469_27
                if value_55 is not None:
                    raise value_55
                value_56._cell(3).value = value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l21766_76006ce8db_22
                value_62 = _storage._read_tag_7501f75791393d(value_61, _roots.operands[-1])
                value_63 = value_62 == 1
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l21766_76006ce8db_22
                        if value_64.tag != 1:
                            raise PortableFault(1, None)
                        value_65 = value_64._read(0)
                        _stmt_stack[-1].append(value_65)
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                        if value_67:
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l21766_76006ce8db_22
                                if value_68.tag != 1:
                                    raise PortableFault(1, None)
                                value_69 = value_68._read(0)
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l21766_76006ce8db_22
                                if value_71.tag != 1:
                                    raise PortableFault(1, None)
                                value_72 = value_71._read(1)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l21766_76006ce8db_22
                                if value_74.tag != 1:
                                    raise PortableFault(1, None)
                                value_75 = value_74._read(2)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l21766_76006ce8db_22
                                if value_77.tag != 1:
                                    raise PortableFault(1, None)
                                value_78 = value_77._read(3)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, value_70, value_73, value_76, value_79)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return True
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
                value_81 = local_t2p_l21766_76006ce8db_22
                value_82 = _storage._read_tag_7501f75791393d(value_81, _roots.operands[-1])
                value_83 = value_82 == 2
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l21766_76006ce8db_22
                        if value_84.tag != 2:
                            raise PortableFault(1, None)
                        value_85 = value_84._read(0)
                        _stmt_stack[-1].append(value_85)
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = (value_86._fields[6].get() if value_86._addressed & (1 << 6) else value_86._fields[6])
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l21766_76006ce8db_22
                                if value_88.tag != 2:
                                    raise PortableFault(1, None)
                                value_89 = value_88._read(0)
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = local_t2p_l21766_76006ce8db_22
                                if value_91.tag != 2:
                                    raise PortableFault(1, None)
                                value_92 = value_91._read(1)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l21766_76006ce8db_22
                                if value_94.tag != 2:
                                    raise PortableFault(1, None)
                                value_95 = value_94._read(2)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, value_90, value_93, value_96)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return True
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
                value_98 = local_t2p_l21766_76006ce8db_22
                value_99 = _storage._read_tag_7501f75791393d(value_98, _roots.operands[-1])
                value_100 = value_99 == 0
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l21766_76006ce8db_22
                        if value_101.tag != 0:
                            raise PortableFault(1, None)
                        value_102 = value_101._read(0)
                        _stmt_stack[-1].append(value_102)
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = (value_103._fields[6].get() if value_103._addressed & (1 << 6) else value_103._fields[6])
                        if value_104:
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l21765_0fb0bd8c41_0.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l21766_76006ce8db_22
                                if value_107.tag != 0:
                                    raise PortableFault(1, None)
                                value_108 = value_107._read(0)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l21766_76006ce8db_22
                                if value_110.tag != 0:
                                    raise PortableFault(1, None)
                                value_111 = value_110._read(1)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l21766_76006ce8db_22
                                if value_113.tag != 0:
                                    raise PortableFault(1, None)
                                value_114 = value_113._read(2)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _storage._copy_722c8d56560652(value_114, False)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l21766_76006ce8db_22
                                if value_117.tag != 0:
                                    raise PortableFault(1, None)
                                value_118 = value_117._read(3)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _storage._copy_722c8d56560652(value_118, False)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, value_106, value_109, value_112, value_116, value_120)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return True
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

def fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, local_t2p_l21770_34118e47bb_0, local_t2p_l21771_6a6c323c05_1, local_t2p_l21772_60781e5ed3_2, local_t2p_l21773_9ad3b031ac_3, local_t2p_l21774_1a943495d6_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6"
    with state._heap.frame(state, (local_t2p_l21770_34118e47bb_0, local_t2p_l21771_6a6c323c05_1, local_t2p_l21772_60781e5ed3_2, local_t2p_l21773_9ad3b031ac_3, local_t2p_l21774_1a943495d6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21770_34118e47bb_0.get()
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
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21770_34118e47bb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21771_6a6c323c05_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21772_60781e5ed3_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l21773_9ad3b031ac_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l21774_1a943495d6_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture3.get()
                        value_31 = _storage._copy_722c8d56560652(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture4.get()
                        value_34 = _storage._copy_722c8d56560652(value_33, True)
                        value_35 = _Cell(value_34)
                        return value_23(value_25, value_27, value_29, value_32, value_35)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7), (state, capture0, capture1, capture2, capture3, capture4,))
                value_36 = _roots.keep(value_23(value_12, value_14, value_16, value_19, value_22))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_37 = value_10.invoke(value_36)
                _stmt_stack[-1].append(value_37)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, local_t2p_l21775_8c59605a65_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = True
    with state._heap.frame(state, (local_t2p_l21775_8c59605a65_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l21775_8c59605a65_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_7 = capture0.get()
                        value_8 = value_7.clone() if value_7 is not None else None
                        value_9 = _Cell(value_8)
                        return value_6(value_9)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8), (state, capture0,))
                value_10 = _roots.keep(value_6(value_5))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_2, value_3, value_11)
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

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, local_t2p_l21776_da70f37aea_0) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79"
    with state._heap.frame(state, (local_t2p_l21776_da70f37aea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l21776_da70f37aea_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l21776_da70f37aea_0.get()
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
                        local_t2p_l21777_9ed1cfb634_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l21777_9ed1cfb634_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                    value_18 = local_t2p_l21776_da70f37aea_0.get()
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
                        local_t2p_l21778_8b64589259_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l21778_8b64589259_21)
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

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201(state, local_t2p_l21779_8e48e88164_0, local_t2p_l21780_1bcbc6ae7f_1, local_t2p_l21781_6fa95d3ffd_2, local_t2p_l21782_4d96a31dad_3, local_t2p_l21783_9c90b6fe9b_4):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201"
    with state._heap.frame(state, (local_t2p_l21779_8e48e88164_0, local_t2p_l21780_1bcbc6ae7f_1, local_t2p_l21781_6fa95d3ffd_2, local_t2p_l21782_4d96a31dad_3, local_t2p_l21783_9c90b6fe9b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21779_8e48e88164_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21782_4d96a31dad_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21783_9c90b6fe9b_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc(state, local_t2p_l21784_1e3abfa043_0, local_t2p_l21785_27c4188c00_1, local_t2p_l21786_38348ac217_2):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = True
    with state._heap.frame(state, (local_t2p_l21784_1e3abfa043_0, local_t2p_l21785_27c4188c00_1, local_t2p_l21786_38348ac217_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21786_38348ac217_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(1.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l21787_50e5c29279_7 = value_7
                _roots.scopes[-1].append(local_t2p_l21787_50e5c29279_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l21787_50e5c29279_7
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l21787_50e5c29279_7
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_16)
                        value_18 = "Expected handler to be a function, but found type '" + value_17
                        value_19 = value_18 + "'"
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        raise _Return(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l21786_38348ac217_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_23)
                local_t2p_l21788_e56907e8d1_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21789_4b80b710eb_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l21789_4b80b710eb_25
                            value_28 = local_t2p_l21784_1e3abfa043_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_27 < value_34
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l21784_1e3abfa043_0.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l21789_4b80b710eb_25
                                value_42 = value_41
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                if value_43 < 0 or value_43 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_44 = value_40.cells[value_43].get()
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                value_47 = local_t2p_l21788_e56907e8d1_24
                                value_48 = value_46 == value_47
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l21788_e56907e8d1_24
                                        value_52 = "Attempted to register a second handler for '" + value_51
                                        value_53 = value_52 + "'"
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_50, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        raise _Thrown("_exception_722c8d56560652", value_55, True)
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
                                value_56 = local_t2p_l21789_4b80b710eb_25
                                value_57 = value_56 + 1.0
                                local_t2p_l21789_4b80b710eb_25 = value_57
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
                value_58 = local_t2p_l21784_1e3abfa043_0.get()
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l21788_e56907e8d1_24
                        value_63 = local_t2p_l21787_50e5c29279_7
                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                        value_65 = Type_t2p_rt_electron_main_ipc_ts_Handler_798__171d884cad(value_62, value_64)
                        local_t2p_l21790_1f13380e78_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l21790_1f13380e78_65)
                    value_68 = value_67
                value_69 = value_61.capacity
                try:
                    value_61.cells.append(_Cell(value_68))
                    value_70 = len(value_61.cells)
                    value_61.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                    if value_61.capacity != value_69:
                        value_61.owner = object()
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
                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, local_t2p_l21791_283b261c18_0, local_t2p_l21792_a367bc81d4_1, local_t2p_l21793_d874fe1dc9_2, local_t2p_l21794_1f9867c7c9_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = True
    with state._heap.frame(state, (local_t2p_l21791_283b261c18_0, local_t2p_l21792_a367bc81d4_1, local_t2p_l21793_d874fe1dc9_2, local_t2p_l21794_1f9867c7c9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21793_d874fe1dc9_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21791_283b261c18_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: borrowed ipcMain.removeHandler needs its native receiver protocol")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_15 = local_t2p_l21794_1f9867c7c9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_16)
                local_t2p_l21795_f34748269b_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = _Vector([], 0)
                        local_t2p_l21796_c8591c61cd_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l21796_c8591c61cd_19)
                    value_22 = value_21
                local_t2p_l21797_ddbf0ab78e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l21797_ddbf0ab78e_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21798_0f1188ca80_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l21798_0f1188ca80_23
                            value_26 = local_t2p_l21792_a367bc81d4_1.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_25 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l21792_a367bc81d4_1.get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l21798_0f1188ca80_23
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                value_45 = local_t2p_l21795_f34748269b_17
                                value_46 = value_44 != value_45
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l21797_ddbf0ab78e_22
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l21792_a367bc81d4_1.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                        _stmt_stack[-1].append(value_51)
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l21798_0f1188ca80_23
                                        value_54 = value_53
                                        if math.isnan(value_54):
                                            value_54 = 0
                                        elif math.isinf(value_54):
                                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                        else:
                                            value_54 = int(value_54)
                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                        if value_55 < 0 or value_55 >= len(value_52.cells):
                                            raise PortableFault(1, None)
                                        value_56 = value_52.cells[value_55].get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = value_48.capacity
                                        try:
                                            value_48.cells.append(_Cell(value_56))
                                            value_58 = len(value_48.cells)
                                            value_48.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                            if value_48.capacity != value_57:
                                                value_48.owner = object()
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
                                value_59 = local_t2p_l21798_0f1188ca80_23
                                value_60 = value_59 + 1.0
                                local_t2p_l21798_0f1188ca80_23 = value_60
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
                value_61 = None
                try:
                    value_63 = local_t2p_l21792_a367bc81d4_1.get()
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                value_66 = local_t2p_l21797_ddbf0ab78e_22
                if value_61 is not None:
                    raise value_61
                value_62._cell(2).value = value_66
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_67)
                _roots.operands[0].append(value_67)
                return value_67
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f(state, local_t2p_l21799_fb898cfef6_0, local_t2p_l21800_aed05f2ef9_1, local_t2p_l21801_ab42aa5053_2, local_t2p_l21802_5ba1906996_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = True
    with state._heap.frame(state, (local_t2p_l21799_fb898cfef6_0, local_t2p_l21800_aed05f2ef9_1, local_t2p_l21801_ab42aa5053_2, local_t2p_l21802_5ba1906996_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_7 = local_t2p_l21799_fb898cfef6_0.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l21800_aed05f2ef9_1.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = local_t2p_l21801_ab42aa5053_2.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l21802_5ba1906996_3.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("")
                            _stmt_stack[-1].append(value_20)
                            value_21 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_8, value_10, value_14, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l21803_7c468023e1_21 = _roots.bind(_Cell(value_6.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l21799_fb898cfef6_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l21800_aed05f2ef9_1.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l21801_ab42aa5053_2.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l21803_7c468023e1_21.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_35)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_24, value_26, value_30, value_32, value_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_39)
                raise _Return(value_39)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b(state, local_t2p_l21804_38089a28d4_0, local_t2p_l21805_0f9d31394b_1, local_t2p_l21806_c9fc47b565_2, local_t2p_l21807_ab43b1d5e4_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b"
    with state._heap.frame(state, (local_t2p_l21804_38089a28d4_0, local_t2p_l21805_0f9d31394b_1, local_t2p_l21806_c9fc47b565_2, local_t2p_l21807_ab43b1d5e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21804_38089a28d4_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21804_38089a28d4_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l21805_0f9d31394b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l21806_c9fc47b565_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l21807_ab43b1d5e4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_18(value_20, value_22, value_24, value_26)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_18(value_11, value_13, value_15, value_17))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_28 = value_9.invoke(value_27)
                _stmt_stack[-1].append(value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2(state, local_t2p_l21808_40d20d9e83_0, local_t2p_l21809_23dd43753a_1, local_t2p_l21810_7ff1808f5c_2, local_t2p_l21811_24ca740faf_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = True
    with state._heap.frame(state, (local_t2p_l21808_40d20d9e83_0, local_t2p_l21809_23dd43753a_1, local_t2p_l21810_7ff1808f5c_2, local_t2p_l21811_24ca740faf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21808_40d20d9e83_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21809_23dd43753a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21810_7ff1808f5c_2.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21811_24ca740faf_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_6, value_8, value_12, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea(state, local_t2p_l21812_b89301e5cd_0, local_t2p_l21813_0c7c7edf17_1, local_t2p_l21814_75e89690d2_2, local_t2p_l21815_b76e06b367_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea"
    with state._heap.frame(state, (local_t2p_l21812_b89301e5cd_0, local_t2p_l21813_0c7c7edf17_1, local_t2p_l21814_75e89690d2_2, local_t2p_l21815_b76e06b367_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21812_b89301e5cd_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21812_b89301e5cd_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l21813_0c7c7edf17_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l21814_75e89690d2_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l21815_b76e06b367_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_18(value_20, value_22, value_24, value_26)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_18(value_11, value_13, value_15, value_17))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_28 = value_9.invoke(value_27)
                _stmt_stack[-1].append(value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7(state, local_t2p_l21816_e5727b1a91_0, local_t2p_l21817_de0124cee4_1, local_t2p_l21818_056f701653_2, local_t2p_l21819_154d94319b_3, local_t2p_l21820_e4f4ba1029_4):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, unit_15889def3e77, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = True
    with state._heap.frame(state, (local_t2p_l21816_e5727b1a91_0, local_t2p_l21817_de0124cee4_1, local_t2p_l21818_056f701653_2, local_t2p_l21819_154d94319b_3, local_t2p_l21820_e4f4ba1029_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_6)
                local_t2p_l21821_5a43f545cb_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21822_775dd5d1ed_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l21822_775dd5d1ed_7
                            value_10 = local_t2p_l21816_e5727b1a91_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l21816_e5727b1a91_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l21822_775dd5d1ed_7
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = local_t2p_l21818_056f701653_2.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                value_32 = value_28 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l21816_e5727b1a91_0.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l21822_775dd5d1ed_7
                                        value_38 = value_37
                                        if math.isnan(value_38):
                                            value_38 = 0
                                        elif math.isinf(value_38):
                                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                        else:
                                            value_38 = int(value_38)
                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                        if value_39 < 0 or value_39 >= len(value_36.cells):
                                            raise PortableFault(1, None)
                                        value_40 = value_36.cells[value_39].get()
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        local_t2p_l21821_5a43f545cb_6.value = _storage._store_722c8d56560652(local_t2p_l21821_5a43f545cb_6.value, value_43)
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
                                value_44 = local_t2p_l21822_775dd5d1ed_7
                                value_45 = value_44 + 1.0
                                local_t2p_l21822_775dd5d1ed_7 = value_45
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
                value_46 = local_t2p_l21821_5a43f545cb_6.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._read_tag_722c8d56560652(value_46, _roots.operands[-1])
                value_48 = value_47 == 0
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l21816_e5727b1a91_0.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l21817_de0124cee4_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l21818_056f701653_2.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l21818_056f701653_2.get()
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                        value_62 = "Error: No handler registered for '" + value_61
                        value_63 = value_62 + "'"
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_50, value_52, value_56, value_58, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_66)
                        raise _Return(value_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("Electron IpcMainInvokeEvent")
                _stmt_stack[-1].append(value_71)
                with _roots.heap.scope_context:
                    try:
                        value_72 = _Cell("sender")
                        value_73 = _Cell("senderFrame")
                        value_74 = _Vector([value_72, value_73], 2)
                        local_t2p_l21823_f97ed6ae0f_74 = _roots.bind(_Cell(value_74))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l21823_f97ed6ae0f_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(False)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_70, value_71, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                local_t2p_l21824_da8c1c8586_80 = value_80
                _roots.scopes[-1].append(local_t2p_l21824_da8c1c8586_80)
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l21824_da8c1c8586_80
                value_83 = _storage._copy_722c8d56560652(value_82, False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("sender")
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l21819_154d94319b_3.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _storage._copy_722c8d56560652(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, value_85, value_88)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l21824_da8c1c8586_80
                value_91 = _storage._copy_722c8d56560652(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("senderFrame")
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l21820_e4f4ba1029_4.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _storage._copy_722c8d56560652(value_94, False)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_92, value_93, value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l21818_056f701653_2.get()
                _stmt_stack[-1].append(value_98)
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                _stmt_stack[-1].append(value_99)
                value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_101)
                _stmt_stack[-1].append(value_102)
                local_t2p_l21825_fd0867ae6f_102 = value_102
                _roots.scopes[-1].append(local_t2p_l21825_fd0867ae6f_102)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = local_t2p_l21824_da8c1c8586_80
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l21826_e04f27bd83_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l21826_e04f27bd83_107)
                    value_110 = value_109
                local_t2p_l21827_ca8763d207_110 = value_110
                _roots.scopes[-1].append(local_t2p_l21827_ca8763d207_110)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21828_6f7d29da84_111 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l21828_6f7d29da84_111
                            value_114 = local_t2p_l21825_fd0867ae6f_102
                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_116)
                            value_118 = value_113 < value_117
                            value_119 = value_118
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_119:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l21827_ca8763d207_110
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l21825_fd0867ae6f_102
                                value_123 = _storage._copy_722c8d56560652(value_122, False)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l21828_6f7d29da84_111
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_124, value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = value_121.capacity
                                try:
                                    value_121.cells.append(_Cell(value_127))
                                    value_129 = len(value_121.cells)
                                    value_121.capacity = value_128 if value_129 <= value_128 else max(value_129, max(1, value_128 * 2))
                                    if value_121.capacity != value_128:
                                        value_121.owner = object()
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
                                value_130 = local_t2p_l21828_6f7d29da84_111
                                value_131 = value_130 + 1.0
                                local_t2p_l21828_6f7d29da84_111 = value_131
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
                value_132 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_134 = local_t2p_l21821_5a43f545cb_6.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = _storage._copy_722c8d56560652(value_134, False)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l21827_ca8763d207_110
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_136, value_138, value_140)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l21829_fb189f49cf_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l21829_fb189f49cf_141)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_143 = local_t2p_l21829_fb189f49cf_141
                                value_144 = _storage._copy_722c8d56560652(value_143, False)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l21816_e5727b1a91_0.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = local_t2p_l21817_de0124cee4_1.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l21818_056f701653_2.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                def value_152(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_153 = capture0.get()
                                        value_154 = _Cell(value_153)
                                        value_155 = capture1.get()
                                        value_156 = _Cell(value_155)
                                        value_157 = capture2.get()
                                        value_158 = _Cell(value_157)
                                        return value_152(value_154, value_156, value_158)
                                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b), (state, capture0, capture1, capture2,))
                                value_159 = _roots.keep(value_152(value_147, value_149, value_151))
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = local_t2p_l21816_e5727b1a91_0.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = local_t2p_l21817_de0124cee4_1.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l21818_056f701653_2.get()
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                def value_169(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_170 = capture0.get()
                                        value_171 = _Cell(value_170)
                                        value_172 = capture1.get()
                                        value_173 = _Cell(value_172)
                                        value_174 = capture2.get()
                                        value_175 = _Cell(value_174)
                                        return value_169(value_171, value_173, value_175)
                                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea), (state, capture0, capture1, capture2,))
                                value_176 = _roots.keep(value_169(value_164, value_166, value_168))
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_145, value_162, value_179)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_133:
                        if value_133.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l21830_794e02208c_180 = _roots.bind(_Cell(value_133.value))
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l21816_e5727b1a91_0.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l21817_de0124cee4_1.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l21818_056f701653_2.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = local_t2p_l21830_794e02208c_180.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _storage._copy_722c8d56560652(value_192, False)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_194)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_183, value_185, value_189, value_191, value_196)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_133:
                    value_132 = value_133
                if not isinstance(value_132, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_132):
                            pass
                    except BaseException as value_133:
                        value_132 = value_133
                if value_132 is not None:
                    raise value_132
            except (_Return, _Thrown) as _stmt_error:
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
                value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_198)
                raise _Return(value_198)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8(state, local_t2p_l21831_56e39ac2cf_0, local_t2p_l21832_2491318328_1, local_t2p_l21833_809923ec4d_2):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = True
    with state._heap.frame(state, (local_t2p_l21831_56e39ac2cf_0, local_t2p_l21832_2491318328_1, local_t2p_l21833_809923ec4d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21831_56e39ac2cf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21833_809923ec4d_2.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_7)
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
