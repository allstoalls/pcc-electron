# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = False
def fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state):
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5"
    global _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5, unit_108d347dfa37
    if not _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_108d347dfa37
        _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = True
    try:
        value_1 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("powerBootstrap", 34.0, "", 0.0, "()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))}", False)
        local_t2p_l1_135d58562b_6 = _Cell(value_6)
        value_8 = local_t2p_l1_135d58562b_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.constructor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleState", 1.0, "getSystemIdleState", 1.0, "getSystemIdleState(e){return s(e)}", False)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getCurrentThermalState", 2.0, "getCurrentThermalState", 0.0, "getCurrentThermalState(){return a()}", False)
        local_t2p_l4_683efe3e44_21 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleTime", 3.0, "getSystemIdleTime", 0.0, "getSystemIdleTime(){return i()}", False)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.isOnBatteryPower", 4.0, "isOnBatteryPower", 0.0, "isOnBatteryPower(){return c()}", False)
        local_t2p_l6_67104717c4_31 = _Cell(value_31)
        value_33 = local_t2p_l6_67104717c4_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.onBatteryPower.get", 5.0, "get onBatteryPower", 0.0, "get onBatteryPower(){return this.isOnBatteryPower()}", False)
        local_t2p_l7_cf2c831fd4_36 = _Cell(value_36)
        value_38 = local_t2p_l7_cf2c831fd4_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8)
        local_t2p_l8_73d7c64049_41 = _Cell(value_41)
        value_43 = local_t2p_l8_73d7c64049_41
        value_44 = value_43
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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
    try:
        value_1 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "length", False, False, True, False, False)
        local_t2p_l9_48b1474cb7_1 = _Cell(value_1)
        value_3 = local_t2p_l9_48b1474cb7_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "name", False, False, True, False, False)
        local_t2p_l10_bfb1783f2d_6 = _Cell(value_6)
        value_8 = local_t2p_l10_bfb1783f2d_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "prototype", False, False, False, False, False)
        local_t2p_l11_3de17e38ad_11 = _Cell(value_11)
        value_13 = local_t2p_l11_3de17e38ad_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "constructor", False, False, True, True, False)
        local_t2p_l12_ce5cecb714_16 = _Cell(value_16)
        value_18 = local_t2p_l12_ce5cecb714_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleState", False, False, True, True, False)
        local_t2p_l13_7c5e0b83ce_21 = _Cell(value_21)
        value_23 = local_t2p_l13_7c5e0b83ce_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getCurrentThermalState", False, False, True, True, False)
        local_t2p_l14_1e0578a88a_26 = _Cell(value_26)
        value_28 = local_t2p_l14_1e0578a88a_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleTime", False, False, True, True, False)
        local_t2p_l15_c11a0aeb31_31 = _Cell(value_31)
        value_33 = local_t2p_l15_c11a0aeb31_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "isOnBatteryPower", False, False, True, True, False)
        local_t2p_l16_0ee134e0ea_36 = _Cell(value_36)
        value_38 = local_t2p_l16_0ee134e0ea_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_108d347dfa37.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "onBatteryPower", False, False, True, False, True)
        local_t2p_l17_abcbcd630c_41 = _Cell(value_41)
        value_43 = local_t2p_l17_abcbcd630c_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45], 9)
        local_t2p_l18_8601e4b9fd_46 = _Cell(value_46)
        value_48 = local_t2p_l18_8601e4b9fd_46
        value_49 = value_48
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903"
    try:
        return None
    except _Return as returned:
        return returned.value
