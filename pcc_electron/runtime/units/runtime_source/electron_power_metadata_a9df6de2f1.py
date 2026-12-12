# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = False
def fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state):
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5"
    global _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5, unit_273e188b9448
    if not _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_273e188b9448
        _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
                                local_t2p_l12610_b776d0b171_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l12610_b776d0b171_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("powerBootstrap", 34.0, "", 0.0, "()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))}", False)
                                local_t2p_l12611_e11ceb6072_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l12611_e11ceb6072_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.constructor", 0.0, "PowerMonitor", 0.0, "class PowerMonitor extends o.EventEmitter{constructor(){super(),this.once(\"newListener\",()=>{l=n(),l.emit=this.emit.bind(this),\"linux\"===process.platform&&(l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0),this.on(\"newListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")+1>0)}),this.on(\"removeListener\",e=>{\"shutdown\"===e&&l.setListeningForShutdown(this.listenerCount(\"shutdown\")>0)}))})}getSystemIdleState(e){return s(e)}getCurrentThermalState(){return a()}getSystemIdleTime(){return i()}isOnBatteryPower(){return c()}get onBatteryPower(){return this.isOnBatteryPower()}}", True)
                                local_t2p_l12612_3b49f19bca_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l12612_3b49f19bca_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleState", 1.0, "getSystemIdleState", 1.0, "getSystemIdleState(e){return s(e)}", False)
                                local_t2p_l12613_bd4d681719_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l12613_bd4d681719_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getCurrentThermalState", 2.0, "getCurrentThermalState", 0.0, "getCurrentThermalState(){return a()}", False)
                                local_t2p_l12614_40d2818a5a_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l12614_40d2818a5a_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.getSystemIdleTime", 3.0, "getSystemIdleTime", 0.0, "getSystemIdleTime(){return i()}", False)
                                local_t2p_l12615_1050faa95e_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l12615_1050faa95e_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.isOnBatteryPower", 4.0, "isOnBatteryPower", 0.0, "isOnBatteryPower(){return c()}", False)
                                local_t2p_l12616_97b12b9314_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l12616_97b12b9314_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("PowerMonitor.prototype.onBatteryPower.get", 5.0, "get onBatteryPower", 0.0, "get onBatteryPower(){return this.isOnBatteryPower()}", False)
                                local_t2p_l12617_c5bf6393c0_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l12617_c5bf6393c0_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8))
                        local_t2p_l12618_9dcb4c79d9_41 = _roots.bind(_Cell(value_41))
                    value_43 = _roots.keep(local_t2p_l12618_9dcb4c79d9_41)
                    value_44 = _roots.keep(value_43)
                _roots.operands[0].append(value_44)
                return value_44
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565 = False
def fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state):
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565"
    global _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, unit_273e188b9448
    if not _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565:
        from pcc_node_runtime.runtime.units.runtime_source import node24_event_metadata_832ca79062 as unit_273e188b9448
        _linked_fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "length", False, False, True, False, False)
                                local_t2p_l12619_b9523fa5be_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l12619_b9523fa5be_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "name", False, False, True, False, False)
                                local_t2p_l12620_1d181484fa_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l12620_1d181484fa_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor", "prototype", False, False, False, False, False)
                                local_t2p_l12621_acb6c3a3da_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l12621_acb6c3a3da_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "constructor", False, False, True, True, False)
                                local_t2p_l12622_c504bef2ed_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l12622_c504bef2ed_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleState", False, False, True, True, False)
                                local_t2p_l12623_50a480dc2a_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l12623_50a480dc2a_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getCurrentThermalState", False, False, True, True, False)
                                local_t2p_l12624_dcc76e56f7_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l12624_dcc76e56f7_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "getSystemIdleTime", False, False, True, True, False)
                                local_t2p_l12625_0d5ea45e4b_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l12625_0d5ea45e4b_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "isOnBatteryPower", False, False, True, True, False)
                                local_t2p_l12626_9f8c1bdcc1_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l12626_9f8c1bdcc1_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_273e188b9448.Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("PowerMonitor.prototype", "onBatteryPower", False, False, True, False, True)
                                local_t2p_l12627_017cd2ce0d_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l12627_017cd2ce0d_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45], 9))
                        local_t2p_l12628_8c25d08ed5_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l12628_8c25d08ed5_46)
                    value_49 = _roots.keep(value_48)
                _roots.operands[0].append(value_49)
                return value_49
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_metadata_ts_t2p_in_2e4bea2903"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
