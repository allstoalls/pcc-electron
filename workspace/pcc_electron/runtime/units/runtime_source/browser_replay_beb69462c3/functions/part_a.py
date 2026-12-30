# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
    try:
        value_3 = local_t2p_l285_2425caa580_1
        local_t2p_l286_8dc26dbca8_3 = value_3
        local_t2p_l287_01dde00aec_4 = 0.0
        while True:
            value_6 = local_t2p_l287_01dde00aec_4
            value_7 = value_6 < 4.0
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l284_dfa7d30a39_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = local_t2p_l286_8dc26dbca8_3
                if 256.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 256.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10.capacity
                try:
                    value_10.cells.append(_Cell(value_12))
                    value_14 = len(value_10.cells)
                    value_10.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
                    if value_10.capacity != value_13:
                        value_10.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_15 = local_t2p_l286_8dc26dbca8_3
                value_16 = local_t2p_l286_8dc26dbca8_3
                if 256.0 == 0.0:
                    value_17 = float('nan')
                else:
                    try:
                        value_17 = math.fmod(value_16, 256.0)
                    except ValueError:
                        value_17 = float('nan')
                value_18 = value_15 - value_17
                if 256.0 == 0.0:
                    value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 256.0))
                else:
                    value_19 = value_18 / 256.0
                local_t2p_l286_8dc26dbca8_3 = value_19
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l287_01dde00aec_4
                value_21 = value_20 + 1.0
                local_t2p_l287_01dde00aec_4 = value_21
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_499f7d7f48(state, local_t2p_l326_c078a6d1d4_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_499f7d7f48"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_608c203c6d(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_608c203c6d"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_ef11df4dda(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_ef11df4dda"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6(state, local_t2p_l354_3cc7795cc5_0, local_t2p_l355_f589554cb5_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6"
    if not _by_value:
        local_t2p_l354_3cc7795cc5_0 = local_t2p_l354_3cc7795cc5_0._value if not local_t2p_l354_3cc7795cc5_0._state else local_t2p_l354_3cc7795cc5_0.get()
        local_t2p_l355_f589554cb5_1 = local_t2p_l355_f589554cb5_1._value if not local_t2p_l355_f589554cb5_1._state else local_t2p_l355_f589554cb5_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6 = True
    try:
        local_t2p_l356_bd67c8ae33_2 = 0.0
        while True:
            value_4 = local_t2p_l356_bd67c8ae33_2
            value_5 = local_t2p_l354_3cc7795cc5_0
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
                value_12 = local_t2p_l354_3cc7795cc5_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l356_bd67c8ae33_2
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
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l355_f589554cb5_1
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_20, True)
                if value_21:
                    value_22 = local_t2p_l354_3cc7795cc5_0
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l356_bd67c8ae33_2
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_23.cells):
                        raise PortableFault(1, None)
                    value_27 = value_23.cells[value_26]
                    value_27 = value_27._value if not value_27._state else value_27.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                    return value_29
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l356_bd67c8ae33_2
                value_31 = value_30 + 1.0
                local_t2p_l356_bd67c8ae33_2 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: main window handle is not owned by this replay", True)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e36fb475f(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e36fb475f"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_163da09ace(state, local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_163da09ace"
    if not _by_value:
        local_t2p_l411_d1da75cbbd_0 = local_t2p_l411_d1da75cbbd_0._value if not local_t2p_l411_d1da75cbbd_0._state else local_t2p_l411_d1da75cbbd_0.get()
        local_t2p_l412_d6f2a82f83_1 = local_t2p_l412_d6f2a82f83_1._value if not local_t2p_l412_d6f2a82f83_1._state else local_t2p_l412_d6f2a82f83_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l412_d6f2a82f83_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[15].get() if value_6._addressed & (1 << 15) else value_6._fields[15])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_4 = value_8
        except PortableFault as value_9:
            value_3 = value_9
            value_4 = None
        def value_10():
            def invoke():
                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e36fb475f(state)
            def clone():
                return value_10()
            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e36fb475f, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e36fb475f), (state, ))
        value_11 = value_10()
        if value_3 is not None:
            raise value_3
        value_4._cell(0).value = value_11
        value_12 = local_t2p_l411_d1da75cbbd_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12.invoke()
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2, local_t2p_l416_80449e707c_3, local_t2p_l417_d86c330bbb_4, local_t2p_l418_86f5d81ddc_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d"
    if not _by_value:
        local_t2p_l413_db0194291d_0 = local_t2p_l413_db0194291d_0._value if not local_t2p_l413_db0194291d_0._state else local_t2p_l413_db0194291d_0.get()
        local_t2p_l414_2e85eb511f_1 = local_t2p_l414_2e85eb511f_1._value if not local_t2p_l414_2e85eb511f_1._state else local_t2p_l414_2e85eb511f_1.get()
        local_t2p_l415_301f0c8f2d_2 = local_t2p_l415_301f0c8f2d_2._value if not local_t2p_l415_301f0c8f2d_2._state else local_t2p_l415_301f0c8f2d_2.get()
        local_t2p_l416_80449e707c_3 = local_t2p_l416_80449e707c_3._value if not local_t2p_l416_80449e707c_3._state else local_t2p_l416_80449e707c_3.get()
        local_t2p_l417_d86c330bbb_4 = local_t2p_l417_d86c330bbb_4._value if not local_t2p_l417_d86c330bbb_4._state else local_t2p_l417_d86c330bbb_4.get()
        local_t2p_l418_86f5d81ddc_5 = local_t2p_l418_86f5d81ddc_5._value if not local_t2p_l418_86f5d81ddc_5._state else local_t2p_l418_86f5d81ddc_5.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d = True
    try:
        value_7 = local_t2p_l413_db0194291d_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = local_t2p_l414_2e85eb511f_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = local_t2p_l415_301f0c8f2d_2
        value_14 = local_t2p_l416_80449e707c_3
        value_15 = local_t2p_l417_d86c330bbb_4
        value_16 = local_t2p_l418_86f5d81ddc_5
        value_17 = unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e(state, value_9, value_12, value_13, value_14, value_15, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
