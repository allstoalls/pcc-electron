# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
        local_t2p_l50_a93244f920_3 = local_t2p_l50_a93244f920_3._value if not local_t2p_l50_a93244f920_3._state else local_t2p_l50_a93244f920_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa, unit_502dee50c8d5, unit_85441b2ce661, unit_8be6cf453c95
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa = True
    try:
        value_5 = local_t2p_l47_e24738c294_0
        value_6 = local_t2p_l48_6e13c3f6c3_1
        value_7 = local_t2p_l49_dfa465f779_2
        value_8 = local_t2p_l50_a93244f920_3
        def value_9():
            def invoke(argument0):
                return unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_b9873a82fe(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_b9873a82fe, invoke, clone, state._function_code(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_b9873a82fe), (state, ))
        value_10 = value_9()
        def value_11():
            def invoke():
                return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_608c203c6d(state)
            def clone():
                return value_11()
            return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_608c203c6d, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_608c203c6d), (state, ))
        value_12 = value_11()
        value_13 = _Vector([], 0)
        local_t2p_l51_495981ac44_13 = _Cell(value_13)
        value_15 = local_t2p_l51_495981ac44_13
        value_16 = value_15
        value_17 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9(state, value_5, value_6, value_7, value_8, value_10, value_12, value_16, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97(state, local_t2p_l225_a8efe57cb0_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7f9f9f5c97 = True
    try:
        value_2 = state.global_t2p_rt_browser_replay_ts_bindHostService_016417c5c3
        value_2 = value_2._value if not value_2._state else value_2.get()
        local_t2p_l226_6c9e9c148d_2 = value_2
        value_4 = local_t2p_l225_a8efe57cb0_0
        state.global_t2p_rt_browser_replay_ts_bindHostService_016417c5c3.value = value_4
        value_5 = local_t2p_l226_6c9e9c148d_2
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af = False
def fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af(state, local_t2p_l279_6d31a1df08_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af"
    if not _by_value:
        local_t2p_l279_6d31a1df08_0 = local_t2p_l279_6d31a1df08_0._value if not local_t2p_l279_6d31a1df08_0._state else local_t2p_l279_6d31a1df08_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af = True
    try:
        value_2 = local_t2p_l279_6d31a1df08_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l280_ccb2842d97_5 = _Cell(value_5)
        value_7 = local_t2p_l280_ccb2842d97_5
        value_8 = value_7
        local_t2p_l281_864fd093f5_8 = value_8
        value_10 = local_t2p_l281_864fd093f5_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 < 1.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l281_864fd093f5_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_21 > 6.0
            value_16 = value_22
        value_23 = value_16
        if not value_16:
            value_24 = local_t2p_l281_864fd093f5_8
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 0.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = value_28 == 48.0
            value_23 = value_29
        if value_23:
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid desktop descriptor", True)
        else:
            pass
        local_t2p_l282_eccd916f33_30 = 0.0
        local_t2p_l283_a60f7df81f_31 = 0.0
        while True:
            value_33 = local_t2p_l283_a60f7df81f_31
            value_34 = local_t2p_l281_864fd093f5_8
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 < value_38
            value_40 = value_39
            if not value_40:
                break
            try:
                value_41 = local_t2p_l281_864fd093f5_8
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l283_a60f7df81f_31
                value_44 = value_43
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_46 = value_42.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = value_46 < 48.0
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l281_864fd093f5_8
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l283_a60f7df81f_31
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_54 = value_50.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    value_55 = value_54 > 57.0
                    value_48 = value_55
                if value_48:
                    value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid desktop descriptor", True)
                else:
                    pass
                value_57 = local_t2p_l282_eccd916f33_30
                value_58 = value_57 * 10.0
                value_59 = local_t2p_l281_864fd093f5_8
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l283_a60f7df81f_31
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_64 = value_60.cells[value_63]
                value_64 = value_64._value if not value_64._state else value_64.get()
                value_65 = value_58 + value_64
                value_66 = value_65 - 48.0
                local_t2p_l282_eccd916f33_30 = value_66
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_67 = local_t2p_l283_a60f7df81f_31
                value_68 = value_67 + 1.0
                local_t2p_l283_a60f7df81f_31 = value_68
            except _Continue:
                continue
            except _Break:
                break
        value_69 = local_t2p_l282_eccd916f33_30
        value_70 = value_69 < 3.0
        if value_70:
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: standard streams cannot carry desktop requests", True)
        else:
            pass
        value_72 = local_t2p_l279_6d31a1df08_0
        value_73 = "/dev/fd/" + value_72
        return value_73
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6, local_t2p_l385_56d5c46ce1_7, local_t2p_l386_24bcf44e94_8, local_t2p_l387_4172b1a838_9, local_t2p_l388_6f31287587_10, local_t2p_l389_3da7494dc8_11, local_t2p_l390_a7b6cdc305_12, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335"
    if not _by_value:
        local_t2p_l378_4cbf8bf8ea_0 = local_t2p_l378_4cbf8bf8ea_0._value if not local_t2p_l378_4cbf8bf8ea_0._state else local_t2p_l378_4cbf8bf8ea_0.get()
        local_t2p_l379_bc5cb47596_1 = local_t2p_l379_bc5cb47596_1._value if not local_t2p_l379_bc5cb47596_1._state else local_t2p_l379_bc5cb47596_1.get()
        local_t2p_l380_2a14d53fa9_2 = local_t2p_l380_2a14d53fa9_2._value if not local_t2p_l380_2a14d53fa9_2._state else local_t2p_l380_2a14d53fa9_2.get()
        local_t2p_l381_1f63369ed3_3 = local_t2p_l381_1f63369ed3_3._value if not local_t2p_l381_1f63369ed3_3._state else local_t2p_l381_1f63369ed3_3.get()
        local_t2p_l382_eec980ca0d_4 = local_t2p_l382_eec980ca0d_4._value if not local_t2p_l382_eec980ca0d_4._state else local_t2p_l382_eec980ca0d_4.get()
        local_t2p_l383_c3ad26a57c_5 = local_t2p_l383_c3ad26a57c_5._value if not local_t2p_l383_c3ad26a57c_5._state else local_t2p_l383_c3ad26a57c_5.get()
        local_t2p_l384_0b8bfe78f7_6 = local_t2p_l384_0b8bfe78f7_6._value if not local_t2p_l384_0b8bfe78f7_6._state else local_t2p_l384_0b8bfe78f7_6.get()
        local_t2p_l385_56d5c46ce1_7 = local_t2p_l385_56d5c46ce1_7._value if not local_t2p_l385_56d5c46ce1_7._state else local_t2p_l385_56d5c46ce1_7.get()
        local_t2p_l386_24bcf44e94_8 = local_t2p_l386_24bcf44e94_8._value if not local_t2p_l386_24bcf44e94_8._state else local_t2p_l386_24bcf44e94_8.get()
        local_t2p_l387_4172b1a838_9 = local_t2p_l387_4172b1a838_9._value if not local_t2p_l387_4172b1a838_9._state else local_t2p_l387_4172b1a838_9.get()
        local_t2p_l388_6f31287587_10 = local_t2p_l388_6f31287587_10._value if not local_t2p_l388_6f31287587_10._state else local_t2p_l388_6f31287587_10.get()
        local_t2p_l389_3da7494dc8_11 = local_t2p_l389_3da7494dc8_11._value if not local_t2p_l389_3da7494dc8_11._state else local_t2p_l389_3da7494dc8_11.get()
        local_t2p_l390_a7b6cdc305_12 = local_t2p_l390_a7b6cdc305_12._value if not local_t2p_l390_a7b6cdc305_12._state else local_t2p_l390_a7b6cdc305_12.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335, unit_41a0f735a912, unit_59bd8e19b0fc, unit_978244ecfe9e, unit_a3f5c78ce292, unit_a5245738e9c6, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_e5f333c942a7, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335 = True
    try:
        value_14 = local_t2p_l389_3da7494dc8_11
        value_15 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, value_14, True)
        local_t2p_l391_0a6d4143c5_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l392_0156687b58_17 = _Cell(value_17)
        value_19 = local_t2p_l392_0156687b58_17
        value_20 = value_19
        local_t2p_l393_684f42a4bb_20 = value_20
        value_22 = local_t2p_l384_0b8bfe78f7_6
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = local_t2p_l391_0a6d4143c5_15
        value_25 = value_23.capacity
        try:
            value_23.cells.append(_Cell(value_24))
            value_26 = len(value_23.cells)
            value_23.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
            if value_23.capacity != value_25:
                value_23.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_27 = local_t2p_l391_0a6d4143c5_15
        value_28 = local_t2p_l379_bc5cb47596_1
        value_29 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_27, value_28, True)
        local_t2p_l394_ee865972b1_29 = value_29
        value_31 = local_t2p_l391_0a6d4143c5_15
        value_32 = local_t2p_l380_2a14d53fa9_2
        value_33 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_31, value_32, True)
        local_t2p_l395_a63f6b0a08_33 = value_33
        value_35 = local_t2p_l391_0a6d4143c5_15
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        value_40 = local_t2p_l381_1f63369ed3_3
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l382_eec980ca0d_4
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l383_c3ad26a57c_5
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l388_6f31287587_10
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l393_684f42a4bb_20
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l394_ee865972b1_29
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l395_a63f6b0a08_33
        value_53 = _Cell(value_52)
        def value_54(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke():
                return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
            def clone():
                value_55 = capture0._value if not capture0._state else capture0.get()
                value_56 = _Cell(value_55)
                value_57 = capture1._value if not capture1._state else capture1.get()
                value_58 = _Cell(value_57)
                value_59 = capture2._value if not capture2._state else capture2.get()
                value_60 = _Cell(value_59)
                value_61 = capture3._value if not capture3._state else capture3.get()
                value_62 = _Cell(value_61)
                value_63 = capture4._value if not capture4._state else capture4.get()
                value_64 = _Cell(value_63)
                value_65 = capture5._value if not capture5._state else capture5.get()
                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                value_67 = _Cell(value_66)
                value_68 = capture6._value if not capture6._state else capture6.get()
                value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                value_70 = _Cell(value_69)
                return value_54(value_56, value_58, value_60, value_62, value_64, value_67, value_70)
            return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_71 = value_54(value_41, value_43, value_45, value_47, value_49, value_51, value_53)
        if value_39 is None:
            raise PortableFault(1, None)
        value_72 = value_39.invoke(value_71)
        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
        value_74 = local_t2p_l388_6f31287587_10
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = len(value_75.cells)
        value_77 = int(value_76) & ((1 << 64) - 1)
        value_78 = float(value_77)
        value_79 = value_78 > 0.0
        if value_79:
            value_80 = local_t2p_l388_6f31287587_10
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = 0.0
            if math.isnan(value_82):
                value_82 = 0
            elif math.isinf(value_82):
                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
            else:
                value_82 = int(value_82)
            value_83 = int(value_82) & ((1 << 64) - 1)
            if value_83 < 0 or value_83 >= len(value_81.cells):
                raise PortableFault(1, None)
            value_84 = value_81.cells[value_83]
            value_84 = value_84._value if not value_84._state else value_84.get()
            raise _Thrown("_exception_e18b50ad06c684", value_84, True)
        else:
            pass
        value_85 = local_t2p_l391_0a6d4143c5_15
        if value_85 is None:
            raise PortableFault(1, None)
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = (value_86._fields[8].get() if value_86._addressed & (1 << 8) else value_86._fields[8])
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = len(value_88.cells)
        value_90 = int(value_89) & ((1 << 64) - 1)
        value_91 = float(value_90)
        value_92 = value_91 != 1.0
        value_93 = value_92
        if not value_92:
            value_94 = local_t2p_l386_24bcf44e94_8
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = len(value_95.cells)
            value_97 = int(value_96) & ((1 << 64) - 1)
            value_98 = float(value_97)
            value_99 = value_98 != 1.0
            value_93 = value_99
        value_100 = value_93
        if not value_93:
            value_101 = local_t2p_l387_4172b1a838_9
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = len(value_102.cells)
            value_104 = int(value_103) & ((1 << 64) - 1)
            value_105 = float(value_104)
            value_106 = value_105 != 1.0
            value_100 = value_106
        value_107 = value_100
        if not value_100:
            value_108 = local_t2p_l391_0a6d4143c5_15
            if value_108 is None:
                raise PortableFault(1, None)
            value_109 = value_108._value if not value_108._state else value_108.get()
            value_110 = (value_109._fields[6].get() if value_109._addressed & (1 << 6) else value_109._fields[6])
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = len(value_113.cells)
            value_115 = int(value_114) & ((1 << 64) - 1)
            value_116 = float(value_115)
            value_117 = value_116 == 0.0
            value_107 = value_117
        if value_107:
            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original main did not register its window and IPC handlers", True)
            raise _Return(None)
        else:
            pass
        local_t2p_l396_9ca710b6bd_118 = 0.0
        while True:
            value_120 = local_t2p_l396_9ca710b6bd_118
            value_121 = local_t2p_l393_684f42a4bb_20
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = len(value_122.cells)
            value_124 = int(value_123) & ((1 << 64) - 1)
            value_125 = float(value_124)
            value_126 = value_120 < value_125
            value_127 = value_126
            if not value_127:
                break
            try:
                value_128 = local_t2p_l391_0a6d4143c5_15
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = (value_129._fields[6].get() if value_129._addressed & (1 << 6) else value_129._fields[6])
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130._value if not value_130._state else value_130.get()
                value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                value_133 = local_t2p_l393_684f42a4bb_20
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = local_t2p_l396_9ca710b6bd_118
                value_136 = value_135
                if math.isnan(value_136):
                    value_136 = 0
                elif math.isinf(value_136):
                    value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                else:
                    value_136 = int(value_136)
                value_137 = int(value_136) & ((1 << 64) - 1)
                if value_137 < 0 or value_137 >= len(value_134.cells):
                    raise PortableFault(1, None)
                value_138 = value_134.cells[value_137]
                value_138 = value_138._value if not value_138._state else value_138.get()
                value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_138, True)
                value_140 = _Cell(value_139)
                value_141 = _Vector([value_140], 1)
                local_t2p_l397_42544d1d8d_141 = _Cell(value_141)
                value_143 = local_t2p_l397_42544d1d8d_141
                value_144 = value_143
                value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_132, "removeHandler", value_144, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_146 = local_t2p_l396_9ca710b6bd_118
                value_147 = value_146 + 1.0
                local_t2p_l396_9ca710b6bd_118 = value_147
            except _Continue:
                continue
            except _Break:
                break
        value_148 = local_t2p_l391_0a6d4143c5_15
        if value_148 is None:
            raise PortableFault(1, None)
        value_149 = value_148._value if not value_148._state else value_148.get()
        value_150 = (value_149._fields[8].get() if value_149._addressed & (1 << 8) else value_149._fields[8])
        if value_150 is None:
            raise PortableFault(1, None)
        value_151 = value_150._value if not value_150._state else value_150.get()
        value_152 = 0.0
        if math.isnan(value_152):
            value_152 = 0
        elif math.isinf(value_152):
            value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
        else:
            value_152 = int(value_152)
        value_153 = int(value_152) & ((1 << 64) - 1)
        if value_153 < 0 or value_153 >= len(value_151.cells):
            raise PortableFault(1, None)
        value_154 = value_151.cells[value_153]
        value_154 = value_154._value if not value_154._state else value_154.get()
        local_t2p_l398_6356d2a8f4_154 = value_154
        value_156 = local_t2p_l386_24bcf44e94_8
        if value_156 is None:
            raise PortableFault(1, None)
        value_157 = value_156._value if not value_156._state else value_156.get()
        value_158 = 0.0
        if math.isnan(value_158):
            value_158 = 0
        elif math.isinf(value_158):
            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
        else:
            value_158 = int(value_158)
        value_159 = int(value_158) & ((1 << 64) - 1)
        if value_159 < 0 or value_159 >= len(value_157.cells):
            raise PortableFault(1, None)
        value_160 = value_157.cells[value_159]
        value_160 = value_160._value if not value_160._state else value_160.get()
        if value_160 is None:
            raise PortableFault(1, None)
        value_161 = value_160._value if not value_160._state else value_160.get()
        value_162 = (value_161._fields[1].get() if value_161._addressed & (1 << 1) else value_161._fields[1])
        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "webPreferences", True)
        value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "additionalArguments", True)
        local_t2p_l399_3667e9a70a_164 = value_164
        value_166 = _Vector([], 0)
        local_t2p_l400_502dc902b0_166 = _Cell(value_166)
        value_168 = local_t2p_l400_502dc902b0_166
        value_169 = value_168
        local_t2p_l401_708029a851_169 = value_169
        local_t2p_l402_f15f260e94_170 = 0.0
        while True:
            value_172 = local_t2p_l402_f15f260e94_170
            value_173 = local_t2p_l399_3667e9a70a_164
            value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_173, True)
            value_175 = value_172 < value_174
            value_176 = value_175
            if not value_176:
                break
            try:
                value_177 = local_t2p_l399_3667e9a70a_164
                value_178 = local_t2p_l402_f15f260e94_170
                value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_177, value_178, True)
                local_t2p_l403_6b35d8057f_179 = value_179
                value_181 = local_t2p_l403_6b35d8057f_179
                value_182 = value_181.tag
                value_183 = value_182 != 4
                if value_183:
                    def value_184():
                        nonlocal local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6, local_t2p_l385_56d5c46ce1_7, local_t2p_l386_24bcf44e94_8, local_t2p_l387_4172b1a838_9, local_t2p_l388_6f31287587_10, local_t2p_l389_3da7494dc8_11, local_t2p_l390_a7b6cdc305_12, local_t2p_l402_f15f260e94_170
                        value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original preload argument is not a string", True)
                        raise _Return(None)
                    value_184()
                else:
                    pass
                value_186 = local_t2p_l401_708029a851_169
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186._value if not value_186._state else value_186.get()
                value_188 = local_t2p_l403_6b35d8057f_179
                if value_188.tag != 4:
                    raise PortableFault(1, None)
                value_189 = (value_188._payload[0] if type(value_188._payload) is tuple else value_188._payload[0].get())
                value_190 = value_187.capacity
                try:
                    value_187.cells.append(_Cell(value_189))
                    value_191 = len(value_187.cells)
                    value_187.capacity = value_190 if value_191 <= value_190 else max(value_191, max(1, value_190 * 2))
                    if value_187.capacity != value_190:
                        value_187.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_192 = local_t2p_l402_f15f260e94_170
                value_193 = value_192 + 1.0
                local_t2p_l402_f15f260e94_170 = value_193
            except _Continue:
                continue
            except _Break:
                break
        value_194 = local_t2p_l390_a7b6cdc305_12
        if value_194 is None:
            raise PortableFault(1, None)
        value_195 = value_194._value if not value_194._state else value_194.get()
        value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
        if value_196 is None:
            raise PortableFault(1, None)
        value_197 = value_196._value if not value_196._state else value_196.get()
        value_198 = (value_197._fields[0].get() if value_197._addressed & (1 << 0) else value_197._fields[0])
        value_199 = local_t2p_l401_708029a851_169
        value_200 = local_t2p_l390_a7b6cdc305_12
        if value_200 is None:
            raise PortableFault(1, None)
        value_201 = value_200._value if not value_200._state else value_200.get()
        value_202 = (value_201._fields[3].get() if value_201._addressed & (1 << 3) else value_201._fields[3])
        if value_202 is None:
            raise PortableFault(1, None)
        value_203 = value_202._value if not value_202._state else value_202.get()
        value_204 = (value_203._fields[6].get() if value_203._addressed & (1 << 6) else value_203._fields[6])
        value_205 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_204)
        local_t2p_l404_5f22ac6c13_205 = _Cell(value_205)
        value_207 = local_t2p_l404_5f22ac6c13_205
        value_208 = value_207
        value_209 = local_t2p_l385_56d5c46ce1_7
        value_210 = _Cell(value_209)
        value_211 = local_t2p_l391_0a6d4143c5_15
        value_212 = _Cell(value_211)
        value_213 = local_t2p_l398_6356d2a8f4_154
        value_214 = _Cell(value_213)
        def value_215(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_216 = capture0._value if not capture0._state else capture0.get()
                value_217 = _Cell(value_216)
                value_218 = capture1._value if not capture1._state else capture1.get()
                value_219 = _Cell(value_218)
                value_220 = capture2._value if not capture2._state else capture2.get()
                value_221 = _Cell(value_220)
                return value_215(value_217, value_219, value_221)
            return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331), (state, capture0, capture1, capture2,))
        value_222 = value_215(value_210, value_212, value_214)
        value_223 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_198, value_199, value_208, value_222, True)
        local_t2p_l405_1e5446f27f_223 = value_223
        value_225 = local_t2p_l385_56d5c46ce1_7
        if value_225 is None:
            raise PortableFault(1, None)
        value_226 = value_225._value if not value_225._state else value_225.get()
        value_227 = local_t2p_l405_1e5446f27f_223
        value_228 = value_226.capacity
        try:
            value_226.cells.append(_Cell(value_227))
            value_229 = len(value_226.cells)
            value_226.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
            if value_226.capacity != value_228:
                value_226.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_230 = local_t2p_l391_0a6d4143c5_15
        value_231 = _Cell(value_230)
        value_232 = local_t2p_l398_6356d2a8f4_154
        value_233 = local_t2p_l405_1e5446f27f_223
        if value_233 is None:
            raise PortableFault(1, None)
        value_234 = value_233._value if not value_233._state else value_233.get()
        value_235 = (value_234._fields[3].get() if value_234._addressed & (1 << 3) else value_234._fields[3])
        value_236 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, value_231, value_232, value_235, True)
        value_237 = local_t2p_l405_1e5446f27f_223
        value_238 = local_t2p_l378_4cbf8bf8ea_0
        value_239 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_237, value_238, True)
        value_240 = "t2p-browser-replay: original main IPC handlers installed"
        value_241 = local_t2p_l391_0a6d4143c5_15
        if value_241 is None:
            raise PortableFault(1, None)
        value_242 = value_241._value if not value_241._state else value_241.get()
        value_243 = (value_242._fields[6].get() if value_242._addressed & (1 << 6) else value_242._fields[6])
        if value_243 is None:
            raise PortableFault(1, None)
        value_244 = value_243._value if not value_243._state else value_243.get()
        value_245 = (value_244._fields[2].get() if value_244._addressed & (1 << 2) else value_244._fields[2])
        if value_245 is None:
            raise PortableFault(1, None)
        value_246 = value_245._value if not value_245._state else value_245.get()
        value_247 = len(value_246.cells)
        value_248 = int(value_247) & ((1 << 64) - 1)
        value_249 = float(value_248)
        value_250 = _t2p_float_text(value_249, 64, "Decimal")
        sys.stdout.write(" ".join([value_240, value_250]) + "\n")
        value_251 = "t2p-browser-replay: original preload initialization completed"
        sys.stdout.write(" ".join([value_251]) + "\n")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4 = False
def fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4"
    global _linked_fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4, unit_8971d3305883
    if not _linked_fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        _linked_fn_t2p_rt_browser_replay_ts_bindHostService_a1512adca4 = True
    try:
        def value_1():
            def invoke(argument0):
                return unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fd0b43b541(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fd0b43b541, invoke, clone, state._function_code(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fd0b43b541), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value
