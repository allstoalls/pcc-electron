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
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSchemesAsPrivileged", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22757_da36556aa6_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l22757_da36556aa6_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getStandardSchemes", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22758_ff80fa0e3a_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l22758_ff80fa0e3a_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStringProtocol", 2.0, "registerStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStringProtocol(...e)", False)
                                local_t2p_l22759_6a649a0e1b_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l22759_6a649a0e1b_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerBufferProtocol", 3.0, "registerBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerBufferProtocol(...e)", False)
                                local_t2p_l22760_6108af1f11_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l22760_6108af1f11_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStreamProtocol", 4.0, "registerStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStreamProtocol(...e)", False)
                                local_t2p_l22761_d8043d8223_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l22761_d8043d8223_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerFileProtocol", 5.0, "registerFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerFileProtocol(...e)", False)
                                local_t2p_l22762_d3eacad8df_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l22762_d3eacad8df_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerHttpProtocol", 6.0, "registerHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerHttpProtocol(...e)", False)
                                local_t2p_l22763_abe3552dee_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l22763_abe3552dee_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerProtocol", 7.0, "registerProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerProtocol(...e)", False)
                                local_t2p_l22764_1a86413e76_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l22764_1a86413e76_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unregisterProtocol", 8.0, "unregisterProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.unregisterProtocol(...e)", False)
                                local_t2p_l22765_b08a663d2b_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l22765_b08a663d2b_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolRegistered", 9.0, "isProtocolRegistered", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolRegistered(...e)", False)
                                local_t2p_l22766_c6e8830e37_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l22766_c6e8830e37_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStringProtocol", 10.0, "interceptStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStringProtocol(...e)", False)
                                local_t2p_l22767_ff27595fff_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l22767_ff27595fff_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptBufferProtocol", 11.0, "interceptBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptBufferProtocol(...e)", False)
                                local_t2p_l22768_411a39aa44_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l22768_411a39aa44_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStreamProtocol", 12.0, "interceptStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStreamProtocol(...e)", False)
                                local_t2p_l22769_2a33553b8f_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l22769_2a33553b8f_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptFileProtocol", 13.0, "interceptFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptFileProtocol(...e)", False)
                                local_t2p_l22770_889eccd452_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l22770_889eccd452_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptHttpProtocol", 14.0, "interceptHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptHttpProtocol(...e)", False)
                                local_t2p_l22771_844028002f_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l22771_844028002f_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptProtocol", 15.0, "interceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptProtocol(...e)", False)
                                local_t2p_l22772_8dec8cb8c8_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l22772_8dec8cb8c8_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.uninterceptProtocol", 16.0, "uninterceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.uninterceptProtocol(...e)", False)
                                local_t2p_l22773_ce7e149719_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l22773_ce7e149719_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolIntercepted", 17.0, "isProtocolIntercepted", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolIntercepted(...e)", False)
                                local_t2p_l22774_efbd198e3d_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l22774_efbd198e3d_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.handle", 18.0, "handle", 0.0, "(...e)=>s.session.defaultSession.protocol.handle(...e)", False)
                                local_t2p_l22775_ed2896b22a_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l22775_ed2896b22a_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unhandle", 19.0, "unhandle", 0.0, "(...e)=>s.session.defaultSession.protocol.unhandle(...e)", False)
                                local_t2p_l22776_4faf43629e_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l22776_4faf43629e_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolHandled", 20.0, "isProtocolHandled", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolHandled(...e)", False)
                                local_t2p_l22777_48837ccc37_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l22777_48837ccc37_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSource", 21.0, "registerSource", 0.0, "(...e)=>s.session.defaultSession.protocol.registerSource(...e)", False)
                                local_t2p_l22778_56696054f4_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l22778_56696054f4_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getSource", 22.0, "getSource", 0.0, "(...e)=>s.session.defaultSession.protocol.getSource(...e)", False)
                                local_t2p_l22779_ee8360ac2b_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l22779_ee8360ac2b_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStringProtocol", 36.0, "registerStringProtocol", 0.0, "function registerStringProtocol() { [native code] }", False)
                                local_t2p_l22780_7e7b15cda4_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l22780_7e7b15cda4_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerBufferProtocol", 37.0, "registerBufferProtocol", 0.0, "function registerBufferProtocol() { [native code] }", False)
                                local_t2p_l22781_8feee800f3_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l22781_8feee800f3_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerFileProtocol", 38.0, "registerFileProtocol", 0.0, "function registerFileProtocol() { [native code] }", False)
                                local_t2p_l22782_6bb2934251_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l22782_6bb2934251_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerHttpProtocol", 39.0, "registerHttpProtocol", 0.0, "function registerHttpProtocol() { [native code] }", False)
                                local_t2p_l22783_52059afaae_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l22783_52059afaae_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStreamProtocol", 40.0, "registerStreamProtocol", 0.0, "function registerStreamProtocol() { [native code] }", False)
                                local_t2p_l22784_f1b7a68ff9_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l22784_f1b7a68ff9_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerProtocol", 41.0, "registerProtocol", 0.0, "function registerProtocol() { [native code] }", False)
                                local_t2p_l22785_ad2064fbf0_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l22785_ad2064fbf0_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterProtocol", 42.0, "unregisterProtocol", 0.0, "function unregisterProtocol() { [native code] }", False)
                                local_t2p_l22786_c09acc916a_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l22786_c09acc916a_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolRegistered", 43.0, "isProtocolRegistered", 0.0, "function isProtocolRegistered() { [native code] }", False)
                                local_t2p_l22787_f40d689423_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l22787_f40d689423_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolHandled", 44.0, "", 1.0, "function(e){return(isBuiltInScheme(e)?this.isProtocolIntercepted:this.isProtocolRegistered).call(this,e)||null!==this.getSource(e)}", True)
                                local_t2p_l22788_bcb1a6dd22_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l22788_bcb1a6dd22_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerSource", 45.0, "", 2.0, "function(e,t){return assertPlainData(t,\"source\"),p.call(this,e,t)}", True)
                                local_t2p_l22789_bf2a571f0d_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l22789_bf2a571f0d_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterSource", 46.0, "unregisterSource", 0.0, "function unregisterSource() { [native code] }", False)
                                local_t2p_l22790_e2c5b647da_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l22790_e2c5b647da_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.getSource", 47.0, "getSource", 0.0, "function getSource() { [native code] }", False)
                                local_t2p_l22791_01346b3c5d_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l22791_01346b3c5d_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStringProtocol", 48.0, "interceptStringProtocol", 0.0, "function interceptStringProtocol() { [native code] }", False)
                                local_t2p_l22792_b51d509606_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l22792_b51d509606_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptBufferProtocol", 49.0, "interceptBufferProtocol", 0.0, "function interceptBufferProtocol() { [native code] }", False)
                                local_t2p_l22793_c0b936529c_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l22793_c0b936529c_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptFileProtocol", 50.0, "interceptFileProtocol", 0.0, "function interceptFileProtocol() { [native code] }", False)
                                local_t2p_l22794_d1299db39c_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l22794_d1299db39c_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptHttpProtocol", 51.0, "interceptHttpProtocol", 0.0, "function interceptHttpProtocol() { [native code] }", False)
                                local_t2p_l22795_5df0fdab62_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l22795_5df0fdab62_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStreamProtocol", 52.0, "interceptStreamProtocol", 0.0, "function interceptStreamProtocol() { [native code] }", False)
                                local_t2p_l22796_691d28d2fe_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l22796_691d28d2fe_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptProtocol", 53.0, "interceptProtocol", 0.0, "function interceptProtocol() { [native code] }", False)
                                local_t2p_l22797_39477789fb_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l22797_39477789fb_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.uninterceptProtocol", 54.0, "uninterceptProtocol", 0.0, "function uninterceptProtocol() { [native code] }", False)
                                local_t2p_l22798_9462ad6b63_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l22798_9462ad6b63_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolIntercepted", 55.0, "isProtocolIntercepted", 0.0, "function isProtocolIntercepted() { [native code] }", False)
                                local_t2p_l22799_731b931d7c_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l22799_731b931d7c_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.constructor", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
                                local_t2p_l22800_80828b9d99_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l22800_80828b9d99_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.handle", 57.0, "", 2.0, "function(e,t){if(!(isBuiltInScheme(e)?this.interceptProtocol:this.registerProtocol).call(this,e,async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}))throw new Error(`Failed to register protocol: ${e}`)}", True)
                                local_t2p_l22801_d3d27b81d4_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l22801_d3d27b81d4_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unhandle", 58.0, "", 1.0, "function(e){if(!(isBuiltInScheme(e)?this.uninterceptProtocol:this.unregisterProtocol).call(this,e)&&!this.unregisterSource(e))throw new Error(`Failed to unhandle protocol: ${e}`)}", True)
                                local_t2p_l22802_a4b9d8222c_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l22802_a4b9d8222c_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.base.constructor", 59.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22803_55680b7b13_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l22803_55680b7b13_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
                                local_t2p_l22804_f1e724b84b_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l22804_f1e724b84b_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.handler", 60.0, "", 2.0, "async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}", False)
                                local_t2p_l22805_63ed55bd26_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l22805_63ed55bd26_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245], 49))
                        local_t2p_l22806_ca37e230d6_246 = _roots.bind(_Cell(value_246))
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
                    value_248 = _roots.keep(local_t2p_l22806_ca37e230d6_246)
                    value_249 = value_248
                _roots.operands[0].append(value_249)
                return value_249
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

_linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = False
def fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state):
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9"
    global _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = True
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
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSchemesAsPrivileged", True, True, True, False)
                                local_t2p_l22807_b3f1613211_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l22807_b3f1613211_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getStandardSchemes", True, True, True, False)
                                local_t2p_l22808_abd9a24423_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l22808_abd9a24423_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStringProtocol", True, True, True, False)
                                local_t2p_l22809_2eac54873a_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l22809_2eac54873a_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerBufferProtocol", True, True, True, False)
                                local_t2p_l22810_fa4320d251_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l22810_fa4320d251_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStreamProtocol", True, True, True, False)
                                local_t2p_l22811_3356be4c91_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l22811_3356be4c91_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerFileProtocol", True, True, True, False)
                                local_t2p_l22812_876650d022_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l22812_876650d022_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerHttpProtocol", True, True, True, False)
                                local_t2p_l22813_c010f80f2d_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l22813_c010f80f2d_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerProtocol", True, True, True, False)
                                local_t2p_l22814_c26964594e_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l22814_c26964594e_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unregisterProtocol", True, True, True, False)
                                local_t2p_l22815_5072934253_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l22815_5072934253_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolRegistered", True, True, True, False)
                                local_t2p_l22816_e024c09807_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l22816_e024c09807_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStringProtocol", True, True, True, False)
                                local_t2p_l22817_7b9dc69121_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l22817_7b9dc69121_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptBufferProtocol", True, True, True, False)
                                local_t2p_l22818_66232d7113_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l22818_66232d7113_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStreamProtocol", True, True, True, False)
                                local_t2p_l22819_53dd23e66f_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l22819_53dd23e66f_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptFileProtocol", True, True, True, False)
                                local_t2p_l22820_42362fbcd0_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l22820_42362fbcd0_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptHttpProtocol", True, True, True, False)
                                local_t2p_l22821_74ae367df1_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l22821_74ae367df1_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptProtocol", True, True, True, False)
                                local_t2p_l22822_8ce448f010_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l22822_8ce448f010_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "uninterceptProtocol", True, True, True, False)
                                local_t2p_l22823_10d81c0f7b_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l22823_10d81c0f7b_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolIntercepted", True, True, True, False)
                                local_t2p_l22824_4fd022392b_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l22824_4fd022392b_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "handle", True, True, True, False)
                                local_t2p_l22825_279ac7e8e5_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l22825_279ac7e8e5_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unhandle", True, True, True, False)
                                local_t2p_l22826_a7b0d92b35_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l22826_a7b0d92b35_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolHandled", True, True, True, False)
                                local_t2p_l22827_52c06db74e_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l22827_52c06db74e_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSource", True, True, True, False)
                                local_t2p_l22828_c5d3c17c40_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l22828_c5d3c17c40_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getSource", True, True, True, False)
                                local_t2p_l22829_82bbb40684_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l22829_82bbb40684_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStringProtocol", True, True, True, False)
                                local_t2p_l22830_0067031997_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l22830_0067031997_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerBufferProtocol", True, True, True, False)
                                local_t2p_l22831_fc34e81725_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l22831_fc34e81725_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerFileProtocol", True, True, True, False)
                                local_t2p_l22832_c6ae5c71f2_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l22832_c6ae5c71f2_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerHttpProtocol", True, True, True, False)
                                local_t2p_l22833_66b2f51b58_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l22833_66b2f51b58_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStreamProtocol", True, True, True, False)
                                local_t2p_l22834_5d0e6d97c9_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l22834_5d0e6d97c9_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerProtocol", True, True, True, False)
                                local_t2p_l22835_f1cbe101fb_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l22835_f1cbe101fb_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterProtocol", True, True, True, False)
                                local_t2p_l22836_cb6498922b_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l22836_cb6498922b_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolRegistered", True, True, True, False)
                                local_t2p_l22837_fe25ab25bc_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l22837_fe25ab25bc_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolHandled", True, True, True, False)
                                local_t2p_l22838_b29542425b_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l22838_b29542425b_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerSource", True, True, True, False)
                                local_t2p_l22839_19ec9627b8_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l22839_19ec9627b8_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterSource", True, True, True, False)
                                local_t2p_l22840_3589caa09b_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l22840_3589caa09b_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "getSource", True, True, True, False)
                                local_t2p_l22841_b149b5d0d6_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l22841_b149b5d0d6_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStringProtocol", True, True, True, False)
                                local_t2p_l22842_29e9c0495a_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l22842_29e9c0495a_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptBufferProtocol", True, True, True, False)
                                local_t2p_l22843_51a6313ed8_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l22843_51a6313ed8_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptFileProtocol", True, True, True, False)
                                local_t2p_l22844_e636d56f03_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l22844_e636d56f03_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptHttpProtocol", True, True, True, False)
                                local_t2p_l22845_a422b7e470_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l22845_a422b7e470_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStreamProtocol", True, True, True, False)
                                local_t2p_l22846_8a2d617a77_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l22846_8a2d617a77_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptProtocol", True, True, True, False)
                                local_t2p_l22847_a70a7b9a29_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l22847_a70a7b9a29_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "uninterceptProtocol", True, True, True, False)
                                local_t2p_l22848_97a11d6fcf_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l22848_97a11d6fcf_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolIntercepted", True, True, True, False)
                                local_t2p_l22849_ecc29abcb6_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l22849_ecc29abcb6_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "constructor", False, True, True, False)
                                local_t2p_l22850_76fd48c416_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l22850_76fd48c416_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "handle", True, True, True, False)
                                local_t2p_l22851_7ce469fadd_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l22851_7ce469fadd_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unhandle", True, True, True, False)
                                local_t2p_l22852_cc4a3ac6fc_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l22852_cc4a3ac6fc_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "length", False, True, False, False)
                                local_t2p_l22853_6f68d1a8bf_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l22853_6f68d1a8bf_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "name", False, True, False, False)
                                local_t2p_l22854_ee610d0f77_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l22854_ee610d0f77_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "prototype", False, False, True, False)
                                local_t2p_l22855_2375d6a822_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l22855_2375d6a822_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.base", "constructor", False, True, True, False)
                                local_t2p_l22856_c738964c77_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l22856_c738964c77_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l22857_885c389ada_251 = _roots.bind(_Cell(value_251))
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
                    value_253 = _roots.keep(local_t2p_l22857_885c389ada_251)
                    value_254 = value_253
                _roots.operands[0].append(value_254)
                return value_254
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

def fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
