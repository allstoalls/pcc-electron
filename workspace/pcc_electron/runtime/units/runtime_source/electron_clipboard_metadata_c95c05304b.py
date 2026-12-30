# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f636c6970626f6172645f6d657461646174615f7473_s436c6970626f6172644d6574686f645f313130"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(1)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(2)

    @property
    def _slot_async_2d4a6334d2(self):
        return self._cell(3)

def fn_t2p_rt_electron_clipboard_metadata_ts_js_6de64c73e4(state):
    "Generated function: fn_t2p_rt_electron_clipboard_metadata_ts_js_6de64c73e4"
    try:
        value_1 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("clear", 0.0, "()=>e.clear()", False)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("has", 1.0, "t=>e.has(t)", False)
        local_t2p_l1_135d58562b_6 = _Cell(value_6)
        value_8 = local_t2p_l1_135d58562b_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("readText", 0.0, "()=>e.readText()", False)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("writeText", 1.0, "t=>e.writeText(t)", False)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("read", 0.0, "async()=>(await e.read()).map(e=>o.ClipboardItem[o.kFromNative](e))", True)
        local_t2p_l4_683efe3e44_21 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = Type_t2p_rt_electron_clipboard_metadata_ts_Cl_faa85385b1("write", 1.0, "async t=>{if(!Array.isArray(t))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");const r=[];for(const e of t){if(!(e instanceof o.ClipboardItem))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");r.push(await e[o.kToNative]())}return e.write(r)}", True)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30], 6)
        local_t2p_l6_67104717c4_31 = _Cell(value_31)
        value_33 = local_t2p_l6_67104717c4_31
        value_34 = value_33
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_metadata_ts_t2_23a4c5b77b(state) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_metadata_ts_t2_23a4c5b77b"
    try:
        return None
    except _Return as returned:
        return returned.value
