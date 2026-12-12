# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40 = False
def fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state):
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40"
    global _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSchemesAsPrivileged", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l11678_064fc88d21_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l11678_064fc88d21_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getStandardSchemes", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l11679_ef59a3ad49_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l11679_ef59a3ad49_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStringProtocol", 2.0, "registerStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStringProtocol(...e)", False)
                                local_t2p_l11680_3c167adaac_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l11680_3c167adaac_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerBufferProtocol", 3.0, "registerBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerBufferProtocol(...e)", False)
                                local_t2p_l11681_e239aaa589_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l11681_e239aaa589_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStreamProtocol", 4.0, "registerStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStreamProtocol(...e)", False)
                                local_t2p_l11682_36e6c58a0a_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l11682_36e6c58a0a_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerFileProtocol", 5.0, "registerFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerFileProtocol(...e)", False)
                                local_t2p_l11683_6000346399_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l11683_6000346399_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerHttpProtocol", 6.0, "registerHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerHttpProtocol(...e)", False)
                                local_t2p_l11684_e4161c2b5e_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l11684_e4161c2b5e_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerProtocol", 7.0, "registerProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerProtocol(...e)", False)
                                local_t2p_l11685_a4a226eb9c_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l11685_a4a226eb9c_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unregisterProtocol", 8.0, "unregisterProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.unregisterProtocol(...e)", False)
                                local_t2p_l11686_f77d597f57_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l11686_f77d597f57_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolRegistered", 9.0, "isProtocolRegistered", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolRegistered(...e)", False)
                                local_t2p_l11687_7cfafe4b65_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l11687_7cfafe4b65_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStringProtocol", 10.0, "interceptStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStringProtocol(...e)", False)
                                local_t2p_l11688_c8c6b9ca04_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l11688_c8c6b9ca04_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptBufferProtocol", 11.0, "interceptBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptBufferProtocol(...e)", False)
                                local_t2p_l11689_09eb6f57a5_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l11689_09eb6f57a5_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStreamProtocol", 12.0, "interceptStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStreamProtocol(...e)", False)
                                local_t2p_l11690_e45f23bfe7_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l11690_e45f23bfe7_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptFileProtocol", 13.0, "interceptFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptFileProtocol(...e)", False)
                                local_t2p_l11691_44f6b95c01_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l11691_44f6b95c01_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptHttpProtocol", 14.0, "interceptHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptHttpProtocol(...e)", False)
                                local_t2p_l11692_2e6aec3f81_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l11692_2e6aec3f81_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptProtocol", 15.0, "interceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptProtocol(...e)", False)
                                local_t2p_l11693_db7c973473_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l11693_db7c973473_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.uninterceptProtocol", 16.0, "uninterceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.uninterceptProtocol(...e)", False)
                                local_t2p_l11694_1d5a2e94a8_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l11694_1d5a2e94a8_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolIntercepted", 17.0, "isProtocolIntercepted", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolIntercepted(...e)", False)
                                local_t2p_l11695_44d10008b0_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l11695_44d10008b0_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.handle", 18.0, "handle", 0.0, "(...e)=>s.session.defaultSession.protocol.handle(...e)", False)
                                local_t2p_l11696_34d73dc7da_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l11696_34d73dc7da_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unhandle", 19.0, "unhandle", 0.0, "(...e)=>s.session.defaultSession.protocol.unhandle(...e)", False)
                                local_t2p_l11697_d6e6bdc6da_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l11697_d6e6bdc6da_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolHandled", 20.0, "isProtocolHandled", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolHandled(...e)", False)
                                local_t2p_l11698_7b299f96b1_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l11698_7b299f96b1_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSource", 21.0, "registerSource", 0.0, "(...e)=>s.session.defaultSession.protocol.registerSource(...e)", False)
                                local_t2p_l11699_4e609f36c9_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l11699_4e609f36c9_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getSource", 22.0, "getSource", 0.0, "(...e)=>s.session.defaultSession.protocol.getSource(...e)", False)
                                local_t2p_l11700_bda326b037_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l11700_bda326b037_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStringProtocol", 36.0, "registerStringProtocol", 0.0, "function registerStringProtocol() { [native code] }", False)
                                local_t2p_l11701_a28005bd88_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l11701_a28005bd88_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerBufferProtocol", 37.0, "registerBufferProtocol", 0.0, "function registerBufferProtocol() { [native code] }", False)
                                local_t2p_l11702_8f802ae770_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l11702_8f802ae770_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerFileProtocol", 38.0, "registerFileProtocol", 0.0, "function registerFileProtocol() { [native code] }", False)
                                local_t2p_l11703_5aea8ded15_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l11703_5aea8ded15_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerHttpProtocol", 39.0, "registerHttpProtocol", 0.0, "function registerHttpProtocol() { [native code] }", False)
                                local_t2p_l11704_f6fcf697de_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l11704_f6fcf697de_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStreamProtocol", 40.0, "registerStreamProtocol", 0.0, "function registerStreamProtocol() { [native code] }", False)
                                local_t2p_l11705_f0b19def8c_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l11705_f0b19def8c_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerProtocol", 41.0, "registerProtocol", 0.0, "function registerProtocol() { [native code] }", False)
                                local_t2p_l11706_826f227cfa_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l11706_826f227cfa_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterProtocol", 42.0, "unregisterProtocol", 0.0, "function unregisterProtocol() { [native code] }", False)
                                local_t2p_l11707_4c12ca2fb8_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l11707_4c12ca2fb8_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolRegistered", 43.0, "isProtocolRegistered", 0.0, "function isProtocolRegistered() { [native code] }", False)
                                local_t2p_l11708_9ab3cd194f_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l11708_9ab3cd194f_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolHandled", 44.0, "", 1.0, "function(e){return(isBuiltInScheme(e)?this.isProtocolIntercepted:this.isProtocolRegistered).call(this,e)||null!==this.getSource(e)}", True)
                                local_t2p_l11709_f064a7fe19_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l11709_f064a7fe19_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerSource", 45.0, "", 2.0, "function(e,t){return assertPlainData(t,\"source\"),p.call(this,e,t)}", True)
                                local_t2p_l11710_2dee60b51e_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l11710_2dee60b51e_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterSource", 46.0, "unregisterSource", 0.0, "function unregisterSource() { [native code] }", False)
                                local_t2p_l11711_0ba1c9f665_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l11711_0ba1c9f665_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.getSource", 47.0, "getSource", 0.0, "function getSource() { [native code] }", False)
                                local_t2p_l11712_89ae43fc1d_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l11712_89ae43fc1d_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStringProtocol", 48.0, "interceptStringProtocol", 0.0, "function interceptStringProtocol() { [native code] }", False)
                                local_t2p_l11713_7745095ed5_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l11713_7745095ed5_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptBufferProtocol", 49.0, "interceptBufferProtocol", 0.0, "function interceptBufferProtocol() { [native code] }", False)
                                local_t2p_l11714_2b0401781f_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l11714_2b0401781f_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptFileProtocol", 50.0, "interceptFileProtocol", 0.0, "function interceptFileProtocol() { [native code] }", False)
                                local_t2p_l11715_afe7914f99_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l11715_afe7914f99_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptHttpProtocol", 51.0, "interceptHttpProtocol", 0.0, "function interceptHttpProtocol() { [native code] }", False)
                                local_t2p_l11716_fb4318c89a_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l11716_fb4318c89a_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStreamProtocol", 52.0, "interceptStreamProtocol", 0.0, "function interceptStreamProtocol() { [native code] }", False)
                                local_t2p_l11717_d4bb4db3cf_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l11717_d4bb4db3cf_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptProtocol", 53.0, "interceptProtocol", 0.0, "function interceptProtocol() { [native code] }", False)
                                local_t2p_l11718_f3e9a06ce4_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l11718_f3e9a06ce4_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.uninterceptProtocol", 54.0, "uninterceptProtocol", 0.0, "function uninterceptProtocol() { [native code] }", False)
                                local_t2p_l11719_9a2a9e8b33_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l11719_9a2a9e8b33_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolIntercepted", 55.0, "isProtocolIntercepted", 0.0, "function isProtocolIntercepted() { [native code] }", False)
                                local_t2p_l11720_13c6f5315d_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l11720_13c6f5315d_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.constructor", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
                                local_t2p_l11721_06b231b1a7_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l11721_06b231b1a7_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.handle", 57.0, "", 2.0, "function(e,t){if(!(isBuiltInScheme(e)?this.interceptProtocol:this.registerProtocol).call(this,e,async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}))throw new Error(`Failed to register protocol: ${e}`)}", True)
                                local_t2p_l11722_b2d86d8b87_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l11722_b2d86d8b87_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unhandle", 58.0, "", 1.0, "function(e){if(!(isBuiltInScheme(e)?this.uninterceptProtocol:this.unregisterProtocol).call(this,e)&&!this.unregisterSource(e))throw new Error(`Failed to unhandle protocol: ${e}`)}", True)
                                local_t2p_l11723_1d3e6ddc8a_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l11723_1d3e6ddc8a_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.base.constructor", 59.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l11724_9b41cf308d_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l11724_9b41cf308d_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
                                local_t2p_l11725_06ad813773_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l11725_06ad813773_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.handler", 60.0, "", 2.0, "async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}", False)
                                local_t2p_l11726_4dd9ccccfb_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l11726_4dd9ccccfb_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        value_246 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245], 49))
                        local_t2p_l11727_f41c8909a4_246 = _roots.bind(_Cell(value_246))
                    value_248 = _roots.keep(local_t2p_l11727_f41c8909a4_246)
                    value_249 = _roots.keep(value_248)
                _roots.operands[0].append(value_249)
                return value_249
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = False
def fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state):
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9"
    global _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSchemesAsPrivileged", True, True, True, False)
                                local_t2p_l11728_7e00c6aec0_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l11728_7e00c6aec0_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getStandardSchemes", True, True, True, False)
                                local_t2p_l11729_facd943ea9_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l11729_facd943ea9_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStringProtocol", True, True, True, False)
                                local_t2p_l11730_0c7c173307_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l11730_0c7c173307_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerBufferProtocol", True, True, True, False)
                                local_t2p_l11731_b30da77eea_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l11731_b30da77eea_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStreamProtocol", True, True, True, False)
                                local_t2p_l11732_67b23649ca_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l11732_67b23649ca_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerFileProtocol", True, True, True, False)
                                local_t2p_l11733_a3f3d8d4c0_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l11733_a3f3d8d4c0_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerHttpProtocol", True, True, True, False)
                                local_t2p_l11734_758109556e_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l11734_758109556e_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerProtocol", True, True, True, False)
                                local_t2p_l11735_9ac09ed33f_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l11735_9ac09ed33f_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unregisterProtocol", True, True, True, False)
                                local_t2p_l11736_096a68ef96_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l11736_096a68ef96_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolRegistered", True, True, True, False)
                                local_t2p_l11737_05a4e575a6_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l11737_05a4e575a6_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStringProtocol", True, True, True, False)
                                local_t2p_l11738_729b9bb760_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l11738_729b9bb760_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptBufferProtocol", True, True, True, False)
                                local_t2p_l11739_589a7a1eea_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l11739_589a7a1eea_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStreamProtocol", True, True, True, False)
                                local_t2p_l11740_5204d19faf_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l11740_5204d19faf_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptFileProtocol", True, True, True, False)
                                local_t2p_l11741_42f5e94d36_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l11741_42f5e94d36_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptHttpProtocol", True, True, True, False)
                                local_t2p_l11742_38c54be1aa_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l11742_38c54be1aa_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptProtocol", True, True, True, False)
                                local_t2p_l11743_94e03da00c_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l11743_94e03da00c_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "uninterceptProtocol", True, True, True, False)
                                local_t2p_l11744_5090c5855d_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l11744_5090c5855d_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolIntercepted", True, True, True, False)
                                local_t2p_l11745_7d6ed9b898_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l11745_7d6ed9b898_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "handle", True, True, True, False)
                                local_t2p_l11746_d65f321db9_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l11746_d65f321db9_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unhandle", True, True, True, False)
                                local_t2p_l11747_8467e3a249_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l11747_8467e3a249_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolHandled", True, True, True, False)
                                local_t2p_l11748_ae13cda7d0_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l11748_ae13cda7d0_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSource", True, True, True, False)
                                local_t2p_l11749_e23c0d85bd_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l11749_e23c0d85bd_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getSource", True, True, True, False)
                                local_t2p_l11750_a31fbb56f6_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l11750_a31fbb56f6_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStringProtocol", True, True, True, False)
                                local_t2p_l11751_4fce9a757e_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l11751_4fce9a757e_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerBufferProtocol", True, True, True, False)
                                local_t2p_l11752_a02598972d_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l11752_a02598972d_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerFileProtocol", True, True, True, False)
                                local_t2p_l11753_b76b637645_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l11753_b76b637645_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerHttpProtocol", True, True, True, False)
                                local_t2p_l11754_db52e48ad1_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l11754_db52e48ad1_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStreamProtocol", True, True, True, False)
                                local_t2p_l11755_0a7eb3679c_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l11755_0a7eb3679c_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerProtocol", True, True, True, False)
                                local_t2p_l11756_5ab27e6150_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l11756_5ab27e6150_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterProtocol", True, True, True, False)
                                local_t2p_l11757_b2d9734ad6_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l11757_b2d9734ad6_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolRegistered", True, True, True, False)
                                local_t2p_l11758_b275832fca_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l11758_b275832fca_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolHandled", True, True, True, False)
                                local_t2p_l11759_2667832a34_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l11759_2667832a34_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerSource", True, True, True, False)
                                local_t2p_l11760_73683e5559_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l11760_73683e5559_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterSource", True, True, True, False)
                                local_t2p_l11761_78411b57c9_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l11761_78411b57c9_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "getSource", True, True, True, False)
                                local_t2p_l11762_be953b1f9d_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l11762_be953b1f9d_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStringProtocol", True, True, True, False)
                                local_t2p_l11763_0171720246_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l11763_0171720246_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptBufferProtocol", True, True, True, False)
                                local_t2p_l11764_4939b354bb_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l11764_4939b354bb_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptFileProtocol", True, True, True, False)
                                local_t2p_l11765_3667eab9e3_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l11765_3667eab9e3_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptHttpProtocol", True, True, True, False)
                                local_t2p_l11766_12cf1a1773_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l11766_12cf1a1773_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStreamProtocol", True, True, True, False)
                                local_t2p_l11767_ab31f6b101_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l11767_ab31f6b101_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptProtocol", True, True, True, False)
                                local_t2p_l11768_2653aaa8cd_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l11768_2653aaa8cd_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "uninterceptProtocol", True, True, True, False)
                                local_t2p_l11769_62489120df_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l11769_62489120df_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolIntercepted", True, True, True, False)
                                local_t2p_l11770_ac81a7ecb6_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l11770_ac81a7ecb6_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "constructor", False, True, True, False)
                                local_t2p_l11771_b7a69b58c1_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l11771_b7a69b58c1_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "handle", True, True, True, False)
                                local_t2p_l11772_6296b0c41d_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l11772_6296b0c41d_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unhandle", True, True, True, False)
                                local_t2p_l11773_2f753c13c7_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l11773_2f753c13c7_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "length", False, True, False, False)
                                local_t2p_l11774_851101518c_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l11774_851101518c_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "name", False, True, False, False)
                                local_t2p_l11775_39465fdbef_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l11775_39465fdbef_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "prototype", False, False, True, False)
                                local_t2p_l11776_c02fdaac9d_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l11776_c02fdaac9d_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.base", "constructor", False, True, True, False)
                                local_t2p_l11777_f01623f02c_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l11777_f01623f02c_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l11778_96f2d9a28e_251 = _roots.bind(_Cell(value_251))
                    value_253 = _roots.keep(local_t2p_l11778_96f2d9a28e_251)
                    value_254 = _roots.keep(value_253)
                _roots.operands[0].append(value_254)
                return value_254
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
