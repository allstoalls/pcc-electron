# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31 = False
def fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31"
    global _linked_fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31 = True
    try:
        value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_DOCUMENT_CLICKS", True)
        local_t2p_l46_1d7e83e9bb_1 = value_1
        value_3 = local_t2p_l46_1d7e83e9bb_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l46_1d7e83e9bb_1
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
            value_10 = value_9 == "1"
            value_6 = value_10
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee = False
def fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, local_t2p_l81_ac80d6242e_6, local_t2p_l82_620cd159b2_7, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
        local_t2p_l77_93acd82ba8_2 = local_t2p_l77_93acd82ba8_2._value if not local_t2p_l77_93acd82ba8_2._state else local_t2p_l77_93acd82ba8_2.get()
        local_t2p_l78_74f2c69a00_3 = local_t2p_l78_74f2c69a00_3._value if not local_t2p_l78_74f2c69a00_3._state else local_t2p_l78_74f2c69a00_3.get()
        local_t2p_l79_e582939d8a_4 = local_t2p_l79_e582939d8a_4._value if not local_t2p_l79_e582939d8a_4._state else local_t2p_l79_e582939d8a_4.get()
        local_t2p_l80_57d75c6e32_5 = local_t2p_l80_57d75c6e32_5._value if not local_t2p_l80_57d75c6e32_5._state else local_t2p_l80_57d75c6e32_5.get()
        local_t2p_l81_ac80d6242e_6 = local_t2p_l81_ac80d6242e_6._value if not local_t2p_l81_ac80d6242e_6._state else local_t2p_l81_ac80d6242e_6.get()
        local_t2p_l82_620cd159b2_7 = local_t2p_l82_620cd159b2_7._value if not local_t2p_l82_620cd159b2_7._state else local_t2p_l82_620cd159b2_7.get()
    global _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee, unit_41a0f735a912, unit_8be6cf453c95, unit_bf1fa2fbb3cc, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee = True
    try:
        value_9 = _Vector([], 0)
        local_t2p_l83_8862fa430a_9 = _Cell(value_9)
        value_11 = local_t2p_l83_8862fa430a_9
        value_12 = value_11
        local_t2p_l84_b80febd6a6_12 = value_12
        value_14 = None
        try:
            try:
                value_16 = local_t2p_l75_8904cfc5f1_0
                value_17 = local_t2p_l76_7abea40ec6_1
                value_18 = local_t2p_l79_e582939d8a_4
                value_19 = local_t2p_l80_57d75c6e32_5
                value_20 = local_t2p_l77_93acd82ba8_2
                value_21 = _Cell(value_20)
                value_22 = local_t2p_l78_74f2c69a00_3
                value_23 = _Cell(value_22)
                value_24 = local_t2p_l84_b80febd6a6_12
                value_25 = _Cell(value_24)
                def value_26(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_27 = capture0._value if not capture0._state else capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1._value if not capture1._state else capture1.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture2._value if not capture2._state else capture2.get()
                        value_32 = _Cell(value_31)
                        return value_26(value_28, value_30, value_32)
                    return _Function(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea, invoke, clone, state._function_code(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea), (state, capture0, capture1, capture2,))
                value_33 = value_26(value_21, value_23, value_25)
                def value_34():
                    def invoke():
                        return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_ea115b40c2(state)
                    def clone():
                        return value_34()
                    return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_ea115b40c2, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_ea115b40c2), (state, ))
                value_35 = value_34()
                value_36 = local_t2p_l81_ac80d6242e_6
                value_37 = local_t2p_l82_620cd159b2_7
                value_38 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9(state, value_16, value_17, value_18, value_19, value_33, value_35, value_36, value_37, True)
            except _Thrown as value_15:
                raise
        except BaseException as value_15:
            value_14 = value_15
        if not isinstance(value_14, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_14):
                    local_t2p_l85_d19e62c43f_38 = 0.0
                    while True:
                        value_40 = local_t2p_l85_d19e62c43f_38
                        value_41 = local_t2p_l84_b80febd6a6_12
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = value_40 < value_45
                        value_47 = value_46
                        if not value_47:
                            break
                        try:
                            def value_48():
                                nonlocal local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, local_t2p_l81_ac80d6242e_6, local_t2p_l82_620cd159b2_7, local_t2p_l85_d19e62c43f_38
                                value_49 = local_t2p_l84_b80febd6a6_12
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49._value if not value_49._state else value_49.get()
                                value_51 = local_t2p_l85_d19e62c43f_38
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
                                value_55 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_54, True)
                            value_48()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            def value_56():
                                nonlocal local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, local_t2p_l81_ac80d6242e_6, local_t2p_l82_620cd159b2_7, local_t2p_l85_d19e62c43f_38
                                value_57 = local_t2p_l85_d19e62c43f_38
                                value_58 = value_57 + 1.0
                                local_t2p_l85_d19e62c43f_38 = value_58
                            value_56()
                        except _Continue:
                            continue
                        except _Break:
                            break
            except BaseException as value_15:
                value_14 = value_15
        if value_14 is not None:
            raise value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3, local_t2p_l102_cfdbf1cea5_4, local_t2p_l103_c6600a5705_5, local_t2p_l104_7e36effbcb_6, local_t2p_l105_94afa48e74_7, local_t2p_l106_ce297db04e_8, local_t2p_l107_4e12ac27c8_9, local_t2p_l108_d9cd7b3475_10, local_t2p_l109_9cb708f1bd_11, local_t2p_l110_ea352cdc7a_12, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
        local_t2p_l100_b145b592de_2 = local_t2p_l100_b145b592de_2._value if not local_t2p_l100_b145b592de_2._state else local_t2p_l100_b145b592de_2.get()
        local_t2p_l101_11840e347f_3 = local_t2p_l101_11840e347f_3._value if not local_t2p_l101_11840e347f_3._state else local_t2p_l101_11840e347f_3.get()
        local_t2p_l102_cfdbf1cea5_4 = local_t2p_l102_cfdbf1cea5_4._value if not local_t2p_l102_cfdbf1cea5_4._state else local_t2p_l102_cfdbf1cea5_4.get()
        local_t2p_l103_c6600a5705_5 = local_t2p_l103_c6600a5705_5._value if not local_t2p_l103_c6600a5705_5._state else local_t2p_l103_c6600a5705_5.get()
        local_t2p_l104_7e36effbcb_6 = local_t2p_l104_7e36effbcb_6._value if not local_t2p_l104_7e36effbcb_6._state else local_t2p_l104_7e36effbcb_6.get()
        local_t2p_l105_94afa48e74_7 = local_t2p_l105_94afa48e74_7._value if not local_t2p_l105_94afa48e74_7._state else local_t2p_l105_94afa48e74_7.get()
        local_t2p_l106_ce297db04e_8 = local_t2p_l106_ce297db04e_8._value if not local_t2p_l106_ce297db04e_8._state else local_t2p_l106_ce297db04e_8.get()
        local_t2p_l107_4e12ac27c8_9 = local_t2p_l107_4e12ac27c8_9._value if not local_t2p_l107_4e12ac27c8_9._state else local_t2p_l107_4e12ac27c8_9.get()
        local_t2p_l108_d9cd7b3475_10 = local_t2p_l108_d9cd7b3475_10._value if not local_t2p_l108_d9cd7b3475_10._state else local_t2p_l108_d9cd7b3475_10.get()
        local_t2p_l109_9cb708f1bd_11 = local_t2p_l109_9cb708f1bd_11._value if not local_t2p_l109_9cb708f1bd_11._state else local_t2p_l109_9cb708f1bd_11.get()
        local_t2p_l110_ea352cdc7a_12 = local_t2p_l110_ea352cdc7a_12._value if not local_t2p_l110_ea352cdc7a_12._state else local_t2p_l110_ea352cdc7a_12.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d, unit_8be6cf453c95
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_885604d60d = True
    try:
        value_14 = local_t2p_l98_fb80d8a83a_0
        value_15 = local_t2p_l99_92f082e013_1
        value_16 = local_t2p_l100_b145b592de_2
        value_17 = local_t2p_l101_11840e347f_3
        value_18 = local_t2p_l102_cfdbf1cea5_4
        value_19 = local_t2p_l103_c6600a5705_5
        value_20 = local_t2p_l104_7e36effbcb_6
        value_21 = local_t2p_l105_94afa48e74_7
        value_22 = local_t2p_l106_ce297db04e_8
        value_23 = local_t2p_l107_4e12ac27c8_9
        value_24 = local_t2p_l108_d9cd7b3475_10
        value_25 = local_t2p_l109_9cb708f1bd_11
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l111_90fcc95819_27 = _Cell(value_27)
        value_29 = local_t2p_l111_90fcc95819_27
        value_30 = value_29
        value_31 = local_t2p_l110_ea352cdc7a_12
        value_32 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a(state, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_30, value_31, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_f4db41ee9d(state, local_t2p_l328_670452ffce_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_f4db41ee9d"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
        local_t2p_l375_d66d67585e_1 = local_t2p_l375_d66d67585e_1._value if not local_t2p_l375_d66d67585e_1._state else local_t2p_l375_d66d67585e_1.get()
        local_t2p_l376_fb16f85676_2 = local_t2p_l376_fb16f85676_2._value if not local_t2p_l376_fb16f85676_2._state else local_t2p_l376_fb16f85676_2.get()
        local_t2p_l377_3c3776ac74_3 = local_t2p_l377_3c3776ac74_3._value if not local_t2p_l377_3c3776ac74_3._state else local_t2p_l377_3c3776ac74_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331:
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6233a6c331 = True
    try:
        value_5 = local_t2p_l375_d66d67585e_1
        value_6 = local_t2p_l376_fb16f85676_2
        value_7 = local_t2p_l374_9ec5c4477e_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = 0.0
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        if value_10 < 0 or value_10 >= len(value_8.cells):
            raise PortableFault(1, None)
        value_11 = value_8.cells[value_10]
        value_11 = value_11._value if not value_11._state else value_11.get()
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        value_14 = local_t2p_l377_3c3776ac74_3
        value_15 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, value_5, value_6, value_13, value_14, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_648575bebf(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_648575bebf"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result
