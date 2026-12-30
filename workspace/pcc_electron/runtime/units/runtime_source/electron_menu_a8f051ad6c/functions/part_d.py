# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, local_t2p_l32_adacdc6612_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
    try:
        value_2 = local_t2p_l32_adacdc6612_0
        value_3 = value_2 == "about"
        if value_3:
            return "get label(){return i?\"About\":`About ${o.app.name}`}"
        else:
            pass
        value_4 = local_t2p_l32_adacdc6612_0
        value_5 = value_4 == "hide"
        if value_5:
            return "get label(){return`Hide ${o.app.name}`}"
        else:
            pass
        value_6 = local_t2p_l32_adacdc6612_0
        value_7 = value_6 == "quit"
        if value_7:
            return "get label(){switch(process.platform){case\"darwin\":return`Quit ${o.app.name}`;case\"win32\":return\"Exit\";default:return\"Quit\"}}"
        else:
            pass
        return "get label(){return o.app.name}"
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = False
def fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a = True
    try:
        value_3 = local_t2p_l155_a896252f35_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: menu metadata owner is not an object", True)
            return None
        else:
            pass
        value_7 = _Vector([], 0)
        local_t2p_l157_50fb04dc1b_7 = _Cell(value_7)
        value_9 = local_t2p_l157_50fb04dc1b_7
        value_10 = value_9
        local_t2p_l158_d72a5b5a82_10 = value_10
        local_t2p_l159_6525af1b89_11 = 0.0
        while True:
            value_13 = local_t2p_l159_6525af1b89_11
            value_14 = local_t2p_l156_cfe87aebb9_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                local_t2p_l160_dba3228c45_20 = 0.0
                while True:
                    value_22 = local_t2p_l160_dba3228c45_20
                    value_23 = local_t2p_l155_a896252f35_0
                    if value_23.tag != 7:
                        raise PortableFault(1, None)
                    value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = len(value_27.cells)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    value_30 = float(value_29)
                    value_31 = value_22 < value_30
                    value_32 = value_31
                    if not value_32:
                        break
                    try:
                        value_33 = local_t2p_l155_a896252f35_0
                        if value_33.tag != 7:
                            raise PortableFault(1, None)
                        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = local_t2p_l160_dba3228c45_20
                        value_39 = value_38
                        if math.isnan(value_39):
                            value_39 = 0
                        elif math.isinf(value_39):
                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                        else:
                            value_39 = int(value_39)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        if value_40 < 0 or value_40 >= len(value_37.cells):
                            raise PortableFault(1, None)
                        value_41 = value_37.cells[value_40]
                        value_41 = value_41._value if not value_41._state else value_41.get()
                        local_t2p_l161_56399994a4_41 = value_41
                        value_43 = local_t2p_l161_56399994a4_41
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        value_46 = value_45.tag
                        value_47 = value_46 == 4
                        value_48 = value_47
                        if value_47:
                            value_49 = local_t2p_l161_56399994a4_41
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49._value if not value_49._state else value_49.get()
                            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                            if value_51.tag != 4:
                                raise PortableFault(1, None)
                            value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                            value_53 = local_t2p_l156_cfe87aebb9_1
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53._value if not value_53._state else value_53.get()
                            value_55 = local_t2p_l159_6525af1b89_11
                            value_56 = value_55
                            if math.isnan(value_56):
                                value_56 = 0
                            elif math.isinf(value_56):
                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                            else:
                                value_56 = int(value_56)
                            value_57 = int(value_56) & ((1 << 64) - 1)
                            if value_57 < 0 or value_57 >= len(value_54.cells):
                                raise PortableFault(1, None)
                            value_58 = value_54.cells[value_57]
                            value_58 = value_58._value if not value_58._state else value_58.get()
                            value_59 = value_52 == value_58
                            value_48 = value_59
                        if value_48:
                            value_60 = local_t2p_l158_d72a5b5a82_10
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60._value if not value_60._state else value_60.get()
                            value_62 = local_t2p_l161_56399994a4_41
                            value_63 = value_61.capacity
                            try:
                                value_61.cells.append(_Cell(value_62))
                                value_64 = len(value_61.cells)
                                value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                if value_61.capacity != value_63:
                                    value_61.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_65 = local_t2p_l160_dba3228c45_20
                        value_66 = value_65 + 1.0
                        local_t2p_l160_dba3228c45_20 = value_66
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_67 = local_t2p_l159_6525af1b89_11
                value_68 = value_67 + 1.0
                local_t2p_l159_6525af1b89_11 = value_68
            except _Continue:
                continue
            except _Break:
                break
        value_69 = local_t2p_l158_d72a5b5a82_10
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = len(value_70.cells)
        value_72 = int(value_71) & ((1 << 64) - 1)
        value_73 = float(value_72)
        value_74 = local_t2p_l155_a896252f35_0
        if value_74.tag != 7:
            raise PortableFault(1, None)
        value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = len(value_78.cells)
        value_80 = int(value_79) & ((1 << 64) - 1)
        value_81 = float(value_80)
        value_82 = value_73 != value_81
        if value_82:
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: menu metadata inventory differs", True)
            return None
        else:
            pass
        value_84 = local_t2p_l155_a896252f35_0
        if value_84.tag != 7:
            raise PortableFault(1, None)
        value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
        value_86 = local_t2p_l158_d72a5b5a82_10
        value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_85, value_86, True)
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
    try:
        value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l191_cb775d94fb_3 = local_t2p_l191_cb775d94fb_3._value if not local_t2p_l191_cb775d94fb_3._state else local_t2p_l191_cb775d94fb_3.get()
        local_t2p_l192_b4c235048b_4 = local_t2p_l192_b4c235048b_4._value if not local_t2p_l192_b4c235048b_4._state else local_t2p_l192_b4c235048b_4.get()
    try:
        value_6 = local_t2p_l188_42f5e9db0d_0
        value_7 = local_t2p_l191_cb775d94fb_3
        value_8 = local_t2p_l192_b4c235048b_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
        local_t2p_l246_0cb76d6b74_1 = local_t2p_l246_0cb76d6b74_1._value if not local_t2p_l246_0cb76d6b74_1._state else local_t2p_l246_0cb76d6b74_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "registerAccelerator", True)
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l245_2dbae27358_0
        value_6 = local_t2p_l246_0cb76d6b74_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "role", True)
        value_8 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, value_5, value_7, True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_4, value_9], 2)
        local_t2p_l247_8ba40fafca_10 = _Cell(value_10)
        value_12 = local_t2p_l247_8ba40fafca_10
        value_13 = value_12
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3"
    if not _by_value:
        local_t2p_l335_a902c26e78_0 = local_t2p_l335_a902c26e78_0._value if not local_t2p_l335_a902c26e78_0._state else local_t2p_l335_a902c26e78_0.get()
        local_t2p_l336_38fbb941ca_1 = local_t2p_l336_38fbb941ca_1._value if not local_t2p_l336_38fbb941ca_1._state else local_t2p_l336_38fbb941ca_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_db4cc8cac3 = True
    try:
        value_3 = local_t2p_l335_a902c26e78_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l336_38fbb941ca_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "type", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l337_e2a8cb9c5b_8 = _Cell(value_8)
        value_10 = local_t2p_l337_e2a8cb9c5b_8
        value_11 = value_10
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a"
    if not _by_value:
        local_t2p_l338_73e917c1d2_0 = local_t2p_l338_73e917c1d2_0._value if not local_t2p_l338_73e917c1d2_0._state else local_t2p_l338_73e917c1d2_0.get()
        local_t2p_l339_697156627f_1 = local_t2p_l339_697156627f_1._value if not local_t2p_l339_697156627f_1._state else local_t2p_l339_697156627f_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_151829a04a = True
    try:
        value_3 = local_t2p_l338_73e917c1d2_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l339_697156627f_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "badge", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l340_8671252379_8 = _Cell(value_8)
        value_10 = local_t2p_l340_8671252379_8
        value_11 = value_10
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba"
    if not _by_value:
        local_t2p_l401_708029a851_0 = local_t2p_l401_708029a851_0._value if not local_t2p_l401_708029a851_0._state else local_t2p_l401_708029a851_0.get()
        local_t2p_l402_f15f260e94_1 = local_t2p_l402_f15f260e94_1._value if not local_t2p_l402_f15f260e94_1._state else local_t2p_l402_f15f260e94_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, unit_51fda80c043a, unit_628c875e6a60, unit_63d147cc25ef
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba = True
    try:
        value_3 = local_t2p_l401_708029a851_0
        def value_4():
            def invoke():
                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state)
            def clone():
                return value_4()
            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb), (state, ))
        value_5 = value_4()
        value_6 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_3, "getItemCount", value_5, True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l402_f15f260e94_1
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_7, value_10], 2)
        local_t2p_l403_6b35d8057f_11 = _Cell(value_11)
        value_13 = local_t2p_l403_6b35d8057f_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95"
    if not _by_value:
        local_t2p_l409_9f61996219_0 = local_t2p_l409_9f61996219_0._value if not local_t2p_l409_9f61996219_0._state else local_t2p_l409_9f61996219_0.get()
        local_t2p_l411_d1da75cbbd_2 = local_t2p_l411_d1da75cbbd_2._value if not local_t2p_l411_d1da75cbbd_2._state else local_t2p_l411_d1da75cbbd_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95 = True
    try:
        value_4 = local_t2p_l411_d1da75cbbd_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "id", True)
        value_7 = local_t2p_l409_9f61996219_0
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l440_8d797c0d3a_1 = _Cell(value_1)
        value_3 = local_t2p_l440_8d797c0d3a_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
