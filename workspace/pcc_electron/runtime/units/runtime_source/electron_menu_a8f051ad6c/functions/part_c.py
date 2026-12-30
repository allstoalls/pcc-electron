# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = False
def fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489, unit_51fda80c043a, unit_6d494b0c8e2e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l27_bbe1d21ecf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_6)
                if value_7:
                    value_9 = local_t2p_l26_3953cfda15_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l27_bbe1d21ecf_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_12, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("label")
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_8 = value_18
                else:
                    value_19 = _Cell("")
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_19)
                    _stmt_stack[-1].append(value_20)
                    value_8 = value_20
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = False
def fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710"
    global _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_6)
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[10].get() if value_12._addressed & (1 << 10) else value_12._fields[10])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("registerAccelerator")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = value_20.tag
                value_22 = value_21 == 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[10].get() if value_26._addressed & (1 << 10) else value_26._fields[10])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("registerAccelerator")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = False
def fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_item_9053____e46407f470"
    global _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470, unit_0b1c3bff8510, unit_232313f05355, unit_2d0000460530, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_4d89f1d7a209, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_7d7329cf44ae, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l63_db453540ac_6 = value_6
                _roots.scopes[-1].append(local_t2p_l63_db453540ac_6)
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
                while True:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l63_db453540ac_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_9)
                        value_11 = value_10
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
                    if not value_11:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l63_db453540ac_6
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l64_adcd6ff785_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_14)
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
                                value_16 = local_t2p_l61_2f58a2b6a6_1.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l64_adcd6ff785_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_19)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_17, value_21)
                                value_23 = not (value_22)
                                if value_23:
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = local_t2p_l61_2f58a2b6a6_1.get()
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l64_adcd6ff785_14
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = local_t2p_l62_b3013a9588_2.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l64_adcd6ff785_14
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_29, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244(state, value_25, value_27, value_33)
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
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
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("role")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = value_38.tag
                value_40 = value_39 == 4
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l61_2f58a2b6a6_1.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell("role")
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe(state)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_46, value_48)
                    value_41 = value_49
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("role")
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("role")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("toLowerCase")
                        _stmt_stack[-1].append(value_58)
                        def value_59():
                            def invoke():
                                return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state)
                            def clone():
                                return value_59()
                            return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6), (state, ))
                        value_60 = _roots.keep(value_59())
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_57, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_51, value_52, value_63)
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
                value_65 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("submenu")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l65_f9c133897b_68 = value_68
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_68)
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
                value_70 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("submenu")
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l65_f9c133897b_68
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    value_77 = local_t2p_l65_f9c133897b_68
                    value_76 = value_77
                else:
                    value_78 = local_t2p_l60_9f8a8b22eb_0.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l61_2f58a2b6a6_1.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell("role")
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, value_79, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_76 = value_85
                value_86 = _Cell(value_76)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_71, value_72, value_86)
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
                value_88 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("submenu")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_92)
                value_94 = not (value_93)
                value_95 = value_94
                if value_94:
                    value_96 = local_t2p_l61_2f58a2b6a6_1.get()
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell("submenu")
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = _Cell("constructor")
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l60_9f8a8b22eb_0.get()
                    _stmt_stack[-1].append(value_104)
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104.get()
                    _stmt_stack[-1].append(value_105)
                    value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                    _stmt_stack[-1].append(value_106)
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_103, value_107)
                    value_109 = not (value_108)
                    value_95 = value_109
                if value_95:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("submenu")
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l60_9f8a8b22eb_0.get()
                        _stmt_stack[-1].append(value_113)
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("buildFromTemplate")
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        def value_120(capture0):
                            def invoke():
                                return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb(state, capture0)
                            def clone():
                                value_121 = capture0.get()
                                value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                value_123 = _Cell(value_122)
                                return value_120(value_123)
                            return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb), (state, capture0,))
                        value_124 = _roots.keep(value_120(value_119))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_116, value_117, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_111, value_112, value_127)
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
                value_129 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("type")
                _stmt_stack[-1].append(value_131)
                value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_133)
                value_135 = value_134
                if value_134:
                    value_136 = local_t2p_l61_2f58a2b6a6_1.get()
                    _stmt_stack[-1].append(value_136)
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = _Cell("submenu")
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_140)
                    value_142 = not (value_141)
                    value_135 = value_142
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("type")
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("submenu")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_144, value_145, value_148)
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
                value_150 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("type")
                _stmt_stack[-1].append(value_152)
                value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("submenu")
                _stmt_stack[-1].append(value_155)
                value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_154, value_157)
                value_159 = value_158
                if value_158:
                    value_160 = local_t2p_l61_2f58a2b6a6_1.get()
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = _Cell("submenu")
                    _stmt_stack[-1].append(value_162)
                    value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_161, value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_164)
                    value_166 = value_165
                    if not value_165:
                        value_167 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("submenu")
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_168, value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell("constructor")
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_171, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = local_t2p_l60_9f8a8b22eb_0.get()
                        _stmt_stack[-1].append(value_175)
                        if value_175 is None:
                            raise PortableFault(1, None)
                        value_176 = value_175.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_174, value_178)
                        value_180 = not (value_179)
                        value_166 = value_180
                    value_159 = value_166
                if value_159:
                    _stmt_stack.append([])
                    try:
                        value_181 = _Cell("Invalid submenu")
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        _roots.operands[0].append(value_182)
                        return value_182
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
                value_183 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                def value_190(capture0, capture1):
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, capture0, capture1)
                    def clone():
                        value_191 = capture0.get()
                        value_192 = _Cell(value_191)
                        value_193 = capture1.get()
                        value_194 = _storage._copy_e18b50ad06c684(value_193, True)
                        value_195 = _Cell(value_194)
                        return value_190(value_192, value_195)
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b), (state, capture0, capture1,))
                value_196 = _roots.keep(value_190(value_187, value_189))
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_184, value_185, value_197)
                _stmt_stack[-1].append(value_198)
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
                value_199 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_201)
                def value_202():
                    def invoke():
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state)
                    def clone():
                        return value_202()
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08), (state, ))
                value_203 = _roots.keep(value_202())
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_200, value_201, value_204)
                _stmt_stack[-1].append(value_205)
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
                value_206 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                def value_213(capture0, capture1):
                    def invoke():
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, capture0, capture1)
                    def clone():
                        value_214 = capture0.get()
                        value_215 = _Cell(value_214)
                        value_216 = capture1.get()
                        value_217 = _storage._copy_e18b50ad06c684(value_216, True)
                        value_218 = _Cell(value_217)
                        return value_213(value_215, value_218)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70), (state, capture0, capture1,))
                value_219 = _roots.keep(value_213(value_210, value_212))
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_207, value_208, value_220)
                _stmt_stack[-1].append(value_221)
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
                value_222 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_224)
                def value_225():
                    def invoke():
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd(state)
                    def clone():
                        return value_225()
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd), (state, ))
                value_226 = _roots.keep(value_225())
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_223, value_224, value_227)
                _stmt_stack[-1].append(value_228)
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
                value_229 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_231)
                def value_232():
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state)
                    def clone():
                        return value_232()
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da), (state, ))
                value_233 = _roots.keep(value_232())
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_230, value_231, value_234)
                _stmt_stack[-1].append(value_235)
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
                value_236 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_238)
                value_239 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                def value_243(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, capture0, capture1)
                    def clone():
                        value_244 = capture0.get()
                        value_245 = _Cell(value_244)
                        value_246 = capture1.get()
                        value_247 = _storage._copy_e18b50ad06c684(value_246, True)
                        value_248 = _Cell(value_247)
                        return value_243(value_245, value_248)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4), (state, capture0, capture1,))
                value_249 = _roots.keep(value_243(value_240, value_242))
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_237, value_238, value_250)
                _stmt_stack[-1].append(value_251)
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
                        value_252 = _Cell("accessibilityLabel")
                        value_253 = _Cell("sublabel")
                        value_254 = _Cell("toolTip")
                        value_255 = _Vector([value_252, value_253, value_254], 3)
                        local_t2p_l66_5e235f308e_255 = _roots.bind(_Cell(value_255))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_257 = _roots.keep(local_t2p_l66_5e235f308e_255)
                    value_258 = value_257
                local_t2p_l67_c324e1f797_258 = value_258
                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_258)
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
                try:
                    local_t2p_l68_7c1e8a52bd_259 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_261 = local_t2p_l68_7c1e8a52bd_259
                            value_262 = local_t2p_l67_c324e1f797_258
                            if value_262 is None:
                                raise PortableFault(1, None)
                            value_263 = value_262.get()
                            value_264 = len(value_263.cells)
                            value_265 = int(value_264) & ((1 << 64) - 1)
                            value_266 = float(value_265)
                            value_267 = value_261 < value_266
                            value_268 = value_267
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_268:
                            break
                        try:
                            try:
                                value_269 = local_t2p_l67_c324e1f797_258
                                if value_269 is None:
                                    raise PortableFault(1, None)
                                value_270 = value_269.get()
                                value_271 = local_t2p_l68_7c1e8a52bd_259
                                value_272 = value_271
                                if math.isnan(value_272):
                                    value_272 = 0
                                elif math.isinf(value_272):
                                    value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                                else:
                                    value_272 = int(value_272)
                                value_273 = int(value_272) & ((1 << 64) - 1)
                                if value_273 < 0 or value_273 >= len(value_270.cells):
                                    raise PortableFault(1, None)
                                value_274 = value_270.cells[value_273].get()
                                local_t2p_l69_b7c6e616fa_274 = value_274
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_276 = local_t2p_l61_2f58a2b6a6_1.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell("overrideProperty")
                                _stmt_stack[-1].append(value_278)
                                value_279 = local_t2p_l69_b7c6e616fa_274
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                def value_281(capture0):
                                    def invoke():
                                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97(state, capture0)
                                    def clone():
                                        value_282 = capture0.get()
                                        value_283 = _Cell(value_282)
                                        return value_281(value_283)
                                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97), (state, capture0,))
                                value_284 = _roots.keep(value_281(value_280))
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_277, value_278, value_285)
                                _stmt_stack[-1].append(value_286)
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
                                value_287 = local_t2p_l68_7c1e8a52bd_259
                                value_288 = value_287 + 1.0
                                local_t2p_l68_7c1e8a52bd_259 = value_288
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
                value_289 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_291)
                def value_292():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4(state)
                    def clone():
                        return value_292()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4), (state, ))
                value_293 = _roots.keep(value_292())
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_290, value_291, value_294)
                _stmt_stack[-1].append(value_295)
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
                value_296 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_298)
                def value_299():
                    def invoke():
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state)
                    def clone():
                        return value_299()
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1), (state, ))
                value_300 = _roots.keep(value_299())
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_297, value_298, value_301)
                _stmt_stack[-1].append(value_302)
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
                value_303 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_305)
                def value_306():
                    def invoke():
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f(state)
                    def clone():
                        return value_306()
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f), (state, ))
                value_307 = _roots.keep(value_306())
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_304, value_305, value_308)
                _stmt_stack[-1].append(value_309)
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
                value_310 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_312)
                def value_313():
                    def invoke():
                        return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd(state)
                    def clone():
                        return value_313()
                    return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd), (state, ))
                value_314 = _roots.keep(value_313())
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_311, value_312, value_315)
                _stmt_stack[-1].append(value_316)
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
                value_317 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_319)
                value_320 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_320)
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                def value_324(capture0, capture1):
                    def invoke():
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, capture0, capture1)
                    def clone():
                        value_325 = capture0.get()
                        value_326 = _Cell(value_325)
                        value_327 = capture1.get()
                        value_328 = _storage._copy_e18b50ad06c684(value_327, True)
                        value_329 = _Cell(value_328)
                        return value_324(value_326, value_329)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1), (state, capture0, capture1,))
                value_330 = _roots.keep(value_324(value_321, value_323))
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_318, value_319, value_331)
                _stmt_stack[-1].append(value_332)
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
                value_333 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell("badge")
                _stmt_stack[-1].append(value_335)
                value_336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_334, value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_337)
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
                value_339 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = _Cell("badge")
                _stmt_stack[-1].append(value_341)
                value_342 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_340, value_341)
                _stmt_stack[-1].append(value_342)
                local_t2p_l70_df915044d4_342 = _roots.bind(_Cell(value_342))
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
                value_344 = local_t2p_l70_df915044d4_342.get()
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_345)
                if value_346:
                    _stmt_stack.append([])
                    try:
                        value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_347)
                        local_t2p_l70_df915044d4_342.value = value_347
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
                value_348 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell("badge")
                _stmt_stack[-1].append(value_350)
                with _roots.heap.scope_context:
                    try:
                        value_351 = _Cell("get")
                        value_352 = _Cell("set")
                        value_353 = _Cell("enumerable")
                        value_354 = _Vector([value_351, value_352, value_353], 3)
                        local_t2p_l71_410ee583b3_354 = _roots.bind(_Cell(value_354))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_356 = _roots.keep(local_t2p_l71_410ee583b3_354)
                    value_357 = value_356
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_359 = _Cell("get")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(0.0)
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell("()=>t")
                        _stmt_stack[-1].append(value_361)
                        value_362 = _roots.keep(local_t2p_l70_df915044d4_342)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        def value_364(capture0):
                            def invoke(argument1, argument2):
                                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_365 = capture0.get()
                                value_366 = _Cell(value_365)
                                return value_364(value_366)
                            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816), (state, capture0,))
                        value_367 = _roots.keep(value_364(value_363))
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_359, value_360, value_361, value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("set")
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(1.0)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell("e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}}")
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = _roots.keep(local_t2p_l70_df915044d4_342)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        def value_378(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_379 = capture0.get()
                                value_380 = _storage._copy_e18b50ad06c684(value_379, True)
                                value_381 = _Cell(value_380)
                                value_382 = capture1.get()
                                value_383 = _Cell(value_382)
                                return value_378(value_381, value_383)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073), (state, capture0, capture1,))
                        value_384 = _roots.keep(value_378(value_375, value_377))
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_371, value_372, value_373, value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(True)
                        _stmt_stack[-1].append(value_388)
                        value_389 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _roots.keep(_Vector([value_370, value_387, value_390], 3))
                        local_t2p_l72_8a8b358134_391 = _roots.bind(_Cell(value_391))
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
                    value_393 = _roots.keep(local_t2p_l72_8a8b358134_391)
                    value_394 = value_393
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_358, value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_349, value_350, value_397)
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
                value_399 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_399)
                if value_399 is None:
                    raise PortableFault(1, None)
                value_400 = value_399.get()
                _stmt_stack[-1].append(value_400)
                value_401 = (value_400._fields[2].get() if value_400._addressed & (1 << 2) else value_400._fields[2])
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell("types")
                _stmt_stack[-1].append(value_403)
                value_404 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_402, value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell("includes")
                _stmt_stack[-1].append(value_406)
                value_407 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                def value_409(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, capture0)
                    def clone():
                        value_410 = capture0.get()
                        value_411 = _storage._copy_e18b50ad06c684(value_410, True)
                        value_412 = _Cell(value_411)
                        return value_409(value_412)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d), (state, capture0,))
                value_413 = _roots.keep(value_409(value_408))
                value_414 = _Cell(value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_405, value_406, value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_416)
                value_418 = not (value_417)
                if value_418:
                    _stmt_stack.append([])
                    try:
                        value_419 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell("type")
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_420, value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_423)
                        value_425 = "Unknown menu item type: " + value_424
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_426)
                        _stmt_stack[-1].append(value_427)
                        _roots.operands[0].append(value_427)
                        return value_427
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
                value_428 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_430)
                value_431 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                def value_433(capture0):
                    def invoke():
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, capture0)
                    def clone():
                        value_434 = capture0.get()
                        value_435 = _Cell(value_434)
                        return value_433(value_435)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18), (state, capture0,))
                value_436 = _roots.keep(value_433(value_432))
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_429, value_430, value_437)
                _stmt_stack[-1].append(value_438)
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
                value_439 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell("userAccelerator")
                _stmt_stack[-1].append(value_441)
                with _roots.heap.scope_context:
                    try:
                        value_442 = _Cell("get")
                        value_443 = _Cell("enumerable")
                        value_444 = _Vector([value_442, value_443], 2)
                        local_t2p_l73_0c46b7f83c_444 = _roots.bind(_Cell(value_444))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_446 = _roots.keep(local_t2p_l73_0c46b7f83c_444)
                    value_447 = value_446
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_449 = _Cell("get")
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(0.0)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell("()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null")
                        _stmt_stack[-1].append(value_451)
                        value_452 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        def value_454(capture0):
                            def invoke(argument1, argument2):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_455 = capture0.get()
                                value_456 = _storage._copy_e18b50ad06c684(value_455, True)
                                value_457 = _Cell(value_456)
                                return value_454(value_457)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034), (state, capture0,))
                        value_458 = _roots.keep(value_454(value_453))
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_449, value_450, value_451, value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(True)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = _roots.keep(_Vector([value_461, value_464], 2))
                        local_t2p_l74_dfd2936577_465 = _roots.bind(_Cell(value_465))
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
                    value_467 = _roots.keep(local_t2p_l74_dfd2936577_465)
                    value_468 = value_467
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_448, value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                value_472 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_440, value_441, value_471)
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
                value_473 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_473)
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = _Cell("click")
                _stmt_stack[-1].append(value_475)
                value_476 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_474, value_475)
                _stmt_stack[-1].append(value_476)
                local_t2p_l75_8904cfc5f1_476 = value_476
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_476)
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
                value_478 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell("click")
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell("")
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell(3.0)
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell("(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}")
                _stmt_stack[-1].append(value_483)
                value_484 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell(value_486)
                _stmt_stack[-1].append(value_487)
                value_488 = local_t2p_l75_8904cfc5f1_476
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                def value_490(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_491 = capture0.get()
                        value_492 = _Cell(value_491)
                        value_493 = capture1.get()
                        value_494 = _storage._copy_e18b50ad06c684(value_493, True)
                        value_495 = _Cell(value_494)
                        value_496 = capture2.get()
                        value_497 = _storage._copy_e18b50ad06c684(value_496, True)
                        value_498 = _Cell(value_497)
                        return value_490(value_492, value_495, value_498)
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005), (state, capture0, capture1, capture2,))
                value_499 = _roots.keep(value_490(value_485, value_487, value_489))
                value_500 = _Cell(value_499)
                _stmt_stack[-1].append(value_500)
                value_501 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_481, value_482, value_483, value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_479, value_480, value_502)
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
                value_504 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_504)
                _roots.operands[0].append(value_504)
                return value_504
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

_linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = False
def fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b"
    global _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_628c875e6a60, unit_6d494b0c8e2e, unit_76da72ea933b, unit_7d7329cf44ae, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_bc6881a8b4aa, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_6, value_8)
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
                value_10 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Invalid template for Menu: Menu template must be an array")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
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
                value_16 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_20)
                local_t2p_l97_710aa6b62f_21 = value_21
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l98_fb80d8a83a_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l98_fb80d8a83a_22
                            value_25 = local_t2p_l97_710aa6b62f_21
                            value_26 = value_24 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l96_15cb31a92e_1.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l98_fb80d8a83a_22
                                        local_t2p_l99_92f082e013_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l99_92f082e013_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l99_92f082e013_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_29, value_39)
                                if value_40:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_41 = local_t2p_l96_15cb31a92e_1.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = local_t2p_l98_fb80d8a83a_22
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_42, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            local_t2p_l100_b145b592de_45 = value_45
                                            _roots.scopes[-1].append(local_t2p_l100_b145b592de_45)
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
                                        with _roots.heap.statement_context:
                                            value_47 = local_t2p_l100_b145b592de_45
                                            value_48 = value_47.tag
                                            value_49 = value_48 != 7
                                            value_50 = value_49
                                            if not value_49:
                                                value_51 = local_t2p_l100_b145b592de_45
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_52)
                                                value_54 = value_53 != "object"
                                                value_50 = value_54
                                            value_55 = value_50
                                            if not value_50:
                                                value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(value_56)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell("hasOwn")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l100_b145b592de_45
                                                value_60 = _Cell(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                def value_61(capture0):
                                                    def invoke():
                                                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, capture0)
                                                    def clone():
                                                        value_62 = capture0.get()
                                                        value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                                        value_64 = _Cell(value_63)
                                                        return value_61(value_64)
                                                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd), (state, capture0,))
                                                value_65 = _roots.keep(value_61(value_60))
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_57, value_58, value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                                                value_70 = not (value_69)
                                                value_71 = value_70
                                                if value_70:
                                                    value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell("hasOwn")
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = local_t2p_l100_b145b592de_45
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    def value_77(capture0):
                                                        def invoke():
                                                            return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, capture0)
                                                        def clone():
                                                            value_78 = capture0.get()
                                                            value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                                                            value_80 = _Cell(value_79)
                                                            return value_77(value_80)
                                                        return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966), (state, capture0,))
                                                    value_81 = _roots.keep(value_77(value_76))
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_73, value_74, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                                                    value_86 = not (value_85)
                                                    value_71 = value_86
                                                value_87 = value_71
                                                if value_71:
                                                    value_88 = local_t2p_l100_b145b592de_45
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _Cell("type")
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _Cell("separator")
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _Cell(value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_95)
                                                    value_97 = not (value_96)
                                                    value_87 = value_97
                                                value_55 = value_87
                                            if value_55:
                                                def value_98():
                                                    nonlocal local_t2p_l97_710aa6b62f_21, local_t2p_l98_fb80d8a83a_22
                                                    with _roots.heap.statement_context:
                                                        value_99 = _Cell("Invalid template for MenuItem: must have at least one of label, role or type")
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        _roots.operands[0].append(value_100)
                                                        return (value_100,)
                                                _forwarded = value_98()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_101 = local_t2p_l98_fb80d8a83a_22
                                value_102 = value_101 + 1.0
                                local_t2p_l98_fb80d8a83a_22 = value_102
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_103)
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103.get()
                _stmt_stack[-1].append(value_104)
                value_105 = (value_104._fields[11].get() if value_104._addressed & (1 << 11) else value_104._fields[11])
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = (value_108._fields[11].get() if value_108._addressed & (1 << 11) else value_108._fields[11])
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_110, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, value_106, value_114)
                _stmt_stack[-1].append(value_115)
                local_t2p_l101_11840e347f_115 = value_115
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_115)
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
                value_117 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_117)
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = _Vector([], 0)
                        local_t2p_l102_cfdbf1cea5_121 = _roots.bind(_Cell(value_121))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = _roots.keep(local_t2p_l102_cfdbf1cea5_121)
                    value_124 = value_123
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_120, value_125)
                _stmt_stack[-1].append(value_126)
                local_t2p_l103_c6600a5705_126 = value_126
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_126)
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
                value_128 = local_t2p_l101_11840e347f_115
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l103_c6600a5705_126
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                def value_134(capture0, capture1):
                    def invoke(argument2):
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_135 = capture0.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture1.get()
                        value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                        value_139 = _Cell(value_138)
                        return value_134(value_136, value_139)
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4), (state, capture0, capture1,))
                value_140 = _roots.keep(value_134(value_131, value_133))
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_129, value_141)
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
                value_143 = local_t2p_l103_c6600a5705_126
                _roots.operands[0].append(value_143)
                return value_143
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

_linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = False
def fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b"
    global _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b, unit_628c875e6a60, unit_7d7329cf44ae, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: Electron Menu owner has retired")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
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
                value_9 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_14)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_15 = value_13.invoke(value_14)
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
                value_16 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l121_e79894b9e9_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l122_6062ad4e09_1.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22.tag != 7:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        _stmt_stack[-1].append(value_23)
                        if not isinstance(value_21, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_21.check(state._heap, value_23, 1, "t2p: invalid weak-table handle")
                        value_21.set_entry(value_23, True)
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
                value_24 = local_t2p_l122_6062ad4e09_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("_init")
                _stmt_stack[-1].append(value_26)
                def value_27():
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589(state)
                    def clone():
                        return value_27()
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589), (state, ))
                value_28 = _roots.keep(value_27())
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_25, value_26, value_29)
                _stmt_stack[-1].append(value_30)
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
                value_31 = local_t2p_l122_6062ad4e09_1.get()
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, unit_628c875e6a60, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(1.0)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell("e=>null!=e")
                        _stmt_stack[-1].append(value_3)
                        def value_4():
                            def invoke(argument0, argument1):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_4()
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634), (state, ))
                        value_5 = _roots.keep(value_4())
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_1, value_2, value_3, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l207_f203ca8f52_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l207_f203ca8f52_9)
                    value_12 = value_11
                _roots.operands[0].append(value_12)
                return value_12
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14(state, local_t2p_l220_e44eb8cb0e_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14"
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l220_e44eb8cb0e_0.get()
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l221_d6c300ab65_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l221_d6c300ab65_5)
                    value_8 = value_7
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, unit_51fda80c043a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("label")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l236_fe30b3e5b5_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l237_c486ecb3d7_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("role")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, value_7, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_5, value_14], 2))
                        local_t2p_l238_82cc8a8f4f_15 = _roots.bind(_Cell(value_15))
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
                    value_17 = _roots.keep(local_t2p_l238_82cc8a8f4f_15)
                    value_18 = value_17
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, local_t2p_l251_ee109d0e5e_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = True
    with state._heap.frame(state, (local_t2p_l251_ee109d0e5e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l251_ee109d0e5e_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("commandId")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_6], 1))
                        local_t2p_l252_8ef0626be3_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l252_8ef0626be3_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, local_t2p_l262_1a84a42345_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = True
    with state._heap.frame(state, (local_t2p_l262_1a84a42345_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l262_1a84a42345_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("type")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_6], 1))
                        local_t2p_l263_8a9df07565_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l263_8a9df07565_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, local_t2p_l307_165bfd6498_3, local_t2p_l308_3e54626ab3_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_978244ecfe9e, unit_ac73ed8aef22, unit_bc6881a8b4aa
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = True
    with state._heap.frame(state, (local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, local_t2p_l307_165bfd6498_3, local_t2p_l308_3e54626ab3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l305_b60955803d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("groupsMap")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l306_e215249c92_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("groupId")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l304_f7bf752b09_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l306_e215249c92_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        return value_22(value_24, value_27)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73), (state, capture0, capture1,))
                value_28 = _roots.keep(value_22(value_19, value_21))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_17, value_29)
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
                value_31 = local_t2p_l304_f7bf752b09_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[8].get() if value_32._addressed & (1 << 8) else value_32._fields[8])
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("set")
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l306_e215249c92_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, capture0)
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                        value_41 = _Cell(value_40)
                        return value_38(value_41)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705), (state, capture0,))
                value_42 = _roots.keep(value_38(value_37))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_34, value_35, value_43)
                _stmt_stack[-1].append(value_44)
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
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, local_t2p_l423_fc274b76e1_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = True
    with state._heap.frame(state, (local_t2p_l423_fc274b76e1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l423_fc274b76e1_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("groupsMap")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_6], 1))
                        local_t2p_l424_7b20a309d4_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l424_7b20a309d4_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = True
    with state._heap.frame(state, (local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l447_55e12650b7_0.get()
                        _stmt_stack[-1].append(value_3)
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l448_5962b1b3fa_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(0.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_12 = value_7.invoke(value_11)
                        if value_12:
                            value_14 = local_t2p_l448_5962b1b3fa_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("id")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_13 = value_20
                        else:
                            value_21 = -(1.0)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_13 = value_23
                        value_24 = _Cell(value_13)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l449_a4336b834a_25 = _roots.bind(_Cell(value_25))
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
                    value_27 = _roots.keep(local_t2p_l449_a4336b834a_25)
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l485_5c45851d91_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l485_5c45851d91_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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
