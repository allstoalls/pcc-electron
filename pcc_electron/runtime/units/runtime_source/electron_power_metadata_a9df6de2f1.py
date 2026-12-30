# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = False
def fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state):
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5"
    global _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5, unit_108d347dfa37
    if not _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_108d347dfa37
        _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
                                local_t2p_l23689_0c8d83146f_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l23689_0c8d83146f_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("powerBootstrap", 34.0, "", 0.0, "()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))}", False)
                                local_t2p_l23690_4e6368bb12_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l23690_4e6368bb12_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.constructor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
                                local_t2p_l23691_7a85141b72_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l23691_7a85141b72_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleState", 1.0, "getSystemIdleState", 1.0, "getSystemIdleState(e){return s(e)}", False)
                                local_t2p_l23692_bb53c06441_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l23692_bb53c06441_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getCurrentThermalState", 2.0, "getCurrentThermalState", 0.0, "getCurrentThermalState(){return a()}", False)
                                local_t2p_l23693_ef1897f92e_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l23693_ef1897f92e_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleTime", 3.0, "getSystemIdleTime", 0.0, "getSystemIdleTime(){return i()}", False)
                                local_t2p_l23694_1b7a725746_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l23694_1b7a725746_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.isOnBatteryPower", 4.0, "isOnBatteryPower", 0.0, "isOnBatteryPower(){return c()}", False)
                                local_t2p_l23695_1a9b19a51c_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l23695_1a9b19a51c_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.onBatteryPower.get", 5.0, "get onBatteryPower", 0.0, "get onBatteryPower(){return this.isOnBatteryPower()}", False)
                                local_t2p_l23696_d14184ee2c_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l23696_d14184ee2c_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8))
                        local_t2p_l23697_edb817bf74_41 = _roots.bind(_Cell(value_41))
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
                    value_43 = _roots.keep(local_t2p_l23697_edb817bf74_41)
                    value_44 = value_43
                _roots.operands[0].append(value_44)
                return value_44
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

_linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565 = False
def fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state):
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565"
    global _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, unit_108d347dfa37
    if not _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_108d347dfa37
        _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "length", False, False, True, False, False)
                                local_t2p_l23698_480154eb1e_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l23698_480154eb1e_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "name", False, False, True, False, False)
                                local_t2p_l23699_a717852cf4_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l23699_a717852cf4_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "prototype", False, False, False, False, False)
                                local_t2p_l23700_7e6aff9148_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l23700_7e6aff9148_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "constructor", False, False, True, True, False)
                                local_t2p_l23701_6a2207547c_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l23701_6a2207547c_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleState", False, False, True, True, False)
                                local_t2p_l23702_22f6711c6b_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l23702_22f6711c6b_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getCurrentThermalState", False, False, True, True, False)
                                local_t2p_l23703_1fbd621b74_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l23703_1fbd621b74_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleTime", False, False, True, True, False)
                                local_t2p_l23704_0c230bb3d8_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l23704_0c230bb3d8_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "isOnBatteryPower", False, False, True, True, False)
                                local_t2p_l23705_b908cb4bb7_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l23705_b908cb4bb7_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "onBatteryPower", False, False, True, False, True)
                                local_t2p_l23706_a4b0b75674_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l23706_a4b0b75674_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45], 9))
                        local_t2p_l23707_c029625c00_46 = _roots.bind(_Cell(value_46))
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
                    value_48 = _roots.keep(local_t2p_l23707_c029625c00_46)
                    value_49 = value_48
                _roots.operands[0].append(value_49)
                return value_49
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

def fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
