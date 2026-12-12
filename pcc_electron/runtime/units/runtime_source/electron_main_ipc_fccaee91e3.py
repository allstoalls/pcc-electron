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

class Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d:
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436313639366535663639373036333566373437335f7335343631373336623566333833343335"
    __slots__ = ('tag', 'cells')

    def __init__(self, tag, cells):
        self.tag = tag
        self.cells = cells

    def _direct_children(self):
        return (self.cells,)

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, local_t2p_l10170_71db39effc_0, local_t2p_l10171_9b4ce2eb2c_1):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf, unit_73e301235121, unit_8bbb157562b1, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = True
    with state._heap.frame(state, (local_t2p_l10170_71db39effc_0, local_t2p_l10171_9b4ce2eb2c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10170_71db39effc_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l10172_1b776b58f9_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l10172_1b776b58f9_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = value_9 == ""
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l10170_71db39effc_0.get()
                        value_12 = "t2p: Electron main native callable metadata missing: " + value_11
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10172_1b776b58f9_5.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l10172_1b776b58f9_5.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10172_1b776b58f9_5.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l10171_9b4ce2eb2c_1.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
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
                _roots.operands[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_18, value_22, value_26, value_27, value_28, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = False
def fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, local_t2p_l10173_ea172b3882_0) -> str:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = True
    with state._heap.frame(state, (local_t2p_l10173_ea172b3882_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10173_ea172b3882_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(0.0)
                _roots.operands[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l10174_695f76111f_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l10174_695f76111f_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 4
                if value_9:
                    try:
                        value_10 = local_t2p_l10174_695f76111f_5.get()
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        return value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = _Cell("t2p: non-string main IPC keys need their original native protocol")
                _roots.operands[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                _roots.operands[-1].append(value_13)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, local_t2p_l10175_1f3c8fd6c7_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c, unit_232313f05355, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = True
    with state._heap.frame(state, (local_t2p_l10175_1f3c8fd6c7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Electron ipcMain")
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Cell("handle")
                        value_8 = _Cell("removeHandler")
                        value_9 = _Vector([value_7, value_8], 2)
                        local_t2p_l10176_2a3800ef30_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l10176_2a3800ef30_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_5, value_6, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l10177_e02f53e33b_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l10177_e02f53e33b_15.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l10175_1f3c8fd6c7_0.get()
                        _roots.operands[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l10178_e724f2d659_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            value_22 = _roots.keep(local_t2p_l10178_e724f2d659_20)
                            value_23 = _roots.keep(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l10179_5bd13156b2_24 = _roots.bind(_Cell(value_24))
                            finally:
                                _roots.heap.poll()
                            value_26 = _roots.keep(local_t2p_l10179_5bd13156b2_24)
                            value_27 = _roots.keep(value_26)
                        value_28 = _roots.keep(Type_t2p_rt_electron_main_ipc_ts_JsIpcMain_11_a534ea5907(value_18, value_19, value_23, value_27, True))
                        local_t2p_l10180_4ce492e25c_28 = _roots.bind(_Cell(value_28))
                    value_30 = _roots.keep(local_t2p_l10180_4ce492e25c_28)
                    value_31 = _roots.keep(value_30)
                local_t2p_l10181_acd71efc4c_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l10177_e02f53e33b_15.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell("handle")
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("handle")
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l10181_acd71efc4c_31.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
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
                _roots.operands[-1].append(value_44)
                value_45 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_37, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_35, value_36, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l10177_e02f53e33b_15.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("removeHandler")
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("removeHandler")
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l10177_e02f53e33b_15.get()
                _roots.operands[-1].append(value_53)
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l10181_acd71efc4c_31.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _storage._copy_37f69ecb266d05(value_59, True)
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        return value_58(value_61, value_63)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1), (state, capture0, capture1,))
                value_64 = _roots.keep(value_58(value_55, value_57))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_52, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_50, value_51, value_67)
            try:
                value_69 = local_t2p_l10181_acd71efc4c_31.get()
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, local_t2p_l10182_656cee1f70_0, local_t2p_l10183_9814518a3f_1, local_t2p_l10184_ad4f86f66e_2, local_t2p_l10185_8d8ce871a8_3, local_t2p_l10186_232a91dcc7_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = True
    with state._heap.frame(state, (local_t2p_l10182_656cee1f70_0, local_t2p_l10183_9814518a3f_1, local_t2p_l10184_ad4f86f66e_2, local_t2p_l10185_8d8ce871a8_3, local_t2p_l10186_232a91dcc7_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10182_656cee1f70_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: IPC main owner is retired")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10182_656cee1f70_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10183_9814518a3f_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l10184_ad4f86f66e_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l10185_8d8ce871a8_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10186_232a91dcc7_4.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(0, [value_17, value_19, value_22, value_25])
                _roots.operands[-1].append(value_26)
                value_27 = _roots.keep(value_15.capacity)
                try:
                    value_15.cells.append(_Cell(value_26))
                    value_28 = _roots.keep(len(value_15.cells))
                    value_15.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_15.capacity != value_27:
                        value_15.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55(state, local_t2p_l10187_744139c742_0, local_t2p_l10188_7b9ad4946a_1, local_t2p_l10189_ce96763410_2, local_t2p_l10190_ea0db78a92_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55"
    with state._heap.frame(state, (local_t2p_l10187_744139c742_0, local_t2p_l10188_7b9ad4946a_1, local_t2p_l10189_ce96763410_2, local_t2p_l10190_ea0db78a92_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10190_ea0db78a92_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10191_2c59714774_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10187_744139c742_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l10188_7b9ad4946a_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10189_ce96763410_2.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l10191_2c59714774_7.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(2, [value_14, value_16, value_18])
                _roots.operands[-1].append(value_19)
                value_20 = _roots.keep(value_12.capacity)
                try:
                    value_12.cells.append(_Cell(value_19))
                    value_21 = _roots.keep(len(value_12.cells))
                    value_12.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_12.capacity != value_20:
                        value_12.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, local_t2p_l10192_09b21d4611_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856, unit_15889def3e77, unit_8bbb157562b1, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = True
    with state._heap.frame(state, (local_t2p_l10192_09b21d4611_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10192_09b21d4611_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l10193_9041ba5276_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l10193_9041ba5276_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("An object could not be cloned.")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        raise _Thrown("_exception_37f69ecb266d05", value_15, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l10193_9041ba5276_6.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _roots.operands[-1].append(value_18)
                raise _Return(value_18)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = False
def fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, local_t2p_l10194_c2e2c34e70_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = True
    with state._heap.frame(state, (local_t2p_l10194_c2e2c34e70_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10194_c2e2c34e70_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = False
def fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, local_t2p_l10195_8a834ea0a1_0, local_t2p_l10196_8a5f131e9c_1, local_t2p_l10197_3150bb9929_2, local_t2p_l10198_e1fea643af_3, local_t2p_l10199_9e08536ece_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550, unit_15889def3e77, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = True
    with state._heap.frame(state, (local_t2p_l10195_8a834ea0a1_0, local_t2p_l10196_8a5f131e9c_1, local_t2p_l10197_3150bb9929_2, local_t2p_l10198_e1fea643af_3, local_t2p_l10199_9e08536ece_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10199_9e08536ece_4.get()
                value_7 = value_6 == ""
                if value_7:
                    value_9 = local_t2p_l10198_e1fea643af_3.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                else:
                    value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_11)
                    value_8 = value_11
                value_12 = _Cell(value_8)
                _roots.operands[-1].append(value_12)
                value_13 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l10200_a32f5e96d4_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10200_a32f5e96d4_13.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = _roots.keep(not (value_17))
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l10195_8a834ea0a1_0.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l10196_8a5f131e9c_1.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l10197_3150bb9929_2.get()
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("Error: An object could not be cloned.")
                        _roots.operands[-1].append(value_27)
                        value_28 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_20, value_22, value_24, value_26, value_27)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l10195_8a834ea0a1_0.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[4].get() if value_30._addressed & (1 << 4) else value_30._fields[4])
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l10196_8a5f131e9c_1.get()
                    _roots.operands[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                    value_32 = value_35
                if value_32:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l10195_8a834ea0a1_0.get()
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                        _roots.operands[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l10196_8a5f131e9c_1.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l10197_3150bb9929_2.get()
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = local_t2p_l10200_a32f5e96d4_13.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l10199_9e08536ece_4.get()
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(1, [value_41, value_43, value_47, value_49])
                        _roots.operands[-1].append(value_50)
                        value_51 = _roots.keep(value_39.capacity)
                        try:
                            value_39.cells.append(_Cell(value_50))
                            value_52 = _roots.keep(len(value_39.cells))
                            value_39.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                            if value_39.capacity != value_51:
                                value_39.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, local_t2p_l10201_754fb86ca3_0) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = True
    with state._heap.frame(state, (local_t2p_l10201_754fb86ca3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10201_754fb86ca3_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                value_5 = _roots.keep(not (value_4))
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l10201_754fb86ca3_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _roots.keep(len(value_10.cells))
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_13 == 0.0
                    value_6 = value_14
                if value_6:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_15 = local_t2p_l10201_754fb86ca3_0.get()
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
                local_t2p_l10202_ec54185539_22 = _roots.bind(_Cell(value_22))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_24 = _Vector([], 0)
                        local_t2p_l10203_5f97ab85f9_24 = _roots.bind(_Cell(value_24))
                    finally:
                        _roots.heap.poll()
                    value_26 = _roots.keep(local_t2p_l10203_5f97ab85f9_24)
                    value_27 = _roots.keep(value_26)
                local_t2p_l10204_2fa018f4bd_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10205_1fe7716ffd_28 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l10205_1fe7716ffd_28
                            value_31 = local_t2p_l10201_754fb86ca3_0.get()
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
                            _roots.heap.poll()
                        if not value_39:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l10204_2fa018f4bd_27.get()
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l10201_754fb86ca3_0.get()
                                _roots.operands[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                                _roots.operands[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l10205_1fe7716ffd_28
                                value_47 = _roots.keep(value_46)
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
                                _roots.operands[-1].append(value_49)
                                value_50 = _storage._copy_7501f75791393d(value_49, False)
                                _roots.operands[-1].append(value_50)
                                value_51 = _roots.keep(value_41.capacity)
                                try:
                                    value_41.cells.append(_Cell(value_50))
                                    value_52 = _roots.keep(len(value_41.cells))
                                    value_41.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                    if value_41.capacity != value_51:
                                        value_41.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l10205_1fe7716ffd_28
                                value_54 = value_53 + 1.0
                                local_t2p_l10205_1fe7716ffd_28 = value_54
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_55 = None
                try:
                    value_57 = local_t2p_l10201_754fb86ca3_0.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l10204_2fa018f4bd_27.get()
                if value_55 is not None:
                    raise value_55
                value_56._cell(3).value = value_60
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_61 = local_t2p_l10202_ec54185539_22.get()
                _roots.operands[-1].append(value_61)
                value_62 = _storage._copy_7501f75791393d(value_61, False)
                _roots.operands[-1].append(value_62)
                value_63 = value_62.tag
                value_64 = value_63 == 1
                if value_64:
                    with _roots.heap.statement_context:
                        value_65 = local_t2p_l10202_ec54185539_22.get()
                        _roots.operands[-1].append(value_65)
                        if value_65.tag != 1:
                            raise PortableFault(1, None)
                        value_66 = value_65.cells[0].get()
                        _roots.operands[-1].append(value_66)
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = (value_67._fields[6].get() if value_67._addressed & (1 << 6) else value_67._fields[6])
                        if value_68:
                            with _roots.heap.statement_context:
                                value_69 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_69)
                                if value_69.tag != 1:
                                    raise PortableFault(1, None)
                                value_70 = value_69.cells[0].get()
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_72)
                                if value_72.tag != 1:
                                    raise PortableFault(1, None)
                                value_73 = value_72.cells[1].get()
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_75)
                                if value_75.tag != 1:
                                    raise PortableFault(1, None)
                                value_76 = value_75.cells[2].get()
                                _roots.operands[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _roots.operands[-1].append(value_77)
                                value_78 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_78)
                                if value_78.tag != 1:
                                    raise PortableFault(1, None)
                                value_79 = value_78.cells[3].get()
                                value_80 = _Cell(value_79)
                                _roots.operands[-1].append(value_80)
                                value_81 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, value_71, value_74, value_77, value_80)
                        else:
                            pass
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_82 = local_t2p_l10202_ec54185539_22.get()
                _roots.operands[-1].append(value_82)
                value_83 = _storage._copy_7501f75791393d(value_82, False)
                _roots.operands[-1].append(value_83)
                value_84 = value_83.tag
                value_85 = value_84 == 2
                if value_85:
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l10202_ec54185539_22.get()
                        _roots.operands[-1].append(value_86)
                        if value_86.tag != 2:
                            raise PortableFault(1, None)
                        value_87 = value_86.cells[0].get()
                        _roots.operands[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = (value_88._fields[6].get() if value_88._addressed & (1 << 6) else value_88._fields[6])
                        if value_89:
                            with _roots.heap.statement_context:
                                value_90 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_90)
                                if value_90.tag != 2:
                                    raise PortableFault(1, None)
                                value_91 = value_90.cells[0].get()
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_93)
                                if value_93.tag != 2:
                                    raise PortableFault(1, None)
                                value_94 = value_93.cells[1].get()
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                value_96 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_96)
                                if value_96.tag != 2:
                                    raise PortableFault(1, None)
                                value_97 = value_96.cells[2].get()
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, value_92, value_95, value_98)
                        else:
                            pass
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = local_t2p_l10202_ec54185539_22.get()
                _roots.operands[-1].append(value_100)
                value_101 = _storage._copy_7501f75791393d(value_100, False)
                _roots.operands[-1].append(value_101)
                value_102 = value_101.tag
                value_103 = value_102 == 0
                if value_103:
                    with _roots.heap.statement_context:
                        value_104 = local_t2p_l10202_ec54185539_22.get()
                        _roots.operands[-1].append(value_104)
                        if value_104.tag != 0:
                            raise PortableFault(1, None)
                        value_105 = value_104.cells[0].get()
                        _roots.operands[-1].append(value_105)
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _roots.operands[-1].append(value_106)
                        value_107 = (value_106._fields[6].get() if value_106._addressed & (1 << 6) else value_106._fields[6])
                        if value_107:
                            with _roots.heap.statement_context:
                                value_108 = local_t2p_l10201_754fb86ca3_0.get()
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_110)
                                if value_110.tag != 0:
                                    raise PortableFault(1, None)
                                value_111 = value_110.cells[0].get()
                                _roots.operands[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_113)
                                if value_113.tag != 0:
                                    raise PortableFault(1, None)
                                value_114 = value_113.cells[1].get()
                                _roots.operands[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _roots.operands[-1].append(value_115)
                                value_116 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_116)
                                if value_116.tag != 0:
                                    raise PortableFault(1, None)
                                value_117 = value_116.cells[2].get()
                                _roots.operands[-1].append(value_117)
                                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                _roots.operands[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _roots.operands[-1].append(value_119)
                                value_120 = local_t2p_l10202_ec54185539_22.get()
                                _roots.operands[-1].append(value_120)
                                if value_120.tag != 0:
                                    raise PortableFault(1, None)
                                value_121 = value_120.cells[3].get()
                                _roots.operands[-1].append(value_121)
                                value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                _roots.operands[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _roots.operands[-1].append(value_123)
                                value_124 = fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, value_109, value_112, value_115, value_119, value_123)
                        else:
                            pass
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, local_t2p_l10206_9ec5e7b8c4_0, local_t2p_l10207_ce2d24a980_1, local_t2p_l10208_6b22410eb8_2, local_t2p_l10209_e4c8fc49cb_3, local_t2p_l10210_913fd72ae6_4) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6"
    with state._heap.frame(state, (local_t2p_l10206_9ec5e7b8c4_0, local_t2p_l10207_ce2d24a980_1, local_t2p_l10208_6b22410eb8_2, local_t2p_l10209_e4c8fc49cb_3, local_t2p_l10210_913fd72ae6_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10206_9ec5e7b8c4_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10206_9ec5e7b8c4_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l10207_ce2d24a980_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10208_6b22410eb8_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l10209_e4c8fc49cb_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l10210_913fd72ae6_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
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
                        value_31 = _storage._copy_37f69ecb266d05(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture4.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                        value_35 = _Cell(value_34)
                        return value_23(value_25, value_27, value_29, value_32, value_35)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7), (state, capture0, capture1, capture2, capture3, capture4,))
                value_36 = _roots.keep(value_23(value_12, value_14, value_16, value_19, value_22))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_37 = value_10.invoke(value_36)
                _roots.operands[-1].append(value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, local_t2p_l10211_3991b5e6ab_0):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = True
    with state._heap.frame(state, (local_t2p_l10211_3991b5e6ab_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l10211_3991b5e6ab_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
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
                _roots.operands[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, local_t2p_l10212_156ee06c71_0) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79"
    with state._heap.frame(state, (local_t2p_l10212_156ee06c71_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l10212_156ee06c71_0.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l10212_156ee06c71_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l10213_9b7846e675_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l10213_9b7846e675_12)
                    value_15 = _roots.keep(value_14)
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_15
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    value_18 = local_t2p_l10212_156ee06c71_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l10214_6aa4465306_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l10214_6aa4465306_21)
                    value_24 = _roots.keep(value_23)
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201(state, local_t2p_l10215_af432792f9_0, local_t2p_l10216_df5d6d21fd_1, local_t2p_l10217_bb1d2e39df_2, local_t2p_l10218_a60e035759_3, local_t2p_l10219_143e7b7bac_4):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201"
    with state._heap.frame(state, (local_t2p_l10215_af432792f9_0, local_t2p_l10216_df5d6d21fd_1, local_t2p_l10217_bb1d2e39df_2, local_t2p_l10218_a60e035759_3, local_t2p_l10219_143e7b7bac_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10215_af432792f9_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10218_a60e035759_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10219_143e7b7bac_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc(state, local_t2p_l10220_8d4c800ae1_0, local_t2p_l10221_3765e36376_1, local_t2p_l10222_1f6a0a867a_2):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = True
    with state._heap.frame(state, (local_t2p_l10220_8d4c800ae1_0, local_t2p_l10221_3765e36376_1, local_t2p_l10222_1f6a0a867a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10222_1f6a0a867a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(1.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l10223_c26ed9ee39_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l10223_c26ed9ee39_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_11)
                value_13 = _roots.keep(not (value_12))
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l10223_c26ed9ee39_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_16)
                        value_18 = "Expected handler to be a function, but found type '" + value_17
                        value_19 = value_18 + "'"
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_20)
                        _roots.operands[-1].append(value_21)
                        raise _Return(value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l10222_1f6a0a867a_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_23)
                local_t2p_l10224_29ae9f9d5e_24 = value_24
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10225_d1d82beb8d_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l10225_d1d82beb8d_25
                            value_28 = local_t2p_l10220_8d4c800ae1_0.get()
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
                            _roots.heap.poll()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l10220_8d4c800ae1_0.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l10225_d1d82beb8d_25
                                value_42 = _roots.keep(value_41)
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
                                _roots.operands[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                value_47 = local_t2p_l10224_29ae9f9d5e_24
                                value_48 = value_46 == value_47
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        value_51 = local_t2p_l10224_29ae9f9d5e_24
                                        value_52 = "Attempted to register a second handler for '" + value_51
                                        value_53 = value_52 + "'"
                                        value_54 = _Cell(value_53)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_50, value_54)
                                        _roots.operands[-1].append(value_55)
                                        raise _Thrown("_exception_37f69ecb266d05", value_55, True)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_56 = local_t2p_l10225_d1d82beb8d_25
                                value_57 = value_56 + 1.0
                                local_t2p_l10225_d1d82beb8d_25 = value_57
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_58 = local_t2p_l10220_8d4c800ae1_0.get()
                _roots.operands[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _roots.operands[-1].append(value_59)
                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l10224_29ae9f9d5e_24
                        value_63 = local_t2p_l10223_c26ed9ee39_7.get()
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        value_65 = Type_t2p_rt_electron_main_ipc_ts_Handler_798__171d884cad(value_62, value_64)
                        local_t2p_l10226_b8cd7cf85b_65 = _roots.bind(_Cell(value_65))
                    finally:
                        _roots.heap.poll()
                    value_67 = _roots.keep(local_t2p_l10226_b8cd7cf85b_65)
                    value_68 = _roots.keep(value_67)
                value_69 = _roots.keep(value_61.capacity)
                try:
                    value_61.cells.append(_Cell(value_68))
                    value_70 = _roots.keep(len(value_61.cells))
                    value_61.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                    if value_61.capacity != value_69:
                        value_61.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_71)
                raise _Return(value_71)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, local_t2p_l10227_f503dc1ac8_0, local_t2p_l10228_f731541311_1, local_t2p_l10229_a2b27d3716_2, local_t2p_l10230_38030acddc_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = True
    with state._heap.frame(state, (local_t2p_l10227_f503dc1ac8_0, local_t2p_l10228_f731541311_1, local_t2p_l10229_a2b27d3716_2, local_t2p_l10230_38030acddc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10229_a2b27d3716_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l10227_f503dc1ac8_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: borrowed ipcMain.removeHandler needs its native receiver protocol")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l10230_38030acddc_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_16)
                local_t2p_l10231_f1c87c9cf6_17 = value_17
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l10232_44577078a5_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l10232_44577078a5_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l10233_2df09d1c20_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10234_a890d7cf19_23 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l10234_a890d7cf19_23
                            value_26 = local_t2p_l10228_f731541311_1.get()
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
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l10228_f731541311_1.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l10234_a890d7cf19_23
                                value_40 = _roots.keep(value_39)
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
                                _roots.operands[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                value_45 = local_t2p_l10231_f1c87c9cf6_17
                                value_46 = value_44 != value_45
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l10233_2df09d1c20_22.get()
                                        _roots.operands[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = local_t2p_l10228_f731541311_1.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                        _roots.operands[-1].append(value_51)
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _roots.operands[-1].append(value_52)
                                        value_53 = local_t2p_l10234_a890d7cf19_23
                                        value_54 = _roots.keep(value_53)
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
                                        _roots.operands[-1].append(value_56)
                                        value_57 = _roots.keep(value_48.capacity)
                                        try:
                                            value_48.cells.append(_Cell(value_56))
                                            value_58 = _roots.keep(len(value_48.cells))
                                            value_48.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                            if value_48.capacity != value_57:
                                                value_48.owner = object()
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
                                value_59 = local_t2p_l10234_a890d7cf19_23
                                value_60 = value_59 + 1.0
                                local_t2p_l10234_a890d7cf19_23 = value_60
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_61 = None
                try:
                    value_63 = local_t2p_l10228_f731541311_1.get()
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                value_66 = local_t2p_l10233_2df09d1c20_22.get()
                if value_61 is not None:
                    raise value_61
                value_62._cell(2).value = value_66
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_67)
                _roots.operands[0].append(value_67)
                return value_67
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f(state, local_t2p_l10235_5803e3c8f1_0, local_t2p_l10236_7ba2bf5a47_1, local_t2p_l10237_8dea28473d_2, local_t2p_l10238_0c8fe1efc1_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = True
    with state._heap.frame(state, (local_t2p_l10235_5803e3c8f1_0, local_t2p_l10236_7ba2bf5a47_1, local_t2p_l10237_8dea28473d_2, local_t2p_l10238_0c8fe1efc1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l10235_5803e3c8f1_0.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _roots.operands[-1].append(value_8)
                            value_9 = local_t2p_l10236_7ba2bf5a47_1.get()
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _roots.operands[-1].append(value_10)
                            value_11 = local_t2p_l10237_8dea28473d_2.get()
                            _roots.operands[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l10238_0c8fe1efc1_3.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell("")
                            _roots.operands[-1].append(value_20)
                            value_21 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_8, value_10, value_14, value_19, value_20)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l10239_dc9333bdd0_21 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_23 = local_t2p_l10235_5803e3c8f1_0.get()
                                    _roots.operands[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _roots.operands[-1].append(value_24)
                                    value_25 = local_t2p_l10236_7ba2bf5a47_1.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = local_t2p_l10237_8dea28473d_2.get()
                                    _roots.operands[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _roots.operands[-1].append(value_28)
                                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                    value_30 = _Cell(value_29)
                                    _roots.operands[-1].append(value_30)
                                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = local_t2p_l10239_dc9333bdd0_21.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_35)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_24, value_26, value_30, value_32, value_37)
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
            with _roots.heap.statement_context:
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_39)
                raise _Return(value_39)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b(state, local_t2p_l10240_857b0cc594_0, local_t2p_l10241_a9533638bf_1, local_t2p_l10242_e8a1ace593_2, local_t2p_l10243_36411e285d_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b"
    with state._heap.frame(state, (local_t2p_l10240_857b0cc594_0, local_t2p_l10241_a9533638bf_1, local_t2p_l10242_e8a1ace593_2, local_t2p_l10243_36411e285d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10240_857b0cc594_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l10240_857b0cc594_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l10241_a9533638bf_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10242_e8a1ace593_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10243_36411e285d_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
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
                _roots.operands[-1].append(value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2(state, local_t2p_l10244_c0144601d2_0, local_t2p_l10245_af1bef8ecb_1, local_t2p_l10246_79288b5470_2, local_t2p_l10247_d4a982ca29_3):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = True
    with state._heap.frame(state, (local_t2p_l10244_c0144601d2_0, local_t2p_l10245_af1bef8ecb_1, local_t2p_l10246_79288b5470_2, local_t2p_l10247_d4a982ca29_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10244_c0144601d2_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10245_af1bef8ecb_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10246_79288b5470_2.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10247_d4a982ca29_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(0.0)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_19)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_6, value_8, value_12, value_14, value_21)
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea(state, local_t2p_l10248_c5c80ab5c8_0, local_t2p_l10249_f2b88025ff_1, local_t2p_l10250_860af63818_2, local_t2p_l10251_dc372a5304_3) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea"
    with state._heap.frame(state, (local_t2p_l10248_c5c80ab5c8_0, local_t2p_l10249_f2b88025ff_1, local_t2p_l10250_860af63818_2, local_t2p_l10251_dc372a5304_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10248_c5c80ab5c8_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l10248_c5c80ab5c8_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l10249_f2b88025ff_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l10250_860af63818_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l10251_dc372a5304_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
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
                _roots.operands[-1].append(value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7(state, local_t2p_l10252_d5c97f79b1_0, local_t2p_l10253_a26570e95d_1, local_t2p_l10254_2769fc0a29_2, local_t2p_l10255_7abc01dab2_3, local_t2p_l10256_9b2f818a0c_4):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, unit_14232b3dff1b, unit_15889def3e77, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = True
    with state._heap.frame(state, (local_t2p_l10252_d5c97f79b1_0, local_t2p_l10253_a26570e95d_1, local_t2p_l10254_2769fc0a29_2, local_t2p_l10255_7abc01dab2_3, local_t2p_l10256_9b2f818a0c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_6)
                local_t2p_l10257_6ee7be8535_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10258_6e9d6ffefd_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l10258_6e9d6ffefd_7
                            value_10 = local_t2p_l10252_d5c97f79b1_0.get()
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
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l10252_d5c97f79b1_0.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l10258_6e9d6ffefd_7
                                value_24 = _roots.keep(value_23)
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
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = local_t2p_l10254_2769fc0a29_2.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                value_32 = value_28 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l10252_d5c97f79b1_0.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l10258_6e9d6ffefd_7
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
                                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                        local_t2p_l10257_6ee7be8535_6.value = _storage._store_37f69ecb266d05(local_t2p_l10257_6ee7be8535_6.value, value_43)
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
                                value_44 = local_t2p_l10258_6e9d6ffefd_7
                                value_45 = value_44 + 1.0
                                local_t2p_l10258_6e9d6ffefd_7 = value_45
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_46 = local_t2p_l10257_6ee7be8535_6.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._read_tag_37f69ecb266d05(value_46, _roots.operands[-1])
                value_48 = value_47 == 0
                if value_48:
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l10252_d5c97f79b1_0.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l10253_a26570e95d_1.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = local_t2p_l10254_2769fc0a29_2.get()
                        _roots.operands[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l10254_2769fc0a29_2.get()
                        _roots.operands[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                        value_62 = "Error: No handler registered for '" + value_61
                        value_63 = value_62 + "'"
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_50, value_52, value_56, value_58, value_64)
                    with _roots.heap.statement_context:
                        value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_66)
                        raise _Return(value_66)
                else:
                    pass
            with _roots.heap.statement_context:
                value_67 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("Electron IpcMainInvokeEvent")
                _roots.operands[-1].append(value_71)
                with _roots.heap.scope_context:
                    try:
                        value_72 = _Cell("sender")
                        value_73 = _Cell("senderFrame")
                        value_74 = _Vector([value_72, value_73], 2)
                        local_t2p_l10259_a11c2663cf_74 = _roots.bind(_Cell(value_74))
                    finally:
                        _roots.heap.poll()
                    value_76 = _roots.keep(local_t2p_l10259_a11c2663cf_74)
                    value_77 = _roots.keep(value_76)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(False)
                _roots.operands[-1].append(value_79)
                value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_70, value_71, value_78, value_79)
                _roots.operands[-1].append(value_80)
                local_t2p_l10260_c0d442cc29_80 = _roots.bind(_Cell(value_80))
            with _roots.heap.statement_context:
                value_82 = local_t2p_l10260_c0d442cc29_80.get()
                _roots.operands[-1].append(value_82)
                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("sender")
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l10255_7abc01dab2_3.get()
                _roots.operands[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_84, value_85, value_88)
            with _roots.heap.statement_context:
                value_90 = local_t2p_l10260_c0d442cc29_80.get()
                _roots.operands[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = _Cell("senderFrame")
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l10256_9b2f818a0c_4.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_92, value_93, value_96)
            with _roots.heap.statement_context:
                value_98 = local_t2p_l10254_2769fc0a29_2.get()
                _roots.operands[-1].append(value_98)
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                _roots.operands[-1].append(value_99)
                value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217(state, value_101)
                _roots.operands[-1].append(value_102)
                local_t2p_l10261_afe8d7ab75_102 = _roots.bind(_Cell(value_102))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_104 = local_t2p_l10260_c0d442cc29_80.get()
                        value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l10262_16815508bf_107 = _roots.bind(_Cell(value_107))
                    finally:
                        _roots.heap.poll()
                    value_109 = _roots.keep(local_t2p_l10262_16815508bf_107)
                    value_110 = _roots.keep(value_109)
                local_t2p_l10263_d1eee24863_110 = _roots.bind(_Cell(value_110))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10264_31b759d7d0_111 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l10264_31b759d7d0_111
                            value_114 = local_t2p_l10261_afe8d7ab75_102.get()
                            _roots.operands[-1].append(value_114)
                            value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                            _roots.operands[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _roots.operands[-1].append(value_116)
                            value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_116)
                            value_118 = value_113 < value_117
                            value_119 = value_118
                        if not value_119:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_120 = local_t2p_l10263_d1eee24863_110.get()
                                _roots.operands[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _roots.operands[-1].append(value_121)
                                value_122 = local_t2p_l10261_afe8d7ab75_102.get()
                                _roots.operands[-1].append(value_122)
                                value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                _roots.operands[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _roots.operands[-1].append(value_124)
                                value_125 = local_t2p_l10264_31b759d7d0_111
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_124, value_126)
                                _roots.operands[-1].append(value_127)
                                value_128 = _roots.keep(value_121.capacity)
                                try:
                                    value_121.cells.append(_Cell(value_127))
                                    value_129 = _roots.keep(len(value_121.cells))
                                    value_121.capacity = value_128 if value_129 <= value_128 else max(value_129, max(1, value_128 * 2))
                                    if value_121.capacity != value_128:
                                        value_121.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_130 = local_t2p_l10264_31b759d7d0_111
                                value_131 = value_130 + 1.0
                                local_t2p_l10264_31b759d7d0_111 = value_131
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_132 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_134 = local_t2p_l10257_6ee7be8535_6.get()
                                _roots.operands[-1].append(value_134)
                                value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                _roots.operands[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _roots.operands[-1].append(value_136)
                                value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _roots.operands[-1].append(value_138)
                                value_139 = local_t2p_l10263_d1eee24863_110.get()
                                _roots.operands[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _roots.operands[-1].append(value_140)
                                value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_136, value_138, value_140)
                                _roots.operands[-1].append(value_141)
                                local_t2p_l10265_6319acdbd4_141 = _roots.bind(_Cell(value_141))
                            with _roots.heap.statement_context:
                                value_143 = local_t2p_l10265_6319acdbd4_141.get()
                                _roots.operands[-1].append(value_143)
                                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                _roots.operands[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = local_t2p_l10252_d5c97f79b1_0.get()
                                _roots.operands[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _roots.operands[-1].append(value_147)
                                value_148 = local_t2p_l10253_a26570e95d_1.get()
                                _roots.operands[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _roots.operands[-1].append(value_149)
                                value_150 = local_t2p_l10254_2769fc0a29_2.get()
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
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
                                _roots.operands[-1].append(value_160)
                                value_161 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_160)
                                _roots.operands[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                value_163 = local_t2p_l10252_d5c97f79b1_0.get()
                                _roots.operands[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _roots.operands[-1].append(value_164)
                                value_165 = local_t2p_l10253_a26570e95d_1.get()
                                _roots.operands[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = local_t2p_l10254_2769fc0a29_2.get()
                                _roots.operands[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _roots.operands[-1].append(value_168)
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
                                _roots.operands[-1].append(value_177)
                                value_178 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_177)
                                _roots.operands[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _roots.operands[-1].append(value_179)
                                value_180 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_145, value_162, value_179)
                    except _Thrown as value_133:
                        if value_133.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l10266_f40fd25e30_180 = _roots.bind(_Cell(value_133.value))
                                with _roots.heap.statement_context:
                                    value_182 = local_t2p_l10252_d5c97f79b1_0.get()
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _roots.operands[-1].append(value_183)
                                    value_184 = local_t2p_l10253_a26570e95d_1.get()
                                    _roots.operands[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _roots.operands[-1].append(value_185)
                                    value_186 = local_t2p_l10254_2769fc0a29_2.get()
                                    _roots.operands[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _roots.operands[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    value_189 = _Cell(value_188)
                                    _roots.operands[-1].append(value_189)
                                    value_190 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _roots.operands[-1].append(value_191)
                                    value_192 = local_t2p_l10266_f40fd25e30_180.get()
                                    _roots.operands[-1].append(value_192)
                                    value_193 = _storage._copy_37f69ecb266d05(value_192, False)
                                    _roots.operands[-1].append(value_193)
                                    value_194 = _Cell(value_193)
                                    _roots.operands[-1].append(value_194)
                                    value_195 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_194)
                                    value_196 = _Cell(value_195)
                                    _roots.operands[-1].append(value_196)
                                    value_197 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_183, value_185, value_189, value_191, value_196)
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
            with _roots.heap.statement_context:
                value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_198)
                raise _Return(value_198)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8(state, local_t2p_l10267_e34b1ce7de_0, local_t2p_l10268_5257196292_1, local_t2p_l10269_3df2a1efcb_2):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8"
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = True
    with state._heap.frame(state, (local_t2p_l10267_e34b1ce7de_0, local_t2p_l10268_5257196292_1, local_t2p_l10269_3df2a1efcb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10267_e34b1ce7de_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10269_3df2a1efcb_2.get()
                _roots.operands[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
            with _roots.heap.statement_context:
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
