# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f6d657461646174615f7473_s4a7353657373696f6e50726f70657274795f313738"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(3)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(6)

    @property
    def _slot_hasGet_f350244e3d(self):
        return self._cell(7)

    @property
    def _slot_hasSet_0e0d76ba98(self):
        return self._cell(8)

    @property
    def _slot_numberValue_eba00b6e22(self):
        return self._cell(9)

_linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5 = False
def fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5(state):
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5"
    global _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5 = True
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
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.fromPartition", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.fromPath", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l1_135d58562b_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l1_135d58562b_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.defaultSession.get", 2.0, "get defaultSession", 0.0, "get defaultSession(){return a(\"\")}", False)
                                local_t2p_l2_2f5406a576_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l2_2f5406a576_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveHost", 3.0, "resolveHost", 0.0, "function resolveHost() { [native code] }", False)
                                local_t2p_l3_4724bf89c3_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l3_4724bf89c3_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveProxy", 4.0, "resolveProxy", 0.0, "function resolveProxy() { [native code] }", False)
                                local_t2p_l4_683efe3e44_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l4_683efe3e44_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getCacheSize", 5.0, "getCacheSize", 0.0, "function getCacheSize() { [native code] }", False)
                                local_t2p_l5_b0cb50bf84_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l5_b0cb50bf84_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCache", 6.0, "clearCache", 0.0, "function clearCache() { [native code] }", False)
                                local_t2p_l6_67104717c4_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l6_67104717c4_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearStorageData", 7.0, "clearStorageData", 0.0, "function clearStorageData() { [native code] }", False)
                                local_t2p_l7_cf2c831fd4_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l7_cf2c831fd4_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.flushStorageData", 8.0, "flushStorageData", 0.0, "function flushStorageData() { [native code] }", False)
                                local_t2p_l8_73d7c64049_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l8_73d7c64049_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setProxy", 9.0, "setProxy", 0.0, "function setProxy() { [native code] }", False)
                                local_t2p_l9_48b1474cb7_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l9_48b1474cb7_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.forceReloadProxyConfig", 10.0, "forceReloadProxyConfig", 0.0, "function forceReloadProxyConfig() { [native code] }", False)
                                local_t2p_l10_bfb1783f2d_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l10_bfb1783f2d_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDownloadPath", 11.0, "setDownloadPath", 0.0, "function setDownloadPath() { [native code] }", False)
                                local_t2p_l11_3de17e38ad_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l11_3de17e38ad_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.enableNetworkEmulation", 12.0, "enableNetworkEmulation", 0.0, "function enableNetworkEmulation() { [native code] }", False)
                                local_t2p_l12_ce5cecb714_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l12_ce5cecb714_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.disableNetworkEmulation", 13.0, "disableNetworkEmulation", 0.0, "function disableNetworkEmulation() { [native code] }", False)
                                local_t2p_l13_7c5e0b83ce_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l13_7c5e0b83ce_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCertificateVerifyProc", 14.0, "setCertificateVerifyProc", 0.0, "function setCertificateVerifyProc() { [native code] }", False)
                                local_t2p_l14_1e0578a88a_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l14_1e0578a88a_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionRequestHandler", 15.0, "setPermissionRequestHandler", 0.0, "function setPermissionRequestHandler() { [native code] }", False)
                                local_t2p_l15_c11a0aeb31_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l15_c11a0aeb31_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionCheckHandler", 16.0, "setPermissionCheckHandler", 0.0, "function setPermissionCheckHandler() { [native code] }", False)
                                local_t2p_l16_0ee134e0ea_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l16_0ee134e0ea_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._setDisplayMediaRequestHandler", 17.0, "_setDisplayMediaRequestHandler", 0.0, "function _setDisplayMediaRequestHandler() { [native code] }", False)
                                local_t2p_l17_abcbcd630c_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l17_abcbcd630c_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDevicePermissionHandler", 18.0, "setDevicePermissionHandler", 0.0, "function setDevicePermissionHandler() { [native code] }", False)
                                local_t2p_l18_8601e4b9fd_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l18_8601e4b9fd_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUSBProtectedClassesHandler", 19.0, "setUSBProtectedClassesHandler", 0.0, "function setUSBProtectedClassesHandler() { [native code] }", False)
                                local_t2p_l19_4c1a73dcb3_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l19_4c1a73dcb3_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setBluetoothPairingHandler", 20.0, "setBluetoothPairingHandler", 0.0, "function setBluetoothPairingHandler() { [native code] }", False)
                                local_t2p_l20_414de710bd_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l20_414de710bd_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearHostResolverCache", 21.0, "clearHostResolverCache", 0.0, "function clearHostResolverCache() { [native code] }", False)
                                local_t2p_l21_5df930dc86_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l21_5df930dc86_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearAuthCache", 22.0, "clearAuthCache", 0.0, "function clearAuthCache() { [native code] }", False)
                                local_t2p_l22_ac72df1520_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l22_ac72df1520_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.allowNTLMCredentialsForDomains", 23.0, "allowNTLMCredentialsForDomains", 0.0, "function allowNTLMCredentialsForDomains() { [native code] }", False)
                                local_t2p_l23_70c7383ef8_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l23_70c7383ef8_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isPersistent", 24.0, "isPersistent", 0.0, "function isPersistent() { [native code] }", False)
                                local_t2p_l24_80c640f929_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l24_80c640f929_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUserAgent", 25.0, "setUserAgent", 0.0, "function setUserAgent() { [native code] }", False)
                                local_t2p_l25_e68f9c066f_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l25_e68f9c066f_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getUserAgent", 26.0, "getUserAgent", 0.0, "function getUserAgent() { [native code] }", False)
                                local_t2p_l26_3953cfda15_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l26_3953cfda15_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSSLConfig", 27.0, "setSSLConfig", 0.0, "function setSSLConfig() { [native code] }", False)
                                local_t2p_l27_bbe1d21ecf_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l27_bbe1d21ecf_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getBlobData", 28.0, "getBlobData", 0.0, "function getBlobData() { [native code] }", False)
                                local_t2p_l28_fa5f01525c_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l28_fa5f01525c_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.downloadURL", 29.0, "downloadURL", 0.0, "function downloadURL() { [native code] }", False)
                                local_t2p_l29_4c5d1997b2_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l29_4c5d1997b2_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.createInterruptedDownload", 30.0, "createInterruptedDownload", 0.0, "function createInterruptedDownload() { [native code] }", False)
                                local_t2p_l30_f4b3324412_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l30_f4b3324412_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.registerPreloadScript", 31.0, "registerPreloadScript", 0.0, "function registerPreloadScript() { [native code] }", False)
                                local_t2p_l31_c45a39a612_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l31_c45a39a612_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.unregisterPreloadScript", 32.0, "unregisterPreloadScript", 0.0, "function unregisterPreloadScript() { [native code] }", False)
                                local_t2p_l32_adacdc6612_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l32_adacdc6612_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloadScripts", 33.0, "getPreloadScripts", 0.0, "function getPreloadScripts() { [native code] }", False)
                                local_t2p_l33_2273933e52_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l33_2273933e52_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryUsageInfo", 34.0, "getSharedDictionaryUsageInfo", 0.0, "function getSharedDictionaryUsageInfo() { [native code] }", False)
                                local_t2p_l34_ff37ecc8ca_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l34_ff37ecc8ca_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryInfo", 35.0, "getSharedDictionaryInfo", 0.0, "function getSharedDictionaryInfo() { [native code] }", False)
                                local_t2p_l35_b2aa569bbd_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l35_b2aa569bbd_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCache", 36.0, "clearSharedDictionaryCache", 0.0, "function clearSharedDictionaryCache() { [native code] }", False)
                                local_t2p_l36_817f2a98e4_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l36_817f2a98e4_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCacheForIsolationKey", 37.0, "clearSharedDictionaryCacheForIsolationKey", 0.0, "function clearSharedDictionaryCacheForIsolationKey() { [native code] }", False)
                                local_t2p_l37_91a9f6584d_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l37_91a9f6584d_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSpellCheckerLanguages", 38.0, "getSpellCheckerLanguages", 0.0, "function getSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l38_1ba6fabe56_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l38_1ba6fabe56_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerLanguages", 39.0, "setSpellCheckerLanguages", 0.0, "function setSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l39_f5e4bdac94_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l39_f5e4bdac94_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.availableSpellCheckerLanguages.get", 40.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l40_8779ef86a9_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l40_8779ef86a9_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerDictionaryDownloadURL", 41.0, "setSpellCheckerDictionaryDownloadURL", 0.0, "function setSpellCheckerDictionaryDownloadURL() { [native code] }", False)
                                local_t2p_l41_2e65edf862_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l41_2e65edf862_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.listWordsInSpellCheckerDictionary", 42.0, "listWordsInSpellCheckerDictionary", 0.0, "function listWordsInSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l42_cf6373f4d7_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l42_cf6373f4d7_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.addWordToSpellCheckerDictionary", 43.0, "addWordToSpellCheckerDictionary", 0.0, "function addWordToSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l43_afdf41e8b9_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l43_afdf41e8b9_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeWordFromSpellCheckerDictionary", 44.0, "removeWordFromSpellCheckerDictionary", 0.0, "function removeWordFromSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l44_98e87f3811_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l44_98e87f3811_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerEnabled", 45.0, "setSpellCheckerEnabled", 0.0, "function setSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l45_43479e4ff3_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l45_43479e4ff3_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isSpellCheckerEnabled", 46.0, "isSpellCheckerEnabled", 0.0, "function isSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l46_1d7e83e9bb_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l46_1d7e83e9bb_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.get", 47.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l47_e24738c294_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l47_e24738c294_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.set", 48.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l48_6e13c3f6c3_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l48_6e13c3f6c3_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.preconnect", 49.0, "preconnect", 0.0, "function preconnect() { [native code] }", False)
                                local_t2p_l49_dfa465f779_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l49_dfa465f779_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.closeAllConnections", 50.0, "closeAllConnections", 0.0, "function closeAllConnections() { [native code] }", False)
                                local_t2p_l50_a93244f920_251 = _roots.bind(_Cell(value_251))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_253 = _roots.keep(local_t2p_l50_a93244f920_251)
                            value_254 = value_253
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getStoragePath", 51.0, "getStoragePath", 0.0, "function getStoragePath() { [native code] }", False)
                                local_t2p_l51_495981ac44_256 = _roots.bind(_Cell(value_256))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = _roots.keep(local_t2p_l51_495981ac44_256)
                            value_259 = value_258
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCodeCachePath", 52.0, "setCodeCachePath", 0.0, "function setCodeCachePath() { [native code] }", False)
                                local_t2p_l52_4223434bf1_261 = _roots.bind(_Cell(value_261))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_263 = _roots.keep(local_t2p_l52_4223434bf1_261)
                            value_264 = value_263
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCodeCaches", 53.0, "clearCodeCaches", 0.0, "function clearCodeCaches() { [native code] }", False)
                                local_t2p_l53_5fc9cb59f5_266 = _roots.bind(_Cell(value_266))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_268 = _roots.keep(local_t2p_l53_5fc9cb59f5_266)
                            value_269 = value_268
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearData", 54.0, "clearData", 0.0, "function clearData() { [native code] }", False)
                                local_t2p_l54_0591951947_271 = _roots.bind(_Cell(value_271))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _roots.keep(local_t2p_l54_0591951947_271)
                            value_274 = value_273
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.cookies.get", 55.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l55_88de113ff7_276 = _roots.bind(_Cell(value_276))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_278 = _roots.keep(local_t2p_l55_88de113ff7_276)
                            value_279 = value_278
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.extensions.get", 56.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l56_3eec12e389_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l56_3eec12e389_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.netLog.get", 57.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l57_b6d032597d_286 = _roots.bind(_Cell(value_286))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_288 = _roots.keep(local_t2p_l57_b6d032597d_286)
                            value_289 = value_288
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.protocol.get", 58.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l58_6c79e4146d_291 = _roots.bind(_Cell(value_291))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_293 = _roots.keep(local_t2p_l58_6c79e4146d_291)
                            value_294 = value_293
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.serviceWorkers.get", 59.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l59_1390630493_296 = _roots.bind(_Cell(value_296))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_298 = _roots.keep(local_t2p_l59_1390630493_296)
                            value_299 = value_298
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.webRequest.get", 60.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l60_9f8a8b22eb_301 = _roots.bind(_Cell(value_301))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = _roots.keep(local_t2p_l60_9f8a8b22eb_301)
                            value_304 = value_303
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.storagePath.get", 61.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l61_2f58a2b6a6_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l61_2f58a2b6a6_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.constructor", 62.0, "Session", 0.0, "function Session() { [native code] }", True)
                                local_t2p_l62_b3013a9588_311 = _roots.bind(_Cell(value_311))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_313 = _roots.keep(local_t2p_l62_b3013a9588_311)
                            value_314 = value_313
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._init", 63.0, "", 0.0, "function(){if((0,n.addIpcDispatchListeners)(this),this.extensions){const rerouteExtensionEvent=e=>{const t=s.warnOnce(`${e} event`,`session.extensions ${e} event`);this.extensions.on(e,(...r)=>{0!==this.listenerCount(e)&&(t(),this.emit(e,...r))})};rerouteExtensionEvent(\"extension-loaded\"),rerouteExtensionEvent(\"extension-unloaded\"),rerouteExtensionEvent(\"extension-ready\")}}", True)
                                local_t2p_l63_db453540ac_316 = _roots.bind(_Cell(value_316))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_318 = _roots.keep(local_t2p_l63_db453540ac_316)
                            value_319 = value_318
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.fetch", 64.0, "", 2.0, "function(e,t){return(0,o.fetchWithSession)(e,t,this,i.net.request)}", True)
                                local_t2p_l64_adcd6ff785_321 = _roots.bind(_Cell(value_321))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_323 = _roots.keep(local_t2p_l64_adcd6ff785_321)
                            value_324 = value_323
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDisplayMediaRequestHandler", 65.0, "", 2.0, "function(e,t){if(!e)return this._setDisplayMediaRequestHandler(e,t);this._setDisplayMediaRequestHandler(async(r,o)=>t&&t.useSystemPicker&&d()?o({video:p}):e(r,o),t)}", True)
                                local_t2p_l65_f9c133897b_326 = _roots.bind(_Cell(value_326))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_328 = _roots.keep(local_t2p_l65_f9c133897b_326)
                            value_329 = value_328
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloads", 66.0, "", 0.0, "function(){return h(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).map(e=>e.filePath)}", True)
                                local_t2p_l66_5e235f308e_331 = _roots.bind(_Cell(value_331))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_333 = _roots.keep(local_t2p_l66_5e235f308e_331)
                            value_334 = value_333
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPreloads", 67.0, "", 1.0, "function(e){f(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).forEach(e=>{this.unregisterPreloadScript(e.id)}),e.map(e=>({type:\"frame\",filePath:e,_deprecated:!0})).forEach(e=>{this.registerPreloadScript(e)})}", True)
                                local_t2p_l67_c324e1f797_336 = _roots.bind(_Cell(value_336))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_338 = _roots.keep(local_t2p_l67_c324e1f797_336)
                            value_339 = value_338
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getAllExtensions", 68.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l68_7c1e8a52bd_341 = _roots.bind(_Cell(value_341))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_343 = _roots.keep(local_t2p_l68_7c1e8a52bd_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getExtension", 69.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l69_b7c6e616fa_346 = _roots.bind(_Cell(value_346))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = _roots.keep(local_t2p_l69_b7c6e616fa_346)
                            value_349 = value_348
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.loadExtension", 70.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l70_df915044d4_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_353 = _roots.keep(local_t2p_l70_df915044d4_351)
                            value_354 = value_353
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeExtension", 71.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l71_410ee583b3_356 = _roots.bind(_Cell(value_356))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = _roots.keep(local_t2p_l71_410ee583b3_356)
                            value_359 = value_358
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l72_8a8b358134_361 = _roots.bind(_Cell(value_361))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_363 = _roots.keep(local_t2p_l72_8a8b358134_361)
                            value_364 = value_363
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.get", 73.0, "get", 0.0, "function get() { [native code] }", False)
                                local_t2p_l73_0c46b7f83c_366 = _roots.bind(_Cell(value_366))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_368 = _roots.keep(local_t2p_l73_0c46b7f83c_366)
                            value_369 = value_368
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.remove", 74.0, "remove", 0.0, "function remove() { [native code] }", False)
                                local_t2p_l74_dfd2936577_371 = _roots.bind(_Cell(value_371))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_373 = _roots.keep(local_t2p_l74_dfd2936577_371)
                            value_374 = value_373
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.set", 75.0, "set", 0.0, "function set() { [native code] }", False)
                                local_t2p_l75_8904cfc5f1_376 = _roots.bind(_Cell(value_376))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_378 = _roots.keep(local_t2p_l75_8904cfc5f1_376)
                            value_379 = value_378
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.flushStore", 76.0, "flushStore", 0.0, "function flushStore() { [native code] }", False)
                                local_t2p_l76_7abea40ec6_381 = _roots.bind(_Cell(value_381))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_383 = _roots.keep(local_t2p_l76_7abea40ec6_381)
                            value_384 = value_383
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.prototype.constructor", 77.0, "Cookies", 0.0, "function Cookies() { [native code] }", True)
                                local_t2p_l77_93acd82ba8_386 = _roots.bind(_Cell(value_386))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_388 = _roots.keep(local_t2p_l77_93acd82ba8_386)
                            value_389 = value_388
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l78_74f2c69a00_391 = _roots.bind(_Cell(value_391))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_393 = _roots.keep(local_t2p_l78_74f2c69a00_391)
                            value_394 = value_393
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRequest", 78.0, "onBeforeRequest", 0.0, "function onBeforeRequest() { [native code] }", False)
                                local_t2p_l79_e582939d8a_396 = _roots.bind(_Cell(value_396))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = _roots.keep(local_t2p_l79_e582939d8a_396)
                            value_399 = value_398
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeSendHeaders", 79.0, "onBeforeSendHeaders", 0.0, "function onBeforeSendHeaders() { [native code] }", False)
                                local_t2p_l80_57d75c6e32_401 = _roots.bind(_Cell(value_401))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_403 = _roots.keep(local_t2p_l80_57d75c6e32_401)
                            value_404 = value_403
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onHeadersReceived", 80.0, "onHeadersReceived", 0.0, "function onHeadersReceived() { [native code] }", False)
                                local_t2p_l81_ac80d6242e_406 = _roots.bind(_Cell(value_406))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_408 = _roots.keep(local_t2p_l81_ac80d6242e_406)
                            value_409 = value_408
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onSendHeaders", 81.0, "onSendHeaders", 0.0, "function onSendHeaders() { [native code] }", False)
                                local_t2p_l82_620cd159b2_411 = _roots.bind(_Cell(value_411))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_413 = _roots.keep(local_t2p_l82_620cd159b2_411)
                            value_414 = value_413
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRedirect", 82.0, "onBeforeRedirect", 0.0, "function onBeforeRedirect() { [native code] }", False)
                                local_t2p_l83_8862fa430a_416 = _roots.bind(_Cell(value_416))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_418 = _roots.keep(local_t2p_l83_8862fa430a_416)
                            value_419 = value_418
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onResponseStarted", 83.0, "onResponseStarted", 0.0, "function onResponseStarted() { [native code] }", False)
                                local_t2p_l84_b80febd6a6_421 = _roots.bind(_Cell(value_421))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_423 = _roots.keep(local_t2p_l84_b80febd6a6_421)
                            value_424 = value_423
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onErrorOccurred", 84.0, "onErrorOccurred", 0.0, "function onErrorOccurred() { [native code] }", False)
                                local_t2p_l85_d19e62c43f_426 = _roots.bind(_Cell(value_426))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_428 = _roots.keep(local_t2p_l85_d19e62c43f_426)
                            value_429 = value_428
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onCompleted", 85.0, "onCompleted", 0.0, "function onCompleted() { [native code] }", False)
                                local_t2p_l86_e42fdd540d_431 = _roots.bind(_Cell(value_431))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_433 = _roots.keep(local_t2p_l86_e42fdd540d_431)
                            value_434 = value_433
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.prototype.constructor", 86.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l87_b8501ed3b0_436 = _roots.bind(_Cell(value_436))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_438 = _roots.keep(local_t2p_l87_b8501ed3b0_436)
                            value_439 = value_438
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.constructor", 87.0, "Object", 1.0, "function Object() { [native code] }", True)
                                local_t2p_l88_53a4f681e3_441 = _roots.bind(_Cell(value_441))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_443 = _roots.keep(local_t2p_l88_53a4f681e3_441)
                            value_444 = value_443
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineGetter__", 88.0, "__defineGetter__", 2.0, "function __defineGetter__() { [native code] }", False)
                                local_t2p_l89_8ab40717a2_446 = _roots.bind(_Cell(value_446))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_448 = _roots.keep(local_t2p_l89_8ab40717a2_446)
                            value_449 = value_448
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineSetter__", 89.0, "__defineSetter__", 2.0, "function __defineSetter__() { [native code] }", False)
                                local_t2p_l90_7eadb0def4_451 = _roots.bind(_Cell(value_451))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_453 = _roots.keep(local_t2p_l90_7eadb0def4_451)
                            value_454 = value_453
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.hasOwnProperty", 90.0, "hasOwnProperty", 1.0, "function hasOwnProperty() { [native code] }", False)
                                local_t2p_l91_73f9084c56_456 = _roots.bind(_Cell(value_456))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_458 = _roots.keep(local_t2p_l91_73f9084c56_456)
                            value_459 = value_458
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupGetter__", 91.0, "__lookupGetter__", 1.0, "function __lookupGetter__() { [native code] }", False)
                                local_t2p_l92_887e886a3b_461 = _roots.bind(_Cell(value_461))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_463 = _roots.keep(local_t2p_l92_887e886a3b_461)
                            value_464 = value_463
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupSetter__", 92.0, "__lookupSetter__", 1.0, "function __lookupSetter__() { [native code] }", False)
                                local_t2p_l93_bae8f70828_466 = _roots.bind(_Cell(value_466))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_468 = _roots.keep(local_t2p_l93_bae8f70828_466)
                            value_469 = value_468
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.isPrototypeOf", 93.0, "isPrototypeOf", 1.0, "function isPrototypeOf() { [native code] }", False)
                                local_t2p_l94_457d2acd90_471 = _roots.bind(_Cell(value_471))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_473 = _roots.keep(local_t2p_l94_457d2acd90_471)
                            value_474 = value_473
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.propertyIsEnumerable", 94.0, "propertyIsEnumerable", 1.0, "function propertyIsEnumerable() { [native code] }", False)
                                local_t2p_l95_83189293b8_476 = _roots.bind(_Cell(value_476))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_478 = _roots.keep(local_t2p_l95_83189293b8_476)
                            value_479 = value_478
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toString", 95.0, "toString", 0.0, "function toString() { [native code] }", False)
                                local_t2p_l96_15cb31a92e_481 = _roots.bind(_Cell(value_481))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_483 = _roots.keep(local_t2p_l96_15cb31a92e_481)
                            value_484 = value_483
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.valueOf", 96.0, "valueOf", 0.0, "function valueOf() { [native code] }", False)
                                local_t2p_l97_710aa6b62f_486 = _roots.bind(_Cell(value_486))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_488 = _roots.keep(local_t2p_l97_710aa6b62f_486)
                            value_489 = value_488
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.get", 97.0, "get __proto__", 0.0, "function get __proto__() { [native code] }", False)
                                local_t2p_l98_fb80d8a83a_491 = _roots.bind(_Cell(value_491))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_493 = _roots.keep(local_t2p_l98_fb80d8a83a_491)
                            value_494 = value_493
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.set", 98.0, "set __proto__", 1.0, "function set __proto__() { [native code] }", False)
                                local_t2p_l99_92f082e013_496 = _roots.bind(_Cell(value_496))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_498 = _roots.keep(local_t2p_l99_92f082e013_496)
                            value_499 = value_498
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toLocaleString", 99.0, "toLocaleString", 0.0, "function toLocaleString() { [native code] }", False)
                                local_t2p_l100_b145b592de_501 = _roots.bind(_Cell(value_501))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_503 = _roots.keep(local_t2p_l100_b145b592de_501)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAccentColor", 100.0, "getAccentColor", 0.0, "function getAccentColor() { [native code] }", False)
                                local_t2p_l101_11840e347f_506 = _roots.bind(_Cell(value_506))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_508 = _roots.keep(local_t2p_l101_11840e347f_506)
                            value_509 = value_508
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getColor", 101.0, "getColor", 0.0, "function getColor() { [native code] }", False)
                                local_t2p_l102_cfdbf1cea5_511 = _roots.bind(_Cell(value_511))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_513 = _roots.keep(local_t2p_l102_cfdbf1cea5_511)
                            value_514 = value_513
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getMediaAccessStatus", 102.0, "getMediaAccessStatus", 0.0, "function getMediaAccessStatus() { [native code] }", False)
                                local_t2p_l103_c6600a5705_516 = _roots.bind(_Cell(value_516))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_518 = _roots.keep(local_t2p_l103_c6600a5705_516)
                            value_519 = value_518
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postNotification", 103.0, "postNotification", 0.0, "function postNotification() { [native code] }", False)
                                local_t2p_l104_7e36effbcb_521 = _roots.bind(_Cell(value_521))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_523 = _roots.keep(local_t2p_l104_7e36effbcb_521)
                            value_524 = value_523
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeNotification", 104.0, "subscribeNotification", 0.0, "function subscribeNotification() { [native code] }", False)
                                local_t2p_l105_94afa48e74_526 = _roots.bind(_Cell(value_526))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_528 = _roots.keep(local_t2p_l105_94afa48e74_526)
                            value_529 = value_528
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeNotification", 105.0, "unsubscribeNotification", 0.0, "function unsubscribeNotification() { [native code] }", False)
                                local_t2p_l106_ce297db04e_531 = _roots.bind(_Cell(value_531))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_533 = _roots.keep(local_t2p_l106_ce297db04e_531)
                            value_534 = value_533
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postLocalNotification", 106.0, "postLocalNotification", 0.0, "function postLocalNotification() { [native code] }", False)
                                local_t2p_l107_4e12ac27c8_536 = _roots.bind(_Cell(value_536))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_538 = _roots.keep(local_t2p_l107_4e12ac27c8_536)
                            value_539 = value_538
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeLocalNotification", 107.0, "subscribeLocalNotification", 0.0, "function subscribeLocalNotification() { [native code] }", False)
                                local_t2p_l108_d9cd7b3475_541 = _roots.bind(_Cell(value_541))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_543 = _roots.keep(local_t2p_l108_d9cd7b3475_541)
                            value_544 = value_543
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeLocalNotification", 108.0, "unsubscribeLocalNotification", 0.0, "function unsubscribeLocalNotification() { [native code] }", False)
                                local_t2p_l109_9cb708f1bd_546 = _roots.bind(_Cell(value_546))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_548 = _roots.keep(local_t2p_l109_9cb708f1bd_546)
                            value_549 = value_548
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postWorkspaceNotification", 109.0, "postWorkspaceNotification", 0.0, "function postWorkspaceNotification() { [native code] }", False)
                                local_t2p_l110_ea352cdc7a_551 = _roots.bind(_Cell(value_551))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_553 = _roots.keep(local_t2p_l110_ea352cdc7a_551)
                            value_554 = value_553
                        value_555 = _Cell(value_554)
                        _stmt_stack[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeWorkspaceNotification", 110.0, "subscribeWorkspaceNotification", 0.0, "function subscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l111_90fcc95819_556 = _roots.bind(_Cell(value_556))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_558 = _roots.keep(local_t2p_l111_90fcc95819_556)
                            value_559 = value_558
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeWorkspaceNotification", 111.0, "unsubscribeWorkspaceNotification", 0.0, "function unsubscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l112_d2555c70f0_561 = _roots.bind(_Cell(value_561))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = _roots.keep(local_t2p_l112_d2555c70f0_561)
                            value_564 = value_563
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.registerDefaults", 112.0, "registerDefaults", 0.0, "function registerDefaults() { [native code] }", False)
                                local_t2p_l113_2af19f2002_566 = _roots.bind(_Cell(value_566))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_568 = _roots.keep(local_t2p_l113_2af19f2002_566)
                            value_569 = value_568
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getUserDefault", 113.0, "getUserDefault", 0.0, "function getUserDefault() { [native code] }", False)
                                local_t2p_l114_c1b047f1d0_571 = _roots.bind(_Cell(value_571))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_573 = _roots.keep(local_t2p_l114_c1b047f1d0_571)
                            value_574 = value_573
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.setUserDefault", 114.0, "setUserDefault", 0.0, "function setUserDefault() { [native code] }", False)
                                local_t2p_l115_7d3eede67d_576 = _roots.bind(_Cell(value_576))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_578 = _roots.keep(local_t2p_l115_7d3eede67d_576)
                            value_579 = value_578
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.removeUserDefault", 115.0, "removeUserDefault", 0.0, "function removeUserDefault() { [native code] }", False)
                                local_t2p_l116_1b5eaeac14_581 = _roots.bind(_Cell(value_581))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_583 = _roots.keep(local_t2p_l116_1b5eaeac14_581)
                            value_584 = value_583
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isSwipeTrackingFromScrollEventsEnabled", 116.0, "isSwipeTrackingFromScrollEventsEnabled", 0.0, "function isSwipeTrackingFromScrollEventsEnabled() { [native code] }", False)
                                local_t2p_l117_eddef7ff3e_586 = _roots.bind(_Cell(value_586))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_588 = _roots.keep(local_t2p_l117_eddef7ff3e_586)
                            value_589 = value_588
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getEffectiveAppearance", 117.0, "getEffectiveAppearance", 0.0, "function getEffectiveAppearance() { [native code] }", False)
                                local_t2p_l118_0f6ac37989_591 = _roots.bind(_Cell(value_591))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_593 = _roots.keep(local_t2p_l118_0f6ac37989_591)
                            value_594 = value_593
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getSystemColor", 118.0, "getSystemColor", 0.0, "function getSystemColor() { [native code] }", False)
                                local_t2p_l119_ee62bc8e3f_596 = _roots.bind(_Cell(value_596))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_598 = _roots.keep(local_t2p_l119_ee62bc8e3f_596)
                            value_599 = value_598
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.canPromptTouchID", 119.0, "canPromptTouchID", 0.0, "function canPromptTouchID() { [native code] }", False)
                                local_t2p_l120_83e9545801_601 = _roots.bind(_Cell(value_601))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_603 = _roots.keep(local_t2p_l120_83e9545801_601)
                            value_604 = value_603
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.promptTouchID", 120.0, "promptTouchID", 0.0, "function promptTouchID() { [native code] }", False)
                                local_t2p_l121_e79894b9e9_606 = _roots.bind(_Cell(value_606))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_608 = _roots.keep(local_t2p_l121_e79894b9e9_606)
                            value_609 = value_608
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isTrustedAccessibilityClient", 121.0, "isTrustedAccessibilityClient", 0.0, "function isTrustedAccessibilityClient() { [native code] }", False)
                                local_t2p_l122_6062ad4e09_611 = _roots.bind(_Cell(value_611))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_613 = _roots.keep(local_t2p_l122_6062ad4e09_611)
                            value_614 = value_613
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.askForMediaAccess", 122.0, "askForMediaAccess", 0.0, "function askForMediaAccess() { [native code] }", False)
                                local_t2p_l123_b768544202_616 = _roots.bind(_Cell(value_616))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_618 = _roots.keep(local_t2p_l123_b768544202_616)
                            value_619 = value_618
                        value_620 = _Cell(value_619)
                        _stmt_stack[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.accessibilityDisplayShouldReduceTransparency.get", 123.0, "get", 0.0, "()=>(e(),t)", False)
                                local_t2p_l124_90f030d837_621 = _roots.bind(_Cell(value_621))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_623 = _roots.keep(local_t2p_l124_90f030d837_621)
                            value_624 = value_623
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAnimationSettings", 124.0, "getAnimationSettings", 0.0, "function getAnimationSettings() { [native code] }", False)
                                local_t2p_l125_dfc203f750_626 = _roots.bind(_Cell(value_626))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_628 = _roots.keep(local_t2p_l125_dfc203f750_626)
                            value_629 = value_628
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.effectiveAppearance.get", 125.0, "get", 0.0, "()=>e.call(n)", False)
                                local_t2p_l126_a538c967b7_631 = _roots.bind(_Cell(value_631))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_633 = _roots.keep(local_t2p_l126_a538c967b7_631)
                            value_634 = value_633
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.prototype.constructor", 126.0, "SystemPreferences", 0.0, "function SystemPreferences() { [native code] }", True)
                                local_t2p_l127_ca7e0756c7_636 = _roots.bind(_Cell(value_636))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_638 = _roots.keep(local_t2p_l127_ca7e0756c7_636)
                            value_639 = value_638
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l128_3a025aedb1_641 = _roots.bind(_Cell(value_641))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = _roots.keep(local_t2p_l128_3a025aedb1_641)
                            value_644 = value_643
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.resolve", 127.0, "resolve", 0.0, "resolve(...args) {\n    if (args.length === 0 || (args.length === 1 && (args[0] === '' || args[0] === '.'))) {\n      const cwd = posixCwd();\n      if (StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH) {\n        return cwd;\n      }\n    }\n    let resolvedPath = '';\n    let resolvedAbsolute = false;\n\n    for (let i = args.length - 1; i >= 0 && !resolvedAbsolute; i--) {\n      const path = args[i];\n      validateString(path, `paths[${i}]`);\n\n      // Skip empty entries\n      if (path.length === 0) {\n        continue;\n      }\n\n      resolvedPath = `${path}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(path, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    if (!resolvedAbsolute) {\n      const cwd = posixCwd();\n      resolvedPath = `${cwd}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    // At this point the path should be resolved to a full absolute path, but\n    // handle relative paths to be safe (might happen when process.cwd() fails)\n\n    // Normalize the path\n    resolvedPath = normalizeString(resolvedPath, !resolvedAbsolute, '/',\n                                   isPosixPathSeparator);\n\n    if (resolvedAbsolute) {\n      return `/${resolvedPath}`;\n    }\n    return resolvedPath.length > 0 ? resolvedPath : '.';\n  }", False)
                                local_t2p_l129_56603719a4_646 = _roots.bind(_Cell(value_646))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_648 = _roots.keep(local_t2p_l129_56603719a4_646)
                            value_649 = value_648
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.extname", 135.0, "extname", 1.0, "extname(path) {\n    validateString(path, 'path');\n    let startDot = -1;\n    let startPart = 0;\n    let end = -1;\n    let matchedSlash = true;\n    // Track the state of characters (if any) we see before our first dot and\n    // after any path separator we find\n    let preDotState = 0;\n    for (let i = path.length - 1; i >= 0; --i) {\n      const char = path[i];\n      if (char === '/') {\n        // If we reached a path separator that was not part of a set of path\n        // separators at the end of the string, stop now\n        if (!matchedSlash) {\n          startPart = i + 1;\n          break;\n        }\n        continue;\n      }\n      if (end === -1) {\n        // We saw the first non-path separator, mark this as the end of our\n        // extension\n        matchedSlash = false;\n        end = i + 1;\n      }\n      if (char === '.') {\n        // If this is our first dot, mark it as the start of our extension\n        if (startDot === -1)\n          startDot = i;\n        else if (preDotState !== 1)\n          preDotState = 1;\n      } else if (startDot !== -1) {\n        // We saw a non-dot and non-path separator before our dot, so we should\n        // have a good chance at having a non-empty extension\n        preDotState = -1;\n      }\n    }\n\n    if (startDot === -1 ||\n        end === -1 ||\n        // We saw a non-dot character immediately before the dot\n        preDotState === 0 ||\n        // The (right-most) trimmed path component is exactly '..'\n        (preDotState === 1 &&\n         startDot === end - 1 &&\n         startDot === startPart + 1)) {\n      return '';\n    }\n    return StringPrototypeSlice(path, startDot, end);\n  }", False)
                                local_t2p_l130_57da4bd172_651 = _roots.bind(_Cell(value_651))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_653 = _roots.keep(local_t2p_l130_57da4bd172_651)
                            value_654 = value_653
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.get", 141.0, "get href", 0.0, "get href() {\n    // Updates to URLSearchParams are lazily propagated to URL, so we need to check we're in sync.\n    this.#ensureSearchParamsUpdated();\n    return this.#context.href;\n  }", False)
                                local_t2p_l131_8161343142_656 = _roots.bind(_Cell(value_656))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_658 = _roots.keep(local_t2p_l131_8161343142_656)
                            value_659 = value_658
                        value_660 = _Cell(value_659)
                        _stmt_stack[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.set", 142.0, "set href", 1.0, "set href(value) {\n    value = `${value}`;\n    const href = bindingUrl.update(this.#context.href, updateActions.kHref, value);\n    if (!href) { throw new ERR_INVALID_URL(value); }\n    this.#updateContext(href, true);\n  }", False)
                                local_t2p_l132_5f21fb8a24_661 = _roots.bind(_Cell(value_661))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_663 = _roots.keep(local_t2p_l132_5f21fb8a24_661)
                            value_664 = value_663
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.origin.get", 143.0, "get origin", 0.0, "get origin() {\n    const protocol = StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n\n    // Check if scheme_type is not `NOT_SPECIAL`\n    if (this.#context.scheme_type !== 1) {\n      // Check if scheme_type is `FILE`\n      if (this.#context.scheme_type === 6) {\n        return 'null';\n      }\n      return `${protocol}//${this.host}`;\n    }\n\n    if (protocol === 'blob:') {\n      const path = this.pathname;\n      if (path.length > 0) {\n        try {\n          const out = new URL(path);\n          // Only return origin of scheme is `http` or `https`\n          // Otherwise return a new opaque origin (null).\n          if (out.#context.scheme_type === 0 || out.#context.scheme_type === 2) {\n            return `${out.protocol}//${out.host}`;\n          }\n        } catch {\n          // Do nothing.\n        }\n      }\n    }\n\n    return 'null';\n  }", False)
                                local_t2p_l133_93c8fd8dd5_666 = _roots.bind(_Cell(value_666))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_668 = _roots.keep(local_t2p_l133_93c8fd8dd5_666)
                            value_669 = value_668
                        value_670 = _Cell(value_669)
                        _stmt_stack[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.get", 144.0, "get protocol", 0.0, "get protocol() {\n    return StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n  }", False)
                                local_t2p_l134_a802cd0be7_671 = _roots.bind(_Cell(value_671))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_673 = _roots.keep(local_t2p_l134_a802cd0be7_671)
                            value_674 = value_673
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.set", 145.0, "set protocol", 1.0, "set protocol(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kProtocol, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l135_096085a258_676 = _roots.bind(_Cell(value_676))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_678 = _roots.keep(local_t2p_l135_096085a258_676)
                            value_679 = value_678
                        value_680 = _Cell(value_679)
                        _stmt_stack[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.get", 150.0, "get host", 0.0, "get host() {\n    let startsAt = this.#context.host_start;\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    // If we have an empty host, then the space between components.host_end and\n    // components.pathname_start may be occupied by /.\n    if (startsAt === this.#context.host_end) {\n      return '';\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.pathname_start);\n  }", False)
                                local_t2p_l136_ae846fa7aa_681 = _roots.bind(_Cell(value_681))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_683 = _roots.keep(local_t2p_l136_ae846fa7aa_681)
                            value_684 = value_683
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.set", 151.0, "set host", 1.0, "set host(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHost, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l137_81d478ef98_686 = _roots.bind(_Cell(value_686))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_688 = _roots.keep(local_t2p_l137_81d478ef98_686)
                            value_689 = value_688
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.get", 152.0, "get hostname", 0.0, "get hostname() {\n    let startsAt = this.#context.host_start;\n    // host_start might be \"@\" if the URL has credentials\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.host_end);\n  }", False)
                                local_t2p_l138_ca7e7b6362_691 = _roots.bind(_Cell(value_691))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = _roots.keep(local_t2p_l138_ca7e7b6362_691)
                            value_694 = value_693
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.set", 153.0, "set hostname", 1.0, "set hostname(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHostname, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l139_5521bc3a57_696 = _roots.bind(_Cell(value_696))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_698 = _roots.keep(local_t2p_l139_5521bc3a57_696)
                            value_699 = value_698
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Native.reply", 165.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l140_e536a2cffc_701 = _roots.bind(_Cell(value_701))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_703 = _roots.keep(local_t2p_l140_e536a2cffc_701)
                            value_704 = value_703
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        value_706 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705], 141))
                        local_t2p_l141_870182163f_706 = _roots.bind(_Cell(value_706))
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
                    value_708 = _roots.keep(local_t2p_l141_870182163f_706)
                    value_709 = value_708
                _roots.operands[0].append(value_709)
                return value_709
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

def fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf(state):
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf"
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
                                value_1 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "fromPartition", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l142_7614050236_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l142_7614050236_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "fromPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l143_6d81c35155_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l143_6d81c35155_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "defaultSession", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l144_afba9a0f90_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l144_afba9a0f90_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_events", True, True, True, False, "object", False, False, 0.0)
                                local_t2p_l145_0cd52f4c23_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l145_0cd52f4c23_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_eventsCount", True, True, True, False, "number", False, False, 5.0)
                                local_t2p_l146_e0c98ecf34_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l146_e0c98ecf34_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveHost", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l147_f90dc91665_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l147_f90dc91665_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l148_6d4368a803_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l148_6d4368a803_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getCacheSize", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l149_a3697c3e83_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l149_a3697c3e83_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l150_e87f8ce08f_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l150_e87f8ce08f_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l151_9fc4f6207a_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l151_9fc4f6207a_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "flushStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l152_3241db987f_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l152_3241db987f_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l153_32630c5be0_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l153_32630c5be0_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "forceReloadProxyConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l154_d6377fcd0c_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l154_d6377fcd0c_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDownloadPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l155_a896252f35_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l155_a896252f35_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "enableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l156_cfe87aebb9_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l156_cfe87aebb9_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "disableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l157_50fb04dc1b_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l157_50fb04dc1b_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCertificateVerifyProc", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l158_d72a5b5a82_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l158_d72a5b5a82_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l159_6525af1b89_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l159_6525af1b89_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionCheckHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l160_dba3228c45_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l160_dba3228c45_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l161_56399994a4_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l161_56399994a4_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDevicePermissionHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l162_8080691cd2_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l162_8080691cd2_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUSBProtectedClassesHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l163_2b47db7f96_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l163_2b47db7f96_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setBluetoothPairingHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l164_eedf7b2887_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l164_eedf7b2887_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearHostResolverCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l165_e9f40e69ab_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l165_e9f40e69ab_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearAuthCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l166_17780fbaaa_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l166_17780fbaaa_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "allowNTLMCredentialsForDomains", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l167_539316a31d_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l167_539316a31d_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isPersistent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l168_b0cb593167_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l168_b0cb593167_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l169_cfb1510321_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l169_cfb1510321_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l170_ee05324780_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l170_ee05324780_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSSLConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l171_a234491217_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l171_a234491217_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getBlobData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l172_329f1406cf_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l172_329f1406cf_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "downloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l173_06567c6827_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l173_06567c6827_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "createInterruptedDownload", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l174_40543aba3e_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l174_40543aba3e_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "registerPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l175_9a4619eb6b_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l175_9a4619eb6b_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "unregisterPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l176_e12fe5541c_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l176_e12fe5541c_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloadScripts", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l177_6943ff4e80_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l177_6943ff4e80_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryUsageInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l178_3fae759af4_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l178_3fae759af4_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l179_3f91bb9e57_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l179_3f91bb9e57_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l180_1b5db7117d_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l180_1b5db7117d_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCacheForIsolationKey", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l181_d33c509333_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l181_d33c509333_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l182_cadb927072_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l182_cadb927072_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l183_c8ce4b4dfb_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l183_c8ce4b4dfb_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "availableSpellCheckerLanguages", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l184_b59a86a168_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l184_b59a86a168_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerDictionaryDownloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l185_cf50a3ed13_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l185_cf50a3ed13_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "listWordsInSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l186_9ff616a9ae_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l186_9ff616a9ae_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "addWordToSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l187_a8ac76b31e_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l187_a8ac76b31e_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeWordFromSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l188_42f5e9db0d_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l188_42f5e9db0d_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l189_8a5c294126_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l189_8a5c294126_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l190_f685e4f0ec_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l190_f685e4f0ec_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "spellCheckerEnabled", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l191_cb775d94fb_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l191_cb775d94fb_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "preconnect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l192_b4c235048b_251 = _roots.bind(_Cell(value_251))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_253 = _roots.keep(local_t2p_l192_b4c235048b_251)
                            value_254 = value_253
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "closeAllConnections", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l193_447a231ebb_256 = _roots.bind(_Cell(value_256))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = _roots.keep(local_t2p_l193_447a231ebb_256)
                            value_259 = value_258
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getStoragePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l194_cfeac37c04_261 = _roots.bind(_Cell(value_261))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_263 = _roots.keep(local_t2p_l194_cfeac37c04_261)
                            value_264 = value_263
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCodeCachePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l195_c327a541d6_266 = _roots.bind(_Cell(value_266))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_268 = _roots.keep(local_t2p_l195_c327a541d6_266)
                            value_269 = value_268
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCodeCaches", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l196_c7afb23433_271 = _roots.bind(_Cell(value_271))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _roots.keep(local_t2p_l196_c7afb23433_271)
                            value_274 = value_273
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l197_205f8a75d2_276 = _roots.bind(_Cell(value_276))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_278 = _roots.keep(local_t2p_l197_205f8a75d2_276)
                            value_279 = value_278
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "cookies", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l198_da5bf2b888_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l198_da5bf2b888_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "extensions", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l199_7c77063e68_286 = _roots.bind(_Cell(value_286))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_288 = _roots.keep(local_t2p_l199_7c77063e68_286)
                            value_289 = value_288
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "netLog", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l200_41909c15b8_291 = _roots.bind(_Cell(value_291))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_293 = _roots.keep(local_t2p_l200_41909c15b8_291)
                            value_294 = value_293
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "protocol", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l201_6cec617665_296 = _roots.bind(_Cell(value_296))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_298 = _roots.keep(local_t2p_l201_6cec617665_296)
                            value_299 = value_298
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "serviceWorkers", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l202_29620d5fd4_301 = _roots.bind(_Cell(value_301))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = _roots.keep(local_t2p_l202_29620d5fd4_301)
                            value_304 = value_303
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "webRequest", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l203_4e0e49947a_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l203_4e0e49947a_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "storagePath", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l204_5d2babe075_311 = _roots.bind(_Cell(value_311))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_313 = _roots.keep(local_t2p_l204_5d2babe075_311)
                            value_314 = value_313
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l205_1523613f66_316 = _roots.bind(_Cell(value_316))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_318 = _roots.keep(local_t2p_l205_1523613f66_316)
                            value_319 = value_318
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_init", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l206_5d7f623191_321 = _roots.bind(_Cell(value_321))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_323 = _roots.keep(local_t2p_l206_5d7f623191_321)
                            value_324 = value_323
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "fetch", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l207_f203ca8f52_326 = _roots.bind(_Cell(value_326))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_328 = _roots.keep(local_t2p_l207_f203ca8f52_326)
                            value_329 = value_328
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l208_22c452a454_331 = _roots.bind(_Cell(value_331))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_333 = _roots.keep(local_t2p_l208_22c452a454_331)
                            value_334 = value_333
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l209_724b6680cc_336 = _roots.bind(_Cell(value_336))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_338 = _roots.keep(local_t2p_l209_724b6680cc_336)
                            value_339 = value_338
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l210_0f00f135c2_341 = _roots.bind(_Cell(value_341))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_343 = _roots.keep(local_t2p_l210_0f00f135c2_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getAllExtensions", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l211_804722c2e7_346 = _roots.bind(_Cell(value_346))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = _roots.keep(local_t2p_l211_804722c2e7_346)
                            value_349 = value_348
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l212_c44a312e45_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_353 = _roots.keep(local_t2p_l212_c44a312e45_351)
                            value_354 = value_353
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "loadExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l213_82c75efeee_356 = _roots.bind(_Cell(value_356))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = _roots.keep(local_t2p_l213_82c75efeee_356)
                            value_359 = value_358
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l214_0cab2ba1c0_361 = _roots.bind(_Cell(value_361))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_363 = _roots.keep(local_t2p_l214_0cab2ba1c0_361)
                            value_364 = value_363
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l215_d22d0faa12_366 = _roots.bind(_Cell(value_366))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_368 = _roots.keep(local_t2p_l215_d22d0faa12_366)
                            value_369 = value_368
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l216_8c17a7d239_371 = _roots.bind(_Cell(value_371))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_373 = _roots.keep(local_t2p_l216_8c17a7d239_371)
                            value_374 = value_373
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l217_b4ca42f6f8_376 = _roots.bind(_Cell(value_376))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_378 = _roots.keep(local_t2p_l217_b4ca42f6f8_376)
                            value_379 = value_378
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l218_d0778f7314_381 = _roots.bind(_Cell(value_381))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_383 = _roots.keep(local_t2p_l218_d0778f7314_381)
                            value_384 = value_383
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "get", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l219_02df5149c4_386 = _roots.bind(_Cell(value_386))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_388 = _roots.keep(local_t2p_l219_02df5149c4_386)
                            value_389 = value_388
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "remove", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l220_e44eb8cb0e_391 = _roots.bind(_Cell(value_391))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_393 = _roots.keep(local_t2p_l220_e44eb8cb0e_391)
                            value_394 = value_393
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "set", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l221_d6c300ab65_396 = _roots.bind(_Cell(value_396))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = _roots.keep(local_t2p_l221_d6c300ab65_396)
                            value_399 = value_398
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "flushStore", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l222_6f0d581dde_401 = _roots.bind(_Cell(value_401))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_403 = _roots.keep(local_t2p_l222_6f0d581dde_401)
                            value_404 = value_403
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l223_5ab93ccfa9_406 = _roots.bind(_Cell(value_406))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_408 = _roots.keep(local_t2p_l223_5ab93ccfa9_406)
                            value_409 = value_408
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l224_cf6aece5de_411 = _roots.bind(_Cell(value_411))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_413 = _roots.keep(local_t2p_l224_cf6aece5de_411)
                            value_414 = value_413
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l225_a8efe57cb0_416 = _roots.bind(_Cell(value_416))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_418 = _roots.keep(local_t2p_l225_a8efe57cb0_416)
                            value_419 = value_418
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l226_6c9e9c148d_421 = _roots.bind(_Cell(value_421))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_423 = _roots.keep(local_t2p_l226_6c9e9c148d_421)
                            value_424 = value_423
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l227_2d4d13c241_426 = _roots.bind(_Cell(value_426))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_428 = _roots.keep(local_t2p_l227_2d4d13c241_426)
                            value_429 = value_428
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRequest", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l228_6a7fb1bc94_431 = _roots.bind(_Cell(value_431))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_433 = _roots.keep(local_t2p_l228_6a7fb1bc94_431)
                            value_434 = value_433
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l229_5aaa784563_436 = _roots.bind(_Cell(value_436))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_438 = _roots.keep(local_t2p_l229_5aaa784563_436)
                            value_439 = value_438
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onHeadersReceived", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l230_8e22a7c75d_441 = _roots.bind(_Cell(value_441))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_443 = _roots.keep(local_t2p_l230_8e22a7c75d_441)
                            value_444 = value_443
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l231_a364d5672e_446 = _roots.bind(_Cell(value_446))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_448 = _roots.keep(local_t2p_l231_a364d5672e_446)
                            value_449 = value_448
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRedirect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l232_30d45adcf1_451 = _roots.bind(_Cell(value_451))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_453 = _roots.keep(local_t2p_l232_30d45adcf1_451)
                            value_454 = value_453
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onResponseStarted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l233_e0ea624ee3_456 = _roots.bind(_Cell(value_456))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_458 = _roots.keep(local_t2p_l233_e0ea624ee3_456)
                            value_459 = value_458
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onErrorOccurred", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l234_99f8724dff_461 = _roots.bind(_Cell(value_461))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_463 = _roots.keep(local_t2p_l234_99f8724dff_461)
                            value_464 = value_463
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onCompleted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l235_26c22d455c_466 = _roots.bind(_Cell(value_466))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_468 = _roots.keep(local_t2p_l235_26c22d455c_466)
                            value_469 = value_468
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l236_fe30b3e5b5_471 = _roots.bind(_Cell(value_471))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_473 = _roots.keep(local_t2p_l236_fe30b3e5b5_471)
                            value_474 = value_473
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l237_c486ecb3d7_476 = _roots.bind(_Cell(value_476))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_478 = _roots.keep(local_t2p_l237_c486ecb3d7_476)
                            value_479 = value_478
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l238_82cc8a8f4f_481 = _roots.bind(_Cell(value_481))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_483 = _roots.keep(local_t2p_l238_82cc8a8f4f_481)
                            value_484 = value_483
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l239_4a1fc9c484_486 = _roots.bind(_Cell(value_486))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_488 = _roots.keep(local_t2p_l239_4a1fc9c484_486)
                            value_489 = value_488
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l240_b2de68daa3_491 = _roots.bind(_Cell(value_491))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_493 = _roots.keep(local_t2p_l240_b2de68daa3_491)
                            value_494 = value_493
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l241_ea025e53d8_496 = _roots.bind(_Cell(value_496))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_498 = _roots.keep(local_t2p_l241_ea025e53d8_496)
                            value_499 = value_498
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l242_b6edf2537f_501 = _roots.bind(_Cell(value_501))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_503 = _roots.keep(local_t2p_l242_b6edf2537f_501)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "hasOwnProperty", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l243_ca8ea9adc4_506 = _roots.bind(_Cell(value_506))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_508 = _roots.keep(local_t2p_l243_ca8ea9adc4_506)
                            value_509 = value_508
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l244_a1c0e986e2_511 = _roots.bind(_Cell(value_511))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_513 = _roots.keep(local_t2p_l244_a1c0e986e2_511)
                            value_514 = value_513
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l245_2dbae27358_516 = _roots.bind(_Cell(value_516))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_518 = _roots.keep(local_t2p_l245_2dbae27358_516)
                            value_519 = value_518
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "isPrototypeOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l246_0cb76d6b74_521 = _roots.bind(_Cell(value_521))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_523 = _roots.keep(local_t2p_l246_0cb76d6b74_521)
                            value_524 = value_523
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "propertyIsEnumerable", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l247_8ba40fafca_526 = _roots.bind(_Cell(value_526))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_528 = _roots.keep(local_t2p_l247_8ba40fafca_526)
                            value_529 = value_528
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l248_babe08786a_531 = _roots.bind(_Cell(value_531))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_533 = _roots.keep(local_t2p_l248_babe08786a_531)
                            value_534 = value_533
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "valueOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l249_fdaedc4341_536 = _roots.bind(_Cell(value_536))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_538 = _roots.keep(local_t2p_l249_fdaedc4341_536)
                            value_539 = value_538
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__proto__", False, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l250_56655f14ae_541 = _roots.bind(_Cell(value_541))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_543 = _roots.keep(local_t2p_l250_56655f14ae_541)
                            value_544 = value_543
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toLocaleString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l251_ee109d0e5e_546 = _roots.bind(_Cell(value_546))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_548 = _roots.keep(local_t2p_l251_ee109d0e5e_546)
                            value_549 = value_548
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAccentColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l252_8ef0626be3_551 = _roots.bind(_Cell(value_551))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_553 = _roots.keep(local_t2p_l252_8ef0626be3_551)
                            value_554 = value_553
                        value_555 = _Cell(value_554)
                        _stmt_stack[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l253_976a7ba71d_556 = _roots.bind(_Cell(value_556))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_558 = _roots.keep(local_t2p_l253_976a7ba71d_556)
                            value_559 = value_558
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getMediaAccessStatus", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l254_9eb1c5a67d_561 = _roots.bind(_Cell(value_561))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = _roots.keep(local_t2p_l254_9eb1c5a67d_561)
                            value_564 = value_563
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l255_f3b5395029_566 = _roots.bind(_Cell(value_566))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_568 = _roots.keep(local_t2p_l255_f3b5395029_566)
                            value_569 = value_568
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l256_f6bd75e590_571 = _roots.bind(_Cell(value_571))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_573 = _roots.keep(local_t2p_l256_f6bd75e590_571)
                            value_574 = value_573
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l257_5f50f1db47_576 = _roots.bind(_Cell(value_576))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_578 = _roots.keep(local_t2p_l257_5f50f1db47_576)
                            value_579 = value_578
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l258_e93f55970c_581 = _roots.bind(_Cell(value_581))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_583 = _roots.keep(local_t2p_l258_e93f55970c_581)
                            value_584 = value_583
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l259_a965fa378c_586 = _roots.bind(_Cell(value_586))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_588 = _roots.keep(local_t2p_l259_a965fa378c_586)
                            value_589 = value_588
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l260_14554628c3_591 = _roots.bind(_Cell(value_591))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_593 = _roots.keep(local_t2p_l260_14554628c3_591)
                            value_594 = value_593
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l261_2cf8e99793_596 = _roots.bind(_Cell(value_596))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_598 = _roots.keep(local_t2p_l261_2cf8e99793_596)
                            value_599 = value_598
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l262_1a84a42345_601 = _roots.bind(_Cell(value_601))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_603 = _roots.keep(local_t2p_l262_1a84a42345_601)
                            value_604 = value_603
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l263_8a9df07565_606 = _roots.bind(_Cell(value_606))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_608 = _roots.keep(local_t2p_l263_8a9df07565_606)
                            value_609 = value_608
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "registerDefaults", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l264_f5e4a8caf5_611 = _roots.bind(_Cell(value_611))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_613 = _roots.keep(local_t2p_l264_f5e4a8caf5_611)
                            value_614 = value_613
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l265_b22032509d_616 = _roots.bind(_Cell(value_616))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_618 = _roots.keep(local_t2p_l265_b22032509d_616)
                            value_619 = value_618
                        value_620 = _Cell(value_619)
                        _stmt_stack[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "setUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l266_fee92970db_621 = _roots.bind(_Cell(value_621))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_623 = _roots.keep(local_t2p_l266_fee92970db_621)
                            value_624 = value_623
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "removeUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l267_652bd99482_626 = _roots.bind(_Cell(value_626))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_628 = _roots.keep(local_t2p_l267_652bd99482_626)
                            value_629 = value_628
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isSwipeTrackingFromScrollEventsEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l268_7121389634_631 = _roots.bind(_Cell(value_631))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_633 = _roots.keep(local_t2p_l268_7121389634_631)
                            value_634 = value_633
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getEffectiveAppearance", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l269_2fffba3d24_636 = _roots.bind(_Cell(value_636))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_638 = _roots.keep(local_t2p_l269_2fffba3d24_636)
                            value_639 = value_638
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getSystemColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l270_e75ef8568a_641 = _roots.bind(_Cell(value_641))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = _roots.keep(local_t2p_l270_e75ef8568a_641)
                            value_644 = value_643
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "canPromptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l271_bf8de92c10_646 = _roots.bind(_Cell(value_646))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_648 = _roots.keep(local_t2p_l271_bf8de92c10_646)
                            value_649 = value_648
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "promptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l272_de3e04135b_651 = _roots.bind(_Cell(value_651))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_653 = _roots.keep(local_t2p_l272_de3e04135b_651)
                            value_654 = value_653
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isTrustedAccessibilityClient", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l273_599ca134c8_656 = _roots.bind(_Cell(value_656))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_658 = _roots.keep(local_t2p_l273_599ca134c8_656)
                            value_659 = value_658
                        value_660 = _Cell(value_659)
                        _stmt_stack[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "askForMediaAccess", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l274_814c01004e_661 = _roots.bind(_Cell(value_661))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_663 = _roots.keep(local_t2p_l274_814c01004e_661)
                            value_664 = value_663
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "accessibilityDisplayShouldReduceTransparency", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l275_13f950b6f8_666 = _roots.bind(_Cell(value_666))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_668 = _roots.keep(local_t2p_l275_13f950b6f8_666)
                            value_669 = value_668
                        value_670 = _Cell(value_669)
                        _stmt_stack[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAnimationSettings", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l276_55f02fefb6_671 = _roots.bind(_Cell(value_671))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_673 = _roots.keep(local_t2p_l276_55f02fefb6_671)
                            value_674 = value_673
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "effectiveAppearance", False, False, False, True, "undefined", True, False, 0.0)
                                local_t2p_l277_0aa4415d08_676 = _roots.bind(_Cell(value_676))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_678 = _roots.keep(local_t2p_l277_0aa4415d08_676)
                            value_679 = value_678
                        value_680 = _Cell(value_679)
                        _stmt_stack[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l278_ed361bf816_681 = _roots.bind(_Cell(value_681))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_683 = _roots.keep(local_t2p_l278_ed361bf816_681)
                            value_684 = value_683
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l279_6d31a1df08_686 = _roots.bind(_Cell(value_686))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_688 = _roots.keep(local_t2p_l279_6d31a1df08_686)
                            value_689 = value_688
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l280_ccb2842d97_691 = _roots.bind(_Cell(value_691))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = _roots.keep(local_t2p_l280_ccb2842d97_691)
                            value_694 = value_693
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l281_864fd093f5_696 = _roots.bind(_Cell(value_696))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_698 = _roots.keep(local_t2p_l281_864fd093f5_696)
                            value_699 = value_698
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l282_eccd916f33_701 = _roots.bind(_Cell(value_701))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_703 = _roots.keep(local_t2p_l282_eccd916f33_701)
                            value_704 = value_703
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        with _roots.heap.scope_context:
                            try:
                                value_706 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "resolve", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l283_a60f7df81f_706 = _roots.bind(_Cell(value_706))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_708 = _roots.keep(local_t2p_l283_a60f7df81f_706)
                            value_709 = value_708
                        value_710 = _Cell(value_709)
                        _stmt_stack[-1].append(value_710)
                        with _roots.heap.scope_context:
                            try:
                                value_711 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "extname", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l284_dfa7d30a39_711 = _roots.bind(_Cell(value_711))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_713 = _roots.keep(local_t2p_l284_dfa7d30a39_711)
                            value_714 = value_713
                        value_715 = _Cell(value_714)
                        _stmt_stack[-1].append(value_715)
                        with _roots.heap.scope_context:
                            try:
                                value_716 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "sep", True, True, True, False, "string", False, False, 0.0)
                                local_t2p_l285_2425caa580_716 = _roots.bind(_Cell(value_716))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_718 = _roots.keep(local_t2p_l285_2425caa580_716)
                            value_719 = value_718
                        value_720 = _Cell(value_719)
                        _stmt_stack[-1].append(value_720)
                        with _roots.heap.scope_context:
                            try:
                                value_721 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "href", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l286_8dc26dbca8_721 = _roots.bind(_Cell(value_721))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_723 = _roots.keep(local_t2p_l286_8dc26dbca8_721)
                            value_724 = value_723
                        value_725 = _Cell(value_724)
                        _stmt_stack[-1].append(value_725)
                        with _roots.heap.scope_context:
                            try:
                                value_726 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "origin", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l287_01dde00aec_726 = _roots.bind(_Cell(value_726))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_728 = _roots.keep(local_t2p_l287_01dde00aec_726)
                            value_729 = value_728
                        value_730 = _Cell(value_729)
                        _stmt_stack[-1].append(value_730)
                        with _roots.heap.scope_context:
                            try:
                                value_731 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "protocol", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l288_8122bdc4d3_731 = _roots.bind(_Cell(value_731))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_733 = _roots.keep(local_t2p_l288_8122bdc4d3_731)
                            value_734 = value_733
                        value_735 = _Cell(value_734)
                        _stmt_stack[-1].append(value_735)
                        with _roots.heap.scope_context:
                            try:
                                value_736 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "host", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l289_4cb4af9464_736 = _roots.bind(_Cell(value_736))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_738 = _roots.keep(local_t2p_l289_4cb4af9464_736)
                            value_739 = value_738
                        value_740 = _Cell(value_739)
                        _stmt_stack[-1].append(value_740)
                        with _roots.heap.scope_context:
                            try:
                                value_741 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "hostname", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l290_3751000242_741 = _roots.bind(_Cell(value_741))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_743 = _roots.keep(local_t2p_l290_3751000242_741)
                            value_744 = value_743
                        value_745 = _Cell(value_744)
                        _stmt_stack[-1].append(value_745)
                        value_746 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705, value_710, value_715, value_720, value_725, value_730, value_735, value_740, value_745], 149))
                        local_t2p_l291_5809a249c8_746 = _roots.bind(_Cell(value_746))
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
                    value_748 = _roots.keep(local_t2p_l291_5809a249c8_746)
                    value_749 = value_748
                _roots.operands[0].append(value_749)
                return value_749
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

def fn_t2p_rt_electron_session_metadata_ts_t2p__d504c7898f(state) -> None:
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_t2p__d504c7898f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
