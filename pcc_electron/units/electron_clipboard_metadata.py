# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_electron import _values as _storage
class Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b:
    "Source record: t2p_u7063635f656c656374726f6e5f73656d616e746963735f656c656374726f6e5f636c6970626f6172645f6d657461646174615f7473_s436c6970626f6172644d6574686f645f313130"
    __slots__ = ("_slot_name_82a3537ff0", "_slot_length_0f82aca66a", "_slot_text_982d9e3eb9", "_slot_async_2d4a6334d2",)

    def __init__(self, field0, field1, field2, field3):
        self._slot_name_82a3537ff0 = _Cell(field0)
        self._slot_length_0f82aca66a = _Cell(field1)
        self._slot_text_982d9e3eb9 = _Cell(field2)
        self._slot_async_2d4a6334d2 = _Cell(field3)

    def _direct_children(self):
        return (self._slot_name_82a3537ff0, self._slot_length_0f82aca66a, self._slot_text_982d9e3eb9, self._slot_async_2d4a6334d2,)

def fn_pcc_electron_semantics_electron_clipboar_df0cd6b114(state):
    "Generated function: fn_pcc_electron_semantics_electron_clipboar_df0cd6b114"
    value_1 = "clear"
    value_2 = 0.0
    value_3 = "()=>e.clear()"
    value_4 = False
    value_5 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_1, value_2, value_3, value_4)
    local_t2p_l0_f2d30b3280_5 = _Cell(value_5)
    value_7 = local_t2p_l0_f2d30b3280_5
    value_8 = _Cell(value_7)
    value_9 = "has"
    value_10 = 1.0
    value_11 = "t=>e.has(t)"
    value_12 = False
    value_13 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_9, value_10, value_11, value_12)
    local_t2p_l1_135d58562b_13 = _Cell(value_13)
    value_15 = local_t2p_l1_135d58562b_13
    value_16 = _Cell(value_15)
    value_17 = "readText"
    value_18 = 0.0
    value_19 = "()=>e.readText()"
    value_20 = False
    value_21 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_17, value_18, value_19, value_20)
    local_t2p_l2_2f5406a576_21 = _Cell(value_21)
    value_23 = local_t2p_l2_2f5406a576_21
    value_24 = _Cell(value_23)
    value_25 = "writeText"
    value_26 = 1.0
    value_27 = "t=>e.writeText(t)"
    value_28 = False
    value_29 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_25, value_26, value_27, value_28)
    local_t2p_l3_4724bf89c3_29 = _Cell(value_29)
    value_31 = local_t2p_l3_4724bf89c3_29
    value_32 = _Cell(value_31)
    value_33 = "read"
    value_34 = 0.0
    value_35 = "async()=>(await e.read()).map(e=>o.ClipboardItem[o.kFromNative](e))"
    value_36 = True
    value_37 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_33, value_34, value_35, value_36)
    local_t2p_l4_683efe3e44_37 = _Cell(value_37)
    value_39 = local_t2p_l4_683efe3e44_37
    value_40 = _Cell(value_39)
    value_41 = "write"
    value_42 = 1.0
    value_43 = "async t=>{if(!Array.isArray(t))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");const r=[];for(const e of t){if(!(e instanceof o.ClipboardItem))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");r.push(await e[o.kToNative]())}return e.write(r)}"
    value_44 = True
    value_45 = Type_pcc_electron_semantics_electron_clipboar_cac2cd7a1b(value_41, value_42, value_43, value_44)
    local_t2p_l5_b0cb50bf84_45 = _Cell(value_45)
    value_47 = local_t2p_l5_b0cb50bf84_45
    value_48 = _Cell(value_47)
    value_49 = _Vector([value_8, value_16, value_24, value_32, value_40, value_48], 6)
    local_t2p_l6_67104717c4_49 = _Cell(value_49)
    value_51 = local_t2p_l6_67104717c4_49
    return value_51
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_electron_semantics_electron_clipboar_f33011d812(state) -> None:
    "Generated function: fn_pcc_electron_semantics_electron_clipboar_f33011d812"
    return None
