# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998(state, local_t2p_l24983_75cae8c95e_0, local_t2p_l24984_c9b4bd5df0_1, local_t2p_l24985_dd7c66e623_2, local_t2p_l24986_8624959b04_3, local_t2p_l24987_ea20292cca_4, local_t2p_l24988_4d85c8d72a_5, local_t2p_l24989_ab34d4b8b9_6, local_t2p_l24990_dbea6bc070_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c4266ec998 = True
    with state._heap.frame(state, (local_t2p_l24983_75cae8c95e_0, local_t2p_l24984_c9b4bd5df0_1, local_t2p_l24985_dd7c66e623_2, local_t2p_l24986_8624959b04_3, local_t2p_l24987_ea20292cca_4, local_t2p_l24988_4d85c8d72a_5, local_t2p_l24989_ab34d4b8b9_6, local_t2p_l24990_dbea6bc070_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l24983_75cae8c95e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24984_c9b4bd5df0_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24985_dd7c66e623_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l24986_8624959b04_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24987_ea20292cca_4.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l24988_4d85c8d72a_5.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l24989_ab34d4b8b9_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l24991_b28735bc77_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l24991_b28735bc77_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l24990_dbea6bc070_7.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966(state, value_11, value_13, value_15, value_17, value_19, value_21, value_28, value_30)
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

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0(state, local_t2p_l25003_c62597da42_0, local_t2p_l25004_e897ff5d6f_1, local_t2p_l25005_9824b91af6_2, local_t2p_l25006_74cbaac296_3, local_t2p_l25007_77b39bf3e9_4, local_t2p_l25008_313f7595fa_5, local_t2p_l25009_409eb49bb9_6, local_t2p_l25010_2b81e1d14d_7, local_t2p_l25011_a6e3e284ea_8, local_t2p_l25012_bdbfc0912f_9, local_t2p_l25013_7bea5a58a0_10) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0, unit_8f845ae2e93b
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7a2878efe0 = True
    with state._heap.frame(state, (local_t2p_l25003_c62597da42_0, local_t2p_l25004_e897ff5d6f_1, local_t2p_l25005_9824b91af6_2, local_t2p_l25006_74cbaac296_3, local_t2p_l25007_77b39bf3e9_4, local_t2p_l25008_313f7595fa_5, local_t2p_l25009_409eb49bb9_6, local_t2p_l25010_2b81e1d14d_7, local_t2p_l25011_a6e3e284ea_8, local_t2p_l25012_bdbfc0912f_9, local_t2p_l25013_7bea5a58a0_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l25003_c62597da42_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l25004_e897ff5d6f_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l25005_9824b91af6_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l25006_74cbaac296_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l25007_77b39bf3e9_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l25008_313f7595fa_5.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l25009_409eb49bb9_6.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l25010_2b81e1d14d_7.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l25011_a6e3e284ea_8.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l25012_bdbfc0912f_9.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l25013_7bea5a58a0_10.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = _Vector([], 0)
                        local_t2p_l25014_fba2bc6498_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l25014_fba2bc6498_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620(state, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_39, value_40)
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

_linked_fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d = False
def fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d(state, local_t2p_l25144_1a71753332_0, local_t2p_l25145_db28d9ed9f_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d"
    global _linked_fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d, unit_767dd32693a4, unit_8be6cf453c95, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d = True
    with state._heap.frame(state, (local_t2p_l25144_1a71753332_0, local_t2p_l25145_db28d9ed9f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("r")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l25146_d5c2a7e5ac_6 = value_6
                _roots.scopes[-1].append(local_t2p_l25146_d5c2a7e5ac_6)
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
                value_8 = local_t2p_l25146_d5c2a7e5ac_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = value_10 != ""
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: native box channel unavailable")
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l25147_36bac61d58_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l25147_36bac61d58_14)
                            value_17 = value_16
                        raise _Return(value_17)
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
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l25146_d5c2a7e5ac_6
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[9].get() if value_19._addressed & (1 << 9) else value_19._fields[9])
                        value_21 = local_t2p_l25146_d5c2a7e5ac_6
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[10].get() if value_22._addressed & (1 << 10) else value_22._fields[10])
                        value_24 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_20, value_23)
                        local_t2p_l25148_b59d765755_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l25148_b59d765755_24)
                    value_27 = value_26
                local_t2p_l25149_cb62fdd6c8_27 = value_27
                _roots.scopes[-1].append(local_t2p_l25149_cb62fdd6c8_27)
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
                value_29 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = local_t2p_l25144_1a71753332_0.get()
                                    local_t2p_l25150_5844847e58_31 = value_31
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = local_t2p_l25150_5844847e58_31
                                value_34 = value_33 == 0.0
                                if value_34:
                                    value_35 = "0"
                                else:
                                    value_36 = local_t2p_l25150_5844847e58_31
                                    value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                    value_35 = value_37
                                value_38 = _roots.keep(value_35)
                            value_39 = "T2_BROWSER_BOX " + value_38
                            value_40 = value_39 + " "
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = local_t2p_l25145_db28d9ed9f_1.get()
                                    local_t2p_l25151_4a591e7552_41 = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = local_t2p_l25151_4a591e7552_41
                                value_44 = value_43 == 0.0
                                if value_44:
                                    value_45 = "0"
                                else:
                                    value_46 = local_t2p_l25151_4a591e7552_41
                                    value_47 = _roots.keep(_t2p_float_text(value_46, 64, "Decimal"))
                                    value_45 = value_47
                                value_48 = _roots.keep(value_45)
                            value_49 = value_40 + value_48
                            value_50 = _roots.keep(value_49)
                            sys.stdout.write(" ".join([value_50]) + "\n")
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
                            value_51 = local_t2p_l25149_cb62fdd6c8_27
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(64.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            raise _Return(value_54)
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
                    except _Thrown as value_30:
                        raise
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l25149_cb62fdd6c8_27
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_56)
                                _stmt_stack[-1].append(value_57)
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
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e(state, local_t2p_l25267_47214f2229_0, local_t2p_l25268_90167c92e9_1) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e = True
    with state._heap.frame(state, (local_t2p_l25267_47214f2229_0, local_t2p_l25268_90167c92e9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l25269_4e363cb043_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l25269_4e363cb043_2
                            value_5 = local_t2p_l25267_47214f2229_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l25267_47214f2229_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l25269_4e363cb043_2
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
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l25268_90167c92e9_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_21, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l25267_47214f2229_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = local_t2p_l25269_4e363cb043_2
                                        value_29 = value_28
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_30 >= len(value_27.cells):
                                            raise PortableFault(1, None)
                                        value_31 = value_27.cells[value_30].get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        return value_33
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
                                value_34 = local_t2p_l25269_4e363cb043_2
                                value_35 = value_34 + 1.0
                                local_t2p_l25269_4e363cb043_2 = value_35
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
                value_36 = _Cell("t2p: main window handle is not owned by this replay")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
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
            try:
                return True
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260(state, local_t2p_l25287_e92ea02112_0, local_t2p_l25288_493bc5b629_1, local_t2p_l25289_c363d87b14_2, local_t2p_l25290_129f776447_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260:
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260 = True
    with state._heap.frame(state, (local_t2p_l25287_e92ea02112_0, local_t2p_l25288_493bc5b629_1, local_t2p_l25289_c363d87b14_2, local_t2p_l25290_129f776447_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25288_493bc5b629_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l25289_c363d87b14_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l25287_e92ea02112_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = 0.0
                if math.isnan(value_11):
                    value_11 = 0
                elif math.isinf(value_11):
                    value_11 = ((1 << 64) - 1) if value_11 > 0 else 0
                else:
                    value_11 = int(value_11)
                value_12 = int(value_11) & ((1 << 64) - 1)
                if value_12 < 0 or value_12 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_13 = value_10.cells[value_12].get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l25290_129f776447_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, value_6, value_8, value_16, value_18)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f(state, local_t2p_l25324_df319c6484_0, local_t2p_l25325_f4a4728fde_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f, unit_8971d3305883
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f = True
    with state._heap.frame(state, (local_t2p_l25324_df319c6484_0, local_t2p_l25325_f4a4728fde_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l25325_f4a4728fde_1.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = (value_6._fields[15].get() if value_6._addressed & (1 << 15) else value_6._fields[15])
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_4 = value_8
                except PortableFault as value_9:
                    value_3 = value_9
                    value_4 = None
                def value_10():
                    def invoke():
                        return unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_afa29a5a9c(state)
                    def clone():
                        return value_10()
                    return _Function(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_afa29a5a9c, invoke, clone, state._function_code(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_afa29a5a9c), (state, ))
                value_11 = _roots.keep(value_10())
                if value_3 is not None:
                    raise value_3
                value_4._cell(0).value = value_11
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
                value_12 = local_t2p_l25324_df319c6484_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.invoke()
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
