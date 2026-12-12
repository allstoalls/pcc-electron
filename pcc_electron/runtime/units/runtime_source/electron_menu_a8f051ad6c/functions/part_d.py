# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, local_t2p_l12986_dc93ad3133_0) -> str:
    "Generated function: fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975"
    with state._heap.frame(state, (local_t2p_l12986_dc93ad3133_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12986_dc93ad3133_0.get()
                value_3 = value_2 == "about"
                if value_3:
                    try:
                        return "get label(){return i?\"About\":`About ${o.app.name}`}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12986_dc93ad3133_0.get()
                value_5 = value_4 == "hide"
                if value_5:
                    try:
                        return "get label(){return`Hide ${o.app.name}`}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12986_dc93ad3133_0.get()
                value_7 = value_6 == "quit"
                if value_7:
                    try:
                        return "get label(){switch(process.platform){case\"darwin\":return`Quit ${o.app.name}`;case\"win32\":return\"Exit\";default:return\"Quit\"}}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return "get label(){return o.app.name}"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = False
def fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, local_t2p_l13109_04f8438d7f_0, local_t2p_l13110_f3b471f6bd_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a"
    global _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = True
    with state._heap.frame(state, (local_t2p_l13109_04f8438d7f_0, local_t2p_l13110_f3b471f6bd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13109_04f8438d7f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: menu metadata owner is not an object")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l13111_2e2f1d9b40_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l13111_2e2f1d9b40_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l13112_e66db2f390_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13113_79be3f3cf9_12 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l13113_79be3f3cf9_12
                            value_15 = local_t2p_l13110_f3b471f6bd_1.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            _roots.heap.poll()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l13114_bd7b13998e_21 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l13114_bd7b13998e_21
                                            value_24 = local_t2p_l13109_04f8438d7f_0.get()
                                            if value_24.tag != 6:
                                                raise PortableFault(1, None)
                                            value_25 = value_24._read(0)
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            value_29 = len(value_28.cells)
                                            value_30 = int(value_29) & ((1 << 64) - 1)
                                            value_31 = float(value_30)
                                            value_32 = value_23 < value_31
                                            value_33 = value_32
                                        finally:
                                            _roots.heap.poll()
                                        if not value_33:
                                            break
                                        try:
                                            def value_34():
                                                nonlocal local_t2p_l13113_79be3f3cf9_12, local_t2p_l13114_bd7b13998e_21
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_35 = local_t2p_l13109_04f8438d7f_0.get()
                                                        if value_35.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35._read(0)
                                                        if value_36 is None:
                                                            raise PortableFault(1, None)
                                                        value_37 = value_36.get()
                                                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.get()
                                                        value_40 = local_t2p_l13114_bd7b13998e_21
                                                        value_41 = value_40
                                                        if math.isnan(value_41):
                                                            value_41 = 0
                                                        elif math.isinf(value_41):
                                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                                        else:
                                                            value_41 = int(value_41)
                                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                                        if value_42 < 0 or value_42 >= len(value_39.cells):
                                                            raise PortableFault(1, None)
                                                        value_43 = value_39.cells[value_42].get()
                                                        local_t2p_l13115_63f5336dd3_43 = _roots.bind(_Cell(value_43))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_45 = local_t2p_l13115_63f5336dd3_43.get()
                                                        _roots.operands[-1].append(value_45)
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        _roots.operands[-1].append(value_46)
                                                        value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                                        _roots.operands[-1].append(value_47)
                                                        value_48 = _storage._read_tag_37f69ecb266d05(value_47, _roots.operands[-1])
                                                        value_49 = value_48 == 4
                                                        value_50 = value_49
                                                        if value_49:
                                                            value_51 = local_t2p_l13115_63f5336dd3_43.get()
                                                            _roots.operands[-1].append(value_51)
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            _roots.operands[-1].append(value_52)
                                                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                                            _roots.operands[-1].append(value_53)
                                                            if value_53.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53._read(0)
                                                            value_55 = local_t2p_l13110_f3b471f6bd_1.get()
                                                            _roots.operands[-1].append(value_55)
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = local_t2p_l13113_79be3f3cf9_12
                                                            value_58 = _roots.keep(value_57)
                                                            if math.isnan(value_58):
                                                                value_58 = 0
                                                            elif math.isinf(value_58):
                                                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                                            else:
                                                                value_58 = int(value_58)
                                                            value_59 = int(value_58) & ((1 << 64) - 1)
                                                            if value_59 < 0 or value_59 >= len(value_56.cells):
                                                                raise PortableFault(1, None)
                                                            value_60 = value_56.cells[value_59].get()
                                                            value_61 = value_54 == value_60
                                                            value_50 = value_61
                                                        if value_50:
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l13112_e66db2f390_11.get()
                                                                _roots.operands[-1].append(value_62)
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                _roots.operands[-1].append(value_63)
                                                                value_64 = local_t2p_l13115_63f5336dd3_43.get()
                                                                _roots.operands[-1].append(value_64)
                                                                value_65 = _roots.keep(value_63.capacity)
                                                                try:
                                                                    value_63.cells.append(_Cell(value_64))
                                                                    value_66 = _roots.keep(len(value_63.cells))
                                                                    value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                                                    if value_63.capacity != value_65:
                                                                        value_63.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                            value_34()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l13113_79be3f3cf9_12, local_t2p_l13114_bd7b13998e_21
                                                try:
                                                    value_68 = local_t2p_l13114_bd7b13998e_21
                                                    value_69 = value_68 + 1.0
                                                    local_t2p_l13114_bd7b13998e_21 = value_69
                                                finally:
                                                    _roots.heap.poll()
                                            value_67()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_70 = local_t2p_l13113_79be3f3cf9_12
                                value_71 = value_70 + 1.0
                                local_t2p_l13113_79be3f3cf9_12 = value_71
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_72 = local_t2p_l13112_e66db2f390_11.get()
                _roots.operands[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _roots.operands[-1].append(value_73)
                value_74 = _roots.keep(len(value_73.cells))
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = local_t2p_l13109_04f8438d7f_0.get()
                _roots.operands[-1].append(value_77)
                if value_77.tag != 6:
                    raise PortableFault(1, None)
                value_78 = value_77._read(0)
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _roots.operands[-1].append(value_79)
                value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                _roots.operands[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _roots.operands[-1].append(value_81)
                value_82 = _roots.keep(len(value_81.cells))
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_76 != value_84
                if value_85:
                    with _roots.heap.statement_context:
                        value_86 = _Cell("t2p: menu metadata inventory differs")
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_86)
                        _roots.operands[-1].append(value_87)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l13109_04f8438d7f_0.get()
                _roots.operands[-1].append(value_88)
                if value_88.tag != 6:
                    raise PortableFault(1, None)
                value_89 = value_88._read(0)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = local_t2p_l13112_e66db2f390_11.get()
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_90, value_92)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, local_t2p_l13142_bd139812e3_0, local_t2p_l13143_bb9967ef47_1, local_t2p_l13144_fb14db98c1_2, local_t2p_l13145_8b49ad5bd7_3, local_t2p_l13146_106880418a_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504"
    with state._heap.frame(state, (local_t2p_l13142_bd139812e3_0, local_t2p_l13143_bb9967ef47_1, local_t2p_l13144_fb14db98c1_2, local_t2p_l13145_8b49ad5bd7_3, local_t2p_l13146_106880418a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13142_bd139812e3_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13145_8b49ad5bd7_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13146_106880418a_4.get()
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, local_t2p_l13199_46b7b6f078_0, local_t2p_l13200_889ae040d6_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = True
    with state._heap.frame(state, (local_t2p_l13199_46b7b6f078_0, local_t2p_l13200_889ae040d6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("registerAccelerator")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13199_46b7b6f078_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l13200_889ae040d6_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("role")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, value_7, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_5, value_15], 2))
                        local_t2p_l13201_3db1cdf6f3_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l13201_3db1cdf6f3_16)
                    value_19 = _roots.keep(value_18)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, local_t2p_l13289_eaeff9362e_0, local_t2p_l13290_12f28337ff_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = True
    with state._heap.frame(state, (local_t2p_l13289_eaeff9362e_0, local_t2p_l13290_12f28337ff_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13289_eaeff9362e_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13290_12f28337ff_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("type")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l13291_1314cdbfc1_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l13291_1314cdbfc1_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, local_t2p_l13292_1f4bd0dd2d_0, local_t2p_l13293_4274a21608_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = True
    with state._heap.frame(state, (local_t2p_l13292_1f4bd0dd2d_0, local_t2p_l13293_4274a21608_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13292_1f4bd0dd2d_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13293_4274a21608_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("badge")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l13294_c879a35ca7_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l13294_c879a35ca7_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, local_t2p_l13355_0300648e01_0, local_t2p_l13356_13423312eb_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, unit_628c875e6a60, unit_63d147cc25ef, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = True
    with state._heap.frame(state, (local_t2p_l13355_0300648e01_0, local_t2p_l13356_13423312eb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13355_0300648e01_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("getItemCount")
                        _roots.operands[-1].append(value_6)
                        def value_7():
                            def invoke():
                                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state)
                            def clone():
                                return value_7()
                            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l13356_13423312eb_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_11, value_16], 2))
                        local_t2p_l13357_09bc4e6e2f_17 = _roots.bind(_Cell(value_17))
                    value_19 = _roots.keep(local_t2p_l13357_09bc4e6e2f_17)
                    value_20 = _roots.keep(value_19)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95(state, local_t2p_l13363_37551483d5_0, local_t2p_l13364_45cf1dd45b_1, local_t2p_l13365_799257e15e_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = True
    with state._heap.frame(state, (local_t2p_l13363_37551483d5_0, local_t2p_l13364_45cf1dd45b_1, local_t2p_l13365_799257e15e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13365_799257e15e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("id")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13363_37551483d5_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_11, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13394_dd5445eec3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13394_dd5445eec3_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
