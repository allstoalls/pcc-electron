# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l91_73f9084c56_5, local_t2p_l92_887e886a3b_6, local_t2p_l93_bae8f70828_7, local_t2p_l94_457d2acd90_8, local_t2p_l95_83189293b8_9, local_t2p_l96_15cb31a92e_10, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
        local_t2p_l88_53a4f681e3_2 = local_t2p_l88_53a4f681e3_2._value if not local_t2p_l88_53a4f681e3_2._state else local_t2p_l88_53a4f681e3_2.get()
        local_t2p_l89_8ab40717a2_3 = local_t2p_l89_8ab40717a2_3._value if not local_t2p_l89_8ab40717a2_3._state else local_t2p_l89_8ab40717a2_3.get()
        local_t2p_l90_7eadb0def4_4 = local_t2p_l90_7eadb0def4_4._value if not local_t2p_l90_7eadb0def4_4._state else local_t2p_l90_7eadb0def4_4.get()
        local_t2p_l91_73f9084c56_5 = local_t2p_l91_73f9084c56_5._value if not local_t2p_l91_73f9084c56_5._state else local_t2p_l91_73f9084c56_5.get()
        local_t2p_l92_887e886a3b_6 = local_t2p_l92_887e886a3b_6._value if not local_t2p_l92_887e886a3b_6._state else local_t2p_l92_887e886a3b_6.get()
        local_t2p_l93_bae8f70828_7 = local_t2p_l93_bae8f70828_7._value if not local_t2p_l93_bae8f70828_7._state else local_t2p_l93_bae8f70828_7.get()
        local_t2p_l94_457d2acd90_8 = local_t2p_l94_457d2acd90_8._value if not local_t2p_l94_457d2acd90_8._state else local_t2p_l94_457d2acd90_8.get()
        local_t2p_l95_83189293b8_9 = local_t2p_l95_83189293b8_9._value if not local_t2p_l95_83189293b8_9._state else local_t2p_l95_83189293b8_9.get()
        local_t2p_l96_15cb31a92e_10 = local_t2p_l96_15cb31a92e_10._value if not local_t2p_l96_15cb31a92e_10._state else local_t2p_l96_15cb31a92e_10.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011, unit_8be6cf453c95
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_0f75231011 = True
    try:
        value_12 = local_t2p_l86_e42fdd540d_0
        value_13 = local_t2p_l87_b8501ed3b0_1
        value_14 = local_t2p_l88_53a4f681e3_2
        value_15 = local_t2p_l89_8ab40717a2_3
        value_16 = local_t2p_l90_7eadb0def4_4
        value_17 = local_t2p_l91_73f9084c56_5
        value_18 = local_t2p_l92_887e886a3b_6
        value_19 = local_t2p_l93_bae8f70828_7
        value_20 = local_t2p_l94_457d2acd90_8
        value_21 = local_t2p_l95_83189293b8_9
        value_22 = local_t2p_l96_15cb31a92e_10
        value_23 = _Vector([], 0)
        local_t2p_l97_710aa6b62f_23 = _Cell(value_23)
        value_25 = local_t2p_l97_710aa6b62f_23
        value_26 = value_25
        value_27 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a(state, value_12, value_13, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_26, False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_pushUnits_29869_cad859d6b9(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushUnits_29869_cad859d6b9"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
    try:
        local_t2p_l290_3751000242_2 = 0.0
        while True:
            value_4 = local_t2p_l290_3751000242_2
            value_5 = local_t2p_l289_4cb4af9464_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l289_4cb4af9464_1
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l290_3751000242_2
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                local_t2p_l291_5809a249c8_17 = value_17
                value_19 = local_t2p_l288_8122bdc4d3_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l291_5809a249c8_17
                if 256.0 == 0.0:
                    value_22 = float('nan')
                else:
                    try:
                        value_22 = math.fmod(value_21, 256.0)
                    except ValueError:
                        value_22 = float('nan')
                value_23 = value_20.capacity
                try:
                    value_20.cells.append(_Cell(value_22))
                    value_24 = len(value_20.cells)
                    value_20.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                    if value_20.capacity != value_23:
                        value_20.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_25 = local_t2p_l288_8122bdc4d3_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l291_5809a249c8_17
                value_28 = local_t2p_l291_5809a249c8_17
                if 256.0 == 0.0:
                    value_29 = float('nan')
                else:
                    try:
                        value_29 = math.fmod(value_28, 256.0)
                    except ValueError:
                        value_29 = float('nan')
                value_30 = value_27 - value_29
                if 256.0 == 0.0:
                    value_31 = float('nan') if value_30 == 0.0 or math.isnan(value_30) else math.copysign(float('inf'), value_30 * math.copysign(1.0, 256.0))
                else:
                    value_31 = value_30 / 256.0
                value_32 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_31))
                    value_33 = len(value_26.cells)
                    value_26.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_26.capacity != value_32:
                        value_26.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l290_3751000242_2
                value_35 = value_34 + 1.0
                local_t2p_l290_3751000242_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_b9873a82fe(state, local_t2p_l327_e6eb69a503_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_b9873a82fe"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90(state, local_t2p_l436_f9299e6a57_0, local_t2p_l437_889804e607_1, local_t2p_l438_aa2616c465_2, local_t2p_l439_3c123da189_3, local_t2p_l440_8d797c0d3a_4, local_t2p_l441_8510a59661_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90"
    if not _by_value:
        local_t2p_l436_f9299e6a57_0 = local_t2p_l436_f9299e6a57_0._value if not local_t2p_l436_f9299e6a57_0._state else local_t2p_l436_f9299e6a57_0.get()
        local_t2p_l437_889804e607_1 = local_t2p_l437_889804e607_1._value if not local_t2p_l437_889804e607_1._state else local_t2p_l437_889804e607_1.get()
        local_t2p_l438_aa2616c465_2 = local_t2p_l438_aa2616c465_2._value if not local_t2p_l438_aa2616c465_2._state else local_t2p_l438_aa2616c465_2.get()
        local_t2p_l439_3c123da189_3 = local_t2p_l439_3c123da189_3._value if not local_t2p_l439_3c123da189_3._state else local_t2p_l439_3c123da189_3.get()
        local_t2p_l440_8d797c0d3a_4 = local_t2p_l440_8d797c0d3a_4._value if not local_t2p_l440_8d797c0d3a_4._state else local_t2p_l440_8d797c0d3a_4.get()
        local_t2p_l441_8510a59661_5 = local_t2p_l441_8510a59661_5._value if not local_t2p_l441_8510a59661_5._state else local_t2p_l441_8510a59661_5.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90, unit_1fd1babd2492
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90 = True
    try:
        value_7 = local_t2p_l437_889804e607_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7.invoke()
        value_9 = local_t2p_l438_aa2616c465_2
        value_10 = local_t2p_l438_aa2616c465_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = value_11 + 1.0
        if value_9 is None:
            raise PortableFault(1, None)
        value_9._value = value_12
        value_9._state = 0
        value_13 = local_t2p_l439_3c123da189_3
        value_14 = local_t2p_l436_f9299e6a57_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
        if value_13 is None:
            raise PortableFault(1, None)
        value_13._value = value_20
        value_13._state = 0
        value_21 = local_t2p_l440_8d797c0d3a_4
        value_22 = local_t2p_l436_f9299e6a57_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[10].get() if value_23._addressed & (1 << 10) else value_23._fields[10])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
        if value_26:
            value_28 = local_t2p_l436_f9299e6a57_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            value_27 = value_32
        else:
            value_33 = -(1.0)
            value_27 = value_33
        if value_21 is None:
            raise PortableFault(1, None)
        value_21._value = value_27
        value_21._state = 0
        value_34 = local_t2p_l441_8510a59661_5
        value_35 = local_t2p_l436_f9299e6a57_0
        value_36 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc(state, value_35, True)
        if value_34 is None:
            raise PortableFault(1, None)
        value_34._value = value_36
        value_34._state = 0
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_operationKeys_6_7242bad684(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_operationKeys_6_7242bad684"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
