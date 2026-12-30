# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637333635373337333639366636653566366436353734363136343631373436313566373437335f73346137333533363537333733363936663665353037323666373036353732373437393566333133373338"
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
                                local_t2p_l21985_c3fa961411_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l21985_c3fa961411_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.fromPath", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21986_45a8ae7126_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l21986_45a8ae7126_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.defaultSession.get", 2.0, "get defaultSession", 0.0, "get defaultSession(){return a(\"\")}", False)
                                local_t2p_l21987_7e4c7b31dd_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l21987_7e4c7b31dd_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveHost", 3.0, "resolveHost", 0.0, "function resolveHost() { [native code] }", False)
                                local_t2p_l21988_1ec01bc14c_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l21988_1ec01bc14c_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveProxy", 4.0, "resolveProxy", 0.0, "function resolveProxy() { [native code] }", False)
                                local_t2p_l21989_435635c5f0_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l21989_435635c5f0_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getCacheSize", 5.0, "getCacheSize", 0.0, "function getCacheSize() { [native code] }", False)
                                local_t2p_l21990_9fbd2f5ec4_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l21990_9fbd2f5ec4_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCache", 6.0, "clearCache", 0.0, "function clearCache() { [native code] }", False)
                                local_t2p_l21991_bb4db9341b_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l21991_bb4db9341b_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearStorageData", 7.0, "clearStorageData", 0.0, "function clearStorageData() { [native code] }", False)
                                local_t2p_l21992_7909798336_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l21992_7909798336_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.flushStorageData", 8.0, "flushStorageData", 0.0, "function flushStorageData() { [native code] }", False)
                                local_t2p_l21993_2c6f4134b0_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l21993_2c6f4134b0_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setProxy", 9.0, "setProxy", 0.0, "function setProxy() { [native code] }", False)
                                local_t2p_l21994_19cee5a041_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l21994_19cee5a041_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.forceReloadProxyConfig", 10.0, "forceReloadProxyConfig", 0.0, "function forceReloadProxyConfig() { [native code] }", False)
                                local_t2p_l21995_1f807ca499_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l21995_1f807ca499_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDownloadPath", 11.0, "setDownloadPath", 0.0, "function setDownloadPath() { [native code] }", False)
                                local_t2p_l21996_9b0f24b048_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l21996_9b0f24b048_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.enableNetworkEmulation", 12.0, "enableNetworkEmulation", 0.0, "function enableNetworkEmulation() { [native code] }", False)
                                local_t2p_l21997_3f2c40b3de_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l21997_3f2c40b3de_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.disableNetworkEmulation", 13.0, "disableNetworkEmulation", 0.0, "function disableNetworkEmulation() { [native code] }", False)
                                local_t2p_l21998_93b6daf1b2_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l21998_93b6daf1b2_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCertificateVerifyProc", 14.0, "setCertificateVerifyProc", 0.0, "function setCertificateVerifyProc() { [native code] }", False)
                                local_t2p_l21999_30a6ed942c_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l21999_30a6ed942c_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionRequestHandler", 15.0, "setPermissionRequestHandler", 0.0, "function setPermissionRequestHandler() { [native code] }", False)
                                local_t2p_l22000_2ac28f94aa_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l22000_2ac28f94aa_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionCheckHandler", 16.0, "setPermissionCheckHandler", 0.0, "function setPermissionCheckHandler() { [native code] }", False)
                                local_t2p_l22001_b7f2941ee2_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l22001_b7f2941ee2_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._setDisplayMediaRequestHandler", 17.0, "_setDisplayMediaRequestHandler", 0.0, "function _setDisplayMediaRequestHandler() { [native code] }", False)
                                local_t2p_l22002_2892ae8a85_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l22002_2892ae8a85_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDevicePermissionHandler", 18.0, "setDevicePermissionHandler", 0.0, "function setDevicePermissionHandler() { [native code] }", False)
                                local_t2p_l22003_a314dc4e3a_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l22003_a314dc4e3a_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUSBProtectedClassesHandler", 19.0, "setUSBProtectedClassesHandler", 0.0, "function setUSBProtectedClassesHandler() { [native code] }", False)
                                local_t2p_l22004_611e860d63_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l22004_611e860d63_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setBluetoothPairingHandler", 20.0, "setBluetoothPairingHandler", 0.0, "function setBluetoothPairingHandler() { [native code] }", False)
                                local_t2p_l22005_20a173ae1e_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l22005_20a173ae1e_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearHostResolverCache", 21.0, "clearHostResolverCache", 0.0, "function clearHostResolverCache() { [native code] }", False)
                                local_t2p_l22006_480d88a0b6_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l22006_480d88a0b6_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearAuthCache", 22.0, "clearAuthCache", 0.0, "function clearAuthCache() { [native code] }", False)
                                local_t2p_l22007_2b3213f170_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l22007_2b3213f170_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.allowNTLMCredentialsForDomains", 23.0, "allowNTLMCredentialsForDomains", 0.0, "function allowNTLMCredentialsForDomains() { [native code] }", False)
                                local_t2p_l22008_0c092a683c_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l22008_0c092a683c_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isPersistent", 24.0, "isPersistent", 0.0, "function isPersistent() { [native code] }", False)
                                local_t2p_l22009_c9139fa0bf_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l22009_c9139fa0bf_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUserAgent", 25.0, "setUserAgent", 0.0, "function setUserAgent() { [native code] }", False)
                                local_t2p_l22010_1e97726924_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l22010_1e97726924_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getUserAgent", 26.0, "getUserAgent", 0.0, "function getUserAgent() { [native code] }", False)
                                local_t2p_l22011_49ebeab1d8_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l22011_49ebeab1d8_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSSLConfig", 27.0, "setSSLConfig", 0.0, "function setSSLConfig() { [native code] }", False)
                                local_t2p_l22012_a7f1da7686_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l22012_a7f1da7686_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getBlobData", 28.0, "getBlobData", 0.0, "function getBlobData() { [native code] }", False)
                                local_t2p_l22013_f07ef0c622_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l22013_f07ef0c622_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.downloadURL", 29.0, "downloadURL", 0.0, "function downloadURL() { [native code] }", False)
                                local_t2p_l22014_ac521e79cc_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l22014_ac521e79cc_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.createInterruptedDownload", 30.0, "createInterruptedDownload", 0.0, "function createInterruptedDownload() { [native code] }", False)
                                local_t2p_l22015_26127f0e48_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l22015_26127f0e48_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.registerPreloadScript", 31.0, "registerPreloadScript", 0.0, "function registerPreloadScript() { [native code] }", False)
                                local_t2p_l22016_00caaad1ea_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l22016_00caaad1ea_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.unregisterPreloadScript", 32.0, "unregisterPreloadScript", 0.0, "function unregisterPreloadScript() { [native code] }", False)
                                local_t2p_l22017_67ef2d36d3_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l22017_67ef2d36d3_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloadScripts", 33.0, "getPreloadScripts", 0.0, "function getPreloadScripts() { [native code] }", False)
                                local_t2p_l22018_ee156ac174_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l22018_ee156ac174_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryUsageInfo", 34.0, "getSharedDictionaryUsageInfo", 0.0, "function getSharedDictionaryUsageInfo() { [native code] }", False)
                                local_t2p_l22019_96181d47d4_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l22019_96181d47d4_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryInfo", 35.0, "getSharedDictionaryInfo", 0.0, "function getSharedDictionaryInfo() { [native code] }", False)
                                local_t2p_l22020_08ed7afe3f_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l22020_08ed7afe3f_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCache", 36.0, "clearSharedDictionaryCache", 0.0, "function clearSharedDictionaryCache() { [native code] }", False)
                                local_t2p_l22021_4bffd07885_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l22021_4bffd07885_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCacheForIsolationKey", 37.0, "clearSharedDictionaryCacheForIsolationKey", 0.0, "function clearSharedDictionaryCacheForIsolationKey() { [native code] }", False)
                                local_t2p_l22022_62cb7f2551_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l22022_62cb7f2551_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSpellCheckerLanguages", 38.0, "getSpellCheckerLanguages", 0.0, "function getSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l22023_f663d37b78_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l22023_f663d37b78_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerLanguages", 39.0, "setSpellCheckerLanguages", 0.0, "function setSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l22024_c68d75b253_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l22024_c68d75b253_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.availableSpellCheckerLanguages.get", 40.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22025_323cdc5c06_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l22025_323cdc5c06_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerDictionaryDownloadURL", 41.0, "setSpellCheckerDictionaryDownloadURL", 0.0, "function setSpellCheckerDictionaryDownloadURL() { [native code] }", False)
                                local_t2p_l22026_d1864dd8f7_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l22026_d1864dd8f7_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.listWordsInSpellCheckerDictionary", 42.0, "listWordsInSpellCheckerDictionary", 0.0, "function listWordsInSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l22027_7574148a6c_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l22027_7574148a6c_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.addWordToSpellCheckerDictionary", 43.0, "addWordToSpellCheckerDictionary", 0.0, "function addWordToSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l22028_51fc709c38_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l22028_51fc709c38_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeWordFromSpellCheckerDictionary", 44.0, "removeWordFromSpellCheckerDictionary", 0.0, "function removeWordFromSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l22029_01ed401995_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l22029_01ed401995_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerEnabled", 45.0, "setSpellCheckerEnabled", 0.0, "function setSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l22030_ca36e0146d_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l22030_ca36e0146d_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isSpellCheckerEnabled", 46.0, "isSpellCheckerEnabled", 0.0, "function isSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l22031_a54e3a5181_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l22031_a54e3a5181_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.get", 47.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22032_536d04547f_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l22032_536d04547f_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.set", 48.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22033_996f2a7136_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l22033_996f2a7136_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.preconnect", 49.0, "preconnect", 0.0, "function preconnect() { [native code] }", False)
                                local_t2p_l22034_873e97ab98_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l22034_873e97ab98_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.closeAllConnections", 50.0, "closeAllConnections", 0.0, "function closeAllConnections() { [native code] }", False)
                                local_t2p_l22035_0ce3ff8a4b_251 = _roots.bind(_Cell(value_251))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_253 = _roots.keep(local_t2p_l22035_0ce3ff8a4b_251)
                            value_254 = value_253
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getStoragePath", 51.0, "getStoragePath", 0.0, "function getStoragePath() { [native code] }", False)
                                local_t2p_l22036_63166b5f0f_256 = _roots.bind(_Cell(value_256))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = _roots.keep(local_t2p_l22036_63166b5f0f_256)
                            value_259 = value_258
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCodeCachePath", 52.0, "setCodeCachePath", 0.0, "function setCodeCachePath() { [native code] }", False)
                                local_t2p_l22037_b2c1e40343_261 = _roots.bind(_Cell(value_261))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_263 = _roots.keep(local_t2p_l22037_b2c1e40343_261)
                            value_264 = value_263
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCodeCaches", 53.0, "clearCodeCaches", 0.0, "function clearCodeCaches() { [native code] }", False)
                                local_t2p_l22038_6a98f31530_266 = _roots.bind(_Cell(value_266))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_268 = _roots.keep(local_t2p_l22038_6a98f31530_266)
                            value_269 = value_268
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearData", 54.0, "clearData", 0.0, "function clearData() { [native code] }", False)
                                local_t2p_l22039_e756fcc746_271 = _roots.bind(_Cell(value_271))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _roots.keep(local_t2p_l22039_e756fcc746_271)
                            value_274 = value_273
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.cookies.get", 55.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22040_50d1d97348_276 = _roots.bind(_Cell(value_276))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_278 = _roots.keep(local_t2p_l22040_50d1d97348_276)
                            value_279 = value_278
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.extensions.get", 56.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22041_f95a7cd357_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l22041_f95a7cd357_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.netLog.get", 57.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22042_cb9b97a0e9_286 = _roots.bind(_Cell(value_286))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_288 = _roots.keep(local_t2p_l22042_cb9b97a0e9_286)
                            value_289 = value_288
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.protocol.get", 58.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22043_b8f6b97ac7_291 = _roots.bind(_Cell(value_291))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_293 = _roots.keep(local_t2p_l22043_b8f6b97ac7_291)
                            value_294 = value_293
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.serviceWorkers.get", 59.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22044_4ddcef1533_296 = _roots.bind(_Cell(value_296))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_298 = _roots.keep(local_t2p_l22044_4ddcef1533_296)
                            value_299 = value_298
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.webRequest.get", 60.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22045_03bcd5ce16_301 = _roots.bind(_Cell(value_301))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = _roots.keep(local_t2p_l22045_03bcd5ce16_301)
                            value_304 = value_303
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.storagePath.get", 61.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l22046_d3de0634f8_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l22046_d3de0634f8_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.constructor", 62.0, "Session", 0.0, "function Session() { [native code] }", True)
                                local_t2p_l22047_4d82f97710_311 = _roots.bind(_Cell(value_311))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_313 = _roots.keep(local_t2p_l22047_4d82f97710_311)
                            value_314 = value_313
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._init", 63.0, "", 0.0, "function(){if((0,n.addIpcDispatchListeners)(this),this.extensions){const rerouteExtensionEvent=e=>{const t=s.warnOnce(`${e} event`,`session.extensions ${e} event`);this.extensions.on(e,(...r)=>{0!==this.listenerCount(e)&&(t(),this.emit(e,...r))})};rerouteExtensionEvent(\"extension-loaded\"),rerouteExtensionEvent(\"extension-unloaded\"),rerouteExtensionEvent(\"extension-ready\")}}", True)
                                local_t2p_l22048_5e711993f3_316 = _roots.bind(_Cell(value_316))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_318 = _roots.keep(local_t2p_l22048_5e711993f3_316)
                            value_319 = value_318
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.fetch", 64.0, "", 2.0, "function(e,t){return(0,o.fetchWithSession)(e,t,this,i.net.request)}", True)
                                local_t2p_l22049_4501238418_321 = _roots.bind(_Cell(value_321))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_323 = _roots.keep(local_t2p_l22049_4501238418_321)
                            value_324 = value_323
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDisplayMediaRequestHandler", 65.0, "", 2.0, "function(e,t){if(!e)return this._setDisplayMediaRequestHandler(e,t);this._setDisplayMediaRequestHandler(async(r,o)=>t&&t.useSystemPicker&&d()?o({video:p}):e(r,o),t)}", True)
                                local_t2p_l22050_11f0dcf205_326 = _roots.bind(_Cell(value_326))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_328 = _roots.keep(local_t2p_l22050_11f0dcf205_326)
                            value_329 = value_328
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloads", 66.0, "", 0.0, "function(){return h(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).map(e=>e.filePath)}", True)
                                local_t2p_l22051_f7b7180c89_331 = _roots.bind(_Cell(value_331))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_333 = _roots.keep(local_t2p_l22051_f7b7180c89_331)
                            value_334 = value_333
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPreloads", 67.0, "", 1.0, "function(e){f(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).forEach(e=>{this.unregisterPreloadScript(e.id)}),e.map(e=>({type:\"frame\",filePath:e,_deprecated:!0})).forEach(e=>{this.registerPreloadScript(e)})}", True)
                                local_t2p_l22052_35179ad625_336 = _roots.bind(_Cell(value_336))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_338 = _roots.keep(local_t2p_l22052_35179ad625_336)
                            value_339 = value_338
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getAllExtensions", 68.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l22053_6370dd1d36_341 = _roots.bind(_Cell(value_341))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_343 = _roots.keep(local_t2p_l22053_6370dd1d36_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getExtension", 69.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l22054_b57ac8299f_346 = _roots.bind(_Cell(value_346))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = _roots.keep(local_t2p_l22054_b57ac8299f_346)
                            value_349 = value_348
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.loadExtension", 70.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l22055_778339eb72_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_353 = _roots.keep(local_t2p_l22055_778339eb72_351)
                            value_354 = value_353
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeExtension", 71.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l22056_d65c974888_356 = _roots.bind(_Cell(value_356))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = _roots.keep(local_t2p_l22056_d65c974888_356)
                            value_359 = value_358
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22057_5e8ab7b512_361 = _roots.bind(_Cell(value_361))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_363 = _roots.keep(local_t2p_l22057_5e8ab7b512_361)
                            value_364 = value_363
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.get", 73.0, "get", 0.0, "function get() { [native code] }", False)
                                local_t2p_l22058_f6eebdb8f4_366 = _roots.bind(_Cell(value_366))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_368 = _roots.keep(local_t2p_l22058_f6eebdb8f4_366)
                            value_369 = value_368
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.remove", 74.0, "remove", 0.0, "function remove() { [native code] }", False)
                                local_t2p_l22059_a1737da1b2_371 = _roots.bind(_Cell(value_371))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_373 = _roots.keep(local_t2p_l22059_a1737da1b2_371)
                            value_374 = value_373
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.set", 75.0, "set", 0.0, "function set() { [native code] }", False)
                                local_t2p_l22060_d64f894227_376 = _roots.bind(_Cell(value_376))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_378 = _roots.keep(local_t2p_l22060_d64f894227_376)
                            value_379 = value_378
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.flushStore", 76.0, "flushStore", 0.0, "function flushStore() { [native code] }", False)
                                local_t2p_l22061_b6de7fd20c_381 = _roots.bind(_Cell(value_381))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_383 = _roots.keep(local_t2p_l22061_b6de7fd20c_381)
                            value_384 = value_383
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.prototype.constructor", 77.0, "Cookies", 0.0, "function Cookies() { [native code] }", True)
                                local_t2p_l22062_bc3fc3ffa5_386 = _roots.bind(_Cell(value_386))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_388 = _roots.keep(local_t2p_l22062_bc3fc3ffa5_386)
                            value_389 = value_388
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22063_10671aabca_391 = _roots.bind(_Cell(value_391))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_393 = _roots.keep(local_t2p_l22063_10671aabca_391)
                            value_394 = value_393
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRequest", 78.0, "onBeforeRequest", 0.0, "function onBeforeRequest() { [native code] }", False)
                                local_t2p_l22064_8db75d4cbe_396 = _roots.bind(_Cell(value_396))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = _roots.keep(local_t2p_l22064_8db75d4cbe_396)
                            value_399 = value_398
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeSendHeaders", 79.0, "onBeforeSendHeaders", 0.0, "function onBeforeSendHeaders() { [native code] }", False)
                                local_t2p_l22065_9327ef178f_401 = _roots.bind(_Cell(value_401))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_403 = _roots.keep(local_t2p_l22065_9327ef178f_401)
                            value_404 = value_403
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onHeadersReceived", 80.0, "onHeadersReceived", 0.0, "function onHeadersReceived() { [native code] }", False)
                                local_t2p_l22066_d4280905b5_406 = _roots.bind(_Cell(value_406))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_408 = _roots.keep(local_t2p_l22066_d4280905b5_406)
                            value_409 = value_408
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onSendHeaders", 81.0, "onSendHeaders", 0.0, "function onSendHeaders() { [native code] }", False)
                                local_t2p_l22067_e49ebe5cc7_411 = _roots.bind(_Cell(value_411))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_413 = _roots.keep(local_t2p_l22067_e49ebe5cc7_411)
                            value_414 = value_413
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRedirect", 82.0, "onBeforeRedirect", 0.0, "function onBeforeRedirect() { [native code] }", False)
                                local_t2p_l22068_07878c3d1c_416 = _roots.bind(_Cell(value_416))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_418 = _roots.keep(local_t2p_l22068_07878c3d1c_416)
                            value_419 = value_418
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onResponseStarted", 83.0, "onResponseStarted", 0.0, "function onResponseStarted() { [native code] }", False)
                                local_t2p_l22069_06ad215205_421 = _roots.bind(_Cell(value_421))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_423 = _roots.keep(local_t2p_l22069_06ad215205_421)
                            value_424 = value_423
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onErrorOccurred", 84.0, "onErrorOccurred", 0.0, "function onErrorOccurred() { [native code] }", False)
                                local_t2p_l22070_508ecb51b1_426 = _roots.bind(_Cell(value_426))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_428 = _roots.keep(local_t2p_l22070_508ecb51b1_426)
                            value_429 = value_428
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onCompleted", 85.0, "onCompleted", 0.0, "function onCompleted() { [native code] }", False)
                                local_t2p_l22071_0f94381979_431 = _roots.bind(_Cell(value_431))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_433 = _roots.keep(local_t2p_l22071_0f94381979_431)
                            value_434 = value_433
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.prototype.constructor", 86.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22072_6f58894f33_436 = _roots.bind(_Cell(value_436))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_438 = _roots.keep(local_t2p_l22072_6f58894f33_436)
                            value_439 = value_438
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.constructor", 87.0, "Object", 1.0, "function Object() { [native code] }", True)
                                local_t2p_l22073_fd20fcb890_441 = _roots.bind(_Cell(value_441))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_443 = _roots.keep(local_t2p_l22073_fd20fcb890_441)
                            value_444 = value_443
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineGetter__", 88.0, "__defineGetter__", 2.0, "function __defineGetter__() { [native code] }", False)
                                local_t2p_l22074_489d3de3a6_446 = _roots.bind(_Cell(value_446))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_448 = _roots.keep(local_t2p_l22074_489d3de3a6_446)
                            value_449 = value_448
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineSetter__", 89.0, "__defineSetter__", 2.0, "function __defineSetter__() { [native code] }", False)
                                local_t2p_l22075_2d36737695_451 = _roots.bind(_Cell(value_451))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_453 = _roots.keep(local_t2p_l22075_2d36737695_451)
                            value_454 = value_453
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.hasOwnProperty", 90.0, "hasOwnProperty", 1.0, "function hasOwnProperty() { [native code] }", False)
                                local_t2p_l22076_209abe85a8_456 = _roots.bind(_Cell(value_456))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_458 = _roots.keep(local_t2p_l22076_209abe85a8_456)
                            value_459 = value_458
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupGetter__", 91.0, "__lookupGetter__", 1.0, "function __lookupGetter__() { [native code] }", False)
                                local_t2p_l22077_db10008688_461 = _roots.bind(_Cell(value_461))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_463 = _roots.keep(local_t2p_l22077_db10008688_461)
                            value_464 = value_463
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupSetter__", 92.0, "__lookupSetter__", 1.0, "function __lookupSetter__() { [native code] }", False)
                                local_t2p_l22078_2a2595d6ab_466 = _roots.bind(_Cell(value_466))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_468 = _roots.keep(local_t2p_l22078_2a2595d6ab_466)
                            value_469 = value_468
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.isPrototypeOf", 93.0, "isPrototypeOf", 1.0, "function isPrototypeOf() { [native code] }", False)
                                local_t2p_l22079_28fd082444_471 = _roots.bind(_Cell(value_471))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_473 = _roots.keep(local_t2p_l22079_28fd082444_471)
                            value_474 = value_473
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.propertyIsEnumerable", 94.0, "propertyIsEnumerable", 1.0, "function propertyIsEnumerable() { [native code] }", False)
                                local_t2p_l22080_162a15614c_476 = _roots.bind(_Cell(value_476))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_478 = _roots.keep(local_t2p_l22080_162a15614c_476)
                            value_479 = value_478
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toString", 95.0, "toString", 0.0, "function toString() { [native code] }", False)
                                local_t2p_l22081_eb0137452a_481 = _roots.bind(_Cell(value_481))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_483 = _roots.keep(local_t2p_l22081_eb0137452a_481)
                            value_484 = value_483
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.valueOf", 96.0, "valueOf", 0.0, "function valueOf() { [native code] }", False)
                                local_t2p_l22082_e77a7f3dcd_486 = _roots.bind(_Cell(value_486))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_488 = _roots.keep(local_t2p_l22082_e77a7f3dcd_486)
                            value_489 = value_488
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.get", 97.0, "get __proto__", 0.0, "function get __proto__() { [native code] }", False)
                                local_t2p_l22083_6c7e86d943_491 = _roots.bind(_Cell(value_491))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_493 = _roots.keep(local_t2p_l22083_6c7e86d943_491)
                            value_494 = value_493
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.set", 98.0, "set __proto__", 1.0, "function set __proto__() { [native code] }", False)
                                local_t2p_l22084_c0ed6e290b_496 = _roots.bind(_Cell(value_496))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_498 = _roots.keep(local_t2p_l22084_c0ed6e290b_496)
                            value_499 = value_498
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toLocaleString", 99.0, "toLocaleString", 0.0, "function toLocaleString() { [native code] }", False)
                                local_t2p_l22085_28350c375a_501 = _roots.bind(_Cell(value_501))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_503 = _roots.keep(local_t2p_l22085_28350c375a_501)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAccentColor", 100.0, "getAccentColor", 0.0, "function getAccentColor() { [native code] }", False)
                                local_t2p_l22086_ccb874a686_506 = _roots.bind(_Cell(value_506))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_508 = _roots.keep(local_t2p_l22086_ccb874a686_506)
                            value_509 = value_508
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getColor", 101.0, "getColor", 0.0, "function getColor() { [native code] }", False)
                                local_t2p_l22087_6e00420e82_511 = _roots.bind(_Cell(value_511))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_513 = _roots.keep(local_t2p_l22087_6e00420e82_511)
                            value_514 = value_513
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getMediaAccessStatus", 102.0, "getMediaAccessStatus", 0.0, "function getMediaAccessStatus() { [native code] }", False)
                                local_t2p_l22088_8731dfd3c9_516 = _roots.bind(_Cell(value_516))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_518 = _roots.keep(local_t2p_l22088_8731dfd3c9_516)
                            value_519 = value_518
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postNotification", 103.0, "postNotification", 0.0, "function postNotification() { [native code] }", False)
                                local_t2p_l22089_290da67623_521 = _roots.bind(_Cell(value_521))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_523 = _roots.keep(local_t2p_l22089_290da67623_521)
                            value_524 = value_523
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeNotification", 104.0, "subscribeNotification", 0.0, "function subscribeNotification() { [native code] }", False)
                                local_t2p_l22090_773895f3ec_526 = _roots.bind(_Cell(value_526))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_528 = _roots.keep(local_t2p_l22090_773895f3ec_526)
                            value_529 = value_528
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeNotification", 105.0, "unsubscribeNotification", 0.0, "function unsubscribeNotification() { [native code] }", False)
                                local_t2p_l22091_f1d2db3223_531 = _roots.bind(_Cell(value_531))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_533 = _roots.keep(local_t2p_l22091_f1d2db3223_531)
                            value_534 = value_533
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postLocalNotification", 106.0, "postLocalNotification", 0.0, "function postLocalNotification() { [native code] }", False)
                                local_t2p_l22092_9f29cf2caa_536 = _roots.bind(_Cell(value_536))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_538 = _roots.keep(local_t2p_l22092_9f29cf2caa_536)
                            value_539 = value_538
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeLocalNotification", 107.0, "subscribeLocalNotification", 0.0, "function subscribeLocalNotification() { [native code] }", False)
                                local_t2p_l22093_00b97a3e99_541 = _roots.bind(_Cell(value_541))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_543 = _roots.keep(local_t2p_l22093_00b97a3e99_541)
                            value_544 = value_543
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeLocalNotification", 108.0, "unsubscribeLocalNotification", 0.0, "function unsubscribeLocalNotification() { [native code] }", False)
                                local_t2p_l22094_c32a55ae77_546 = _roots.bind(_Cell(value_546))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_548 = _roots.keep(local_t2p_l22094_c32a55ae77_546)
                            value_549 = value_548
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postWorkspaceNotification", 109.0, "postWorkspaceNotification", 0.0, "function postWorkspaceNotification() { [native code] }", False)
                                local_t2p_l22095_a3a245134c_551 = _roots.bind(_Cell(value_551))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_553 = _roots.keep(local_t2p_l22095_a3a245134c_551)
                            value_554 = value_553
                        value_555 = _Cell(value_554)
                        _stmt_stack[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeWorkspaceNotification", 110.0, "subscribeWorkspaceNotification", 0.0, "function subscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l22096_89beddf8c1_556 = _roots.bind(_Cell(value_556))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_558 = _roots.keep(local_t2p_l22096_89beddf8c1_556)
                            value_559 = value_558
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeWorkspaceNotification", 111.0, "unsubscribeWorkspaceNotification", 0.0, "function unsubscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l22097_8162110292_561 = _roots.bind(_Cell(value_561))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = _roots.keep(local_t2p_l22097_8162110292_561)
                            value_564 = value_563
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.registerDefaults", 112.0, "registerDefaults", 0.0, "function registerDefaults() { [native code] }", False)
                                local_t2p_l22098_38744b9c33_566 = _roots.bind(_Cell(value_566))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_568 = _roots.keep(local_t2p_l22098_38744b9c33_566)
                            value_569 = value_568
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getUserDefault", 113.0, "getUserDefault", 0.0, "function getUserDefault() { [native code] }", False)
                                local_t2p_l22099_2ab1096ceb_571 = _roots.bind(_Cell(value_571))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_573 = _roots.keep(local_t2p_l22099_2ab1096ceb_571)
                            value_574 = value_573
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.setUserDefault", 114.0, "setUserDefault", 0.0, "function setUserDefault() { [native code] }", False)
                                local_t2p_l22100_4c283923ae_576 = _roots.bind(_Cell(value_576))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_578 = _roots.keep(local_t2p_l22100_4c283923ae_576)
                            value_579 = value_578
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.removeUserDefault", 115.0, "removeUserDefault", 0.0, "function removeUserDefault() { [native code] }", False)
                                local_t2p_l22101_99f0bc4b95_581 = _roots.bind(_Cell(value_581))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_583 = _roots.keep(local_t2p_l22101_99f0bc4b95_581)
                            value_584 = value_583
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isSwipeTrackingFromScrollEventsEnabled", 116.0, "isSwipeTrackingFromScrollEventsEnabled", 0.0, "function isSwipeTrackingFromScrollEventsEnabled() { [native code] }", False)
                                local_t2p_l22102_2dc8d8cc6b_586 = _roots.bind(_Cell(value_586))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_588 = _roots.keep(local_t2p_l22102_2dc8d8cc6b_586)
                            value_589 = value_588
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getEffectiveAppearance", 117.0, "getEffectiveAppearance", 0.0, "function getEffectiveAppearance() { [native code] }", False)
                                local_t2p_l22103_7b2f37e56f_591 = _roots.bind(_Cell(value_591))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_593 = _roots.keep(local_t2p_l22103_7b2f37e56f_591)
                            value_594 = value_593
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getSystemColor", 118.0, "getSystemColor", 0.0, "function getSystemColor() { [native code] }", False)
                                local_t2p_l22104_2fe5f9c0bf_596 = _roots.bind(_Cell(value_596))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_598 = _roots.keep(local_t2p_l22104_2fe5f9c0bf_596)
                            value_599 = value_598
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.canPromptTouchID", 119.0, "canPromptTouchID", 0.0, "function canPromptTouchID() { [native code] }", False)
                                local_t2p_l22105_3b3aba384d_601 = _roots.bind(_Cell(value_601))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_603 = _roots.keep(local_t2p_l22105_3b3aba384d_601)
                            value_604 = value_603
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.promptTouchID", 120.0, "promptTouchID", 0.0, "function promptTouchID() { [native code] }", False)
                                local_t2p_l22106_aa60f30468_606 = _roots.bind(_Cell(value_606))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_608 = _roots.keep(local_t2p_l22106_aa60f30468_606)
                            value_609 = value_608
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isTrustedAccessibilityClient", 121.0, "isTrustedAccessibilityClient", 0.0, "function isTrustedAccessibilityClient() { [native code] }", False)
                                local_t2p_l22107_4b19919316_611 = _roots.bind(_Cell(value_611))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_613 = _roots.keep(local_t2p_l22107_4b19919316_611)
                            value_614 = value_613
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.askForMediaAccess", 122.0, "askForMediaAccess", 0.0, "function askForMediaAccess() { [native code] }", False)
                                local_t2p_l22108_a2dc676261_616 = _roots.bind(_Cell(value_616))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_618 = _roots.keep(local_t2p_l22108_a2dc676261_616)
                            value_619 = value_618
                        value_620 = _Cell(value_619)
                        _stmt_stack[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.accessibilityDisplayShouldReduceTransparency.get", 123.0, "get", 0.0, "()=>(e(),t)", False)
                                local_t2p_l22109_33ee96cf11_621 = _roots.bind(_Cell(value_621))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_623 = _roots.keep(local_t2p_l22109_33ee96cf11_621)
                            value_624 = value_623
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAnimationSettings", 124.0, "getAnimationSettings", 0.0, "function getAnimationSettings() { [native code] }", False)
                                local_t2p_l22110_e3b1f3405f_626 = _roots.bind(_Cell(value_626))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_628 = _roots.keep(local_t2p_l22110_e3b1f3405f_626)
                            value_629 = value_628
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.effectiveAppearance.get", 125.0, "get", 0.0, "()=>e.call(n)", False)
                                local_t2p_l22111_0111c89919_631 = _roots.bind(_Cell(value_631))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_633 = _roots.keep(local_t2p_l22111_0111c89919_631)
                            value_634 = value_633
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.prototype.constructor", 126.0, "SystemPreferences", 0.0, "function SystemPreferences() { [native code] }", True)
                                local_t2p_l22112_8a4c4afe49_636 = _roots.bind(_Cell(value_636))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_638 = _roots.keep(local_t2p_l22112_8a4c4afe49_636)
                            value_639 = value_638
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22113_ecb2dd521b_641 = _roots.bind(_Cell(value_641))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = _roots.keep(local_t2p_l22113_ecb2dd521b_641)
                            value_644 = value_643
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.resolve", 127.0, "resolve", 0.0, "resolve(...args) {\n    if (args.length === 0 || (args.length === 1 && (args[0] === '' || args[0] === '.'))) {\n      const cwd = posixCwd();\n      if (StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH) {\n        return cwd;\n      }\n    }\n    let resolvedPath = '';\n    let resolvedAbsolute = false;\n\n    for (let i = args.length - 1; i >= 0 && !resolvedAbsolute; i--) {\n      const path = args[i];\n      validateString(path, `paths[${i}]`);\n\n      // Skip empty entries\n      if (path.length === 0) {\n        continue;\n      }\n\n      resolvedPath = `${path}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(path, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    if (!resolvedAbsolute) {\n      const cwd = posixCwd();\n      resolvedPath = `${cwd}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    // At this point the path should be resolved to a full absolute path, but\n    // handle relative paths to be safe (might happen when process.cwd() fails)\n\n    // Normalize the path\n    resolvedPath = normalizeString(resolvedPath, !resolvedAbsolute, '/',\n                                   isPosixPathSeparator);\n\n    if (resolvedAbsolute) {\n      return `/${resolvedPath}`;\n    }\n    return resolvedPath.length > 0 ? resolvedPath : '.';\n  }", False)
                                local_t2p_l22114_83e5e071db_646 = _roots.bind(_Cell(value_646))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_648 = _roots.keep(local_t2p_l22114_83e5e071db_646)
                            value_649 = value_648
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.extname", 135.0, "extname", 1.0, "extname(path) {\n    validateString(path, 'path');\n    let startDot = -1;\n    let startPart = 0;\n    let end = -1;\n    let matchedSlash = true;\n    // Track the state of characters (if any) we see before our first dot and\n    // after any path separator we find\n    let preDotState = 0;\n    for (let i = path.length - 1; i >= 0; --i) {\n      const char = path[i];\n      if (char === '/') {\n        // If we reached a path separator that was not part of a set of path\n        // separators at the end of the string, stop now\n        if (!matchedSlash) {\n          startPart = i + 1;\n          break;\n        }\n        continue;\n      }\n      if (end === -1) {\n        // We saw the first non-path separator, mark this as the end of our\n        // extension\n        matchedSlash = false;\n        end = i + 1;\n      }\n      if (char === '.') {\n        // If this is our first dot, mark it as the start of our extension\n        if (startDot === -1)\n          startDot = i;\n        else if (preDotState !== 1)\n          preDotState = 1;\n      } else if (startDot !== -1) {\n        // We saw a non-dot and non-path separator before our dot, so we should\n        // have a good chance at having a non-empty extension\n        preDotState = -1;\n      }\n    }\n\n    if (startDot === -1 ||\n        end === -1 ||\n        // We saw a non-dot character immediately before the dot\n        preDotState === 0 ||\n        // The (right-most) trimmed path component is exactly '..'\n        (preDotState === 1 &&\n         startDot === end - 1 &&\n         startDot === startPart + 1)) {\n      return '';\n    }\n    return StringPrototypeSlice(path, startDot, end);\n  }", False)
                                local_t2p_l22115_f77f44aa01_651 = _roots.bind(_Cell(value_651))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_653 = _roots.keep(local_t2p_l22115_f77f44aa01_651)
                            value_654 = value_653
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.get", 141.0, "get href", 0.0, "get href() {\n    // Updates to URLSearchParams are lazily propagated to URL, so we need to check we're in sync.\n    this.#ensureSearchParamsUpdated();\n    return this.#context.href;\n  }", False)
                                local_t2p_l22116_1e33c84e36_656 = _roots.bind(_Cell(value_656))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_658 = _roots.keep(local_t2p_l22116_1e33c84e36_656)
                            value_659 = value_658
                        value_660 = _Cell(value_659)
                        _stmt_stack[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.set", 142.0, "set href", 1.0, "set href(value) {\n    value = `${value}`;\n    const href = bindingUrl.update(this.#context.href, updateActions.kHref, value);\n    if (!href) { throw new ERR_INVALID_URL(value); }\n    this.#updateContext(href, true);\n  }", False)
                                local_t2p_l22117_ddd49342f9_661 = _roots.bind(_Cell(value_661))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_663 = _roots.keep(local_t2p_l22117_ddd49342f9_661)
                            value_664 = value_663
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.origin.get", 143.0, "get origin", 0.0, "get origin() {\n    const protocol = StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n\n    // Check if scheme_type is not `NOT_SPECIAL`\n    if (this.#context.scheme_type !== 1) {\n      // Check if scheme_type is `FILE`\n      if (this.#context.scheme_type === 6) {\n        return 'null';\n      }\n      return `${protocol}//${this.host}`;\n    }\n\n    if (protocol === 'blob:') {\n      const path = this.pathname;\n      if (path.length > 0) {\n        try {\n          const out = new URL(path);\n          // Only return origin of scheme is `http` or `https`\n          // Otherwise return a new opaque origin (null).\n          if (out.#context.scheme_type === 0 || out.#context.scheme_type === 2) {\n            return `${out.protocol}//${out.host}`;\n          }\n        } catch {\n          // Do nothing.\n        }\n      }\n    }\n\n    return 'null';\n  }", False)
                                local_t2p_l22118_59258a6022_666 = _roots.bind(_Cell(value_666))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_668 = _roots.keep(local_t2p_l22118_59258a6022_666)
                            value_669 = value_668
                        value_670 = _Cell(value_669)
                        _stmt_stack[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.get", 144.0, "get protocol", 0.0, "get protocol() {\n    return StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n  }", False)
                                local_t2p_l22119_0e9d8ca071_671 = _roots.bind(_Cell(value_671))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_673 = _roots.keep(local_t2p_l22119_0e9d8ca071_671)
                            value_674 = value_673
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.set", 145.0, "set protocol", 1.0, "set protocol(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kProtocol, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l22120_dce58f4e04_676 = _roots.bind(_Cell(value_676))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_678 = _roots.keep(local_t2p_l22120_dce58f4e04_676)
                            value_679 = value_678
                        value_680 = _Cell(value_679)
                        _stmt_stack[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.get", 150.0, "get host", 0.0, "get host() {\n    let startsAt = this.#context.host_start;\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    // If we have an empty host, then the space between components.host_end and\n    // components.pathname_start may be occupied by /.\n    if (startsAt === this.#context.host_end) {\n      return '';\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.pathname_start);\n  }", False)
                                local_t2p_l22121_ed65726936_681 = _roots.bind(_Cell(value_681))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_683 = _roots.keep(local_t2p_l22121_ed65726936_681)
                            value_684 = value_683
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.set", 151.0, "set host", 1.0, "set host(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHost, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l22122_d576a821d4_686 = _roots.bind(_Cell(value_686))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_688 = _roots.keep(local_t2p_l22122_d576a821d4_686)
                            value_689 = value_688
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.get", 152.0, "get hostname", 0.0, "get hostname() {\n    let startsAt = this.#context.host_start;\n    // host_start might be \"@\" if the URL has credentials\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.host_end);\n  }", False)
                                local_t2p_l22123_c7538fb0a0_691 = _roots.bind(_Cell(value_691))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = _roots.keep(local_t2p_l22123_c7538fb0a0_691)
                            value_694 = value_693
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.set", 153.0, "set hostname", 1.0, "set hostname(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHostname, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l22124_24d9c9df3a_696 = _roots.bind(_Cell(value_696))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_698 = _roots.keep(local_t2p_l22124_24d9c9df3a_696)
                            value_699 = value_698
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Native.reply", 165.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l22125_90a1915906_701 = _roots.bind(_Cell(value_701))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_703 = _roots.keep(local_t2p_l22125_90a1915906_701)
                            value_704 = value_703
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        value_706 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705], 141))
                        local_t2p_l22126_db9f89c6c2_706 = _roots.bind(_Cell(value_706))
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
                    value_708 = _roots.keep(local_t2p_l22126_db9f89c6c2_706)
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
                                local_t2p_l22127_8922d30287_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l22127_8922d30287_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "fromPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22128_d3f563edc3_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l22128_d3f563edc3_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "defaultSession", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22129_b96a34502f_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l22129_b96a34502f_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_events", True, True, True, False, "object", False, False, 0.0)
                                local_t2p_l22130_62cacdf8e6_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l22130_62cacdf8e6_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_eventsCount", True, True, True, False, "number", False, False, 5.0)
                                local_t2p_l22131_94333f8b71_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l22131_94333f8b71_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveHost", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22132_497e0cef22_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l22132_497e0cef22_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22133_a39439dc8a_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l22133_a39439dc8a_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getCacheSize", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22134_87b1af7015_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l22134_87b1af7015_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22135_ae471e1a57_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l22135_ae471e1a57_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22136_8ed91b2136_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l22136_8ed91b2136_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "flushStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22137_cb0968a712_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l22137_cb0968a712_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22138_b86d035a94_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l22138_b86d035a94_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "forceReloadProxyConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22139_6bf7bb0d69_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l22139_6bf7bb0d69_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDownloadPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22140_abe5bd8b86_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l22140_abe5bd8b86_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "enableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22141_2c6f945aaa_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l22141_2c6f945aaa_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "disableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22142_bcf610c0fc_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l22142_bcf610c0fc_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCertificateVerifyProc", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22143_c0a5d2bc76_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l22143_c0a5d2bc76_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22144_18cb42725a_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l22144_18cb42725a_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionCheckHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22145_ba2bc59fa6_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l22145_ba2bc59fa6_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22146_d56172dcb8_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l22146_d56172dcb8_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDevicePermissionHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22147_fe8beced32_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l22147_fe8beced32_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUSBProtectedClassesHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22148_e0a883d512_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l22148_e0a883d512_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setBluetoothPairingHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22149_d33faae32a_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l22149_d33faae32a_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearHostResolverCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22150_ecd59c37d7_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l22150_ecd59c37d7_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearAuthCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22151_ddd7b243e7_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l22151_ddd7b243e7_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "allowNTLMCredentialsForDomains", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22152_43f3228858_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l22152_43f3228858_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isPersistent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22153_3bf94b82c3_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l22153_3bf94b82c3_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22154_f5402c73e1_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l22154_f5402c73e1_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22155_48038b8ca7_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l22155_48038b8ca7_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSSLConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22156_42d563ce5a_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l22156_42d563ce5a_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getBlobData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22157_dd1b87b07f_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l22157_dd1b87b07f_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "downloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22158_daf58d35ae_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l22158_daf58d35ae_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "createInterruptedDownload", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22159_a23904150d_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l22159_a23904150d_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "registerPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22160_0da93f3477_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l22160_0da93f3477_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "unregisterPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22161_d0c1bebfa7_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l22161_d0c1bebfa7_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloadScripts", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22162_f2642d171e_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l22162_f2642d171e_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryUsageInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22163_6e700cf6ee_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l22163_6e700cf6ee_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22164_086ff217f8_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l22164_086ff217f8_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22165_c451cb5614_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l22165_c451cb5614_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCacheForIsolationKey", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22166_ca7dc1f379_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l22166_ca7dc1f379_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22167_065f2395f5_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l22167_065f2395f5_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22168_9259f6023a_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l22168_9259f6023a_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "availableSpellCheckerLanguages", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22169_a46687fefd_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l22169_a46687fefd_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerDictionaryDownloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22170_cad28e1083_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l22170_cad28e1083_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "listWordsInSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22171_d05dcb942f_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l22171_d05dcb942f_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "addWordToSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22172_b51f2be600_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l22172_b51f2be600_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeWordFromSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22173_4620b91e4c_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l22173_4620b91e4c_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22174_dba5240d49_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l22174_dba5240d49_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22175_61ea814cdd_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l22175_61ea814cdd_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "spellCheckerEnabled", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22176_2da99dacb0_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l22176_2da99dacb0_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "preconnect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22177_a8801d4d78_251 = _roots.bind(_Cell(value_251))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_253 = _roots.keep(local_t2p_l22177_a8801d4d78_251)
                            value_254 = value_253
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "closeAllConnections", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22178_34d3389501_256 = _roots.bind(_Cell(value_256))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = _roots.keep(local_t2p_l22178_34d3389501_256)
                            value_259 = value_258
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getStoragePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22179_94cfb06e7c_261 = _roots.bind(_Cell(value_261))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_263 = _roots.keep(local_t2p_l22179_94cfb06e7c_261)
                            value_264 = value_263
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCodeCachePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22180_ca8e4c0326_266 = _roots.bind(_Cell(value_266))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_268 = _roots.keep(local_t2p_l22180_ca8e4c0326_266)
                            value_269 = value_268
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCodeCaches", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22181_762f21d9df_271 = _roots.bind(_Cell(value_271))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _roots.keep(local_t2p_l22181_762f21d9df_271)
                            value_274 = value_273
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22182_e7f24fc90c_276 = _roots.bind(_Cell(value_276))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_278 = _roots.keep(local_t2p_l22182_e7f24fc90c_276)
                            value_279 = value_278
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "cookies", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22183_df06c4ea00_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l22183_df06c4ea00_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "extensions", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22184_473e93962b_286 = _roots.bind(_Cell(value_286))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_288 = _roots.keep(local_t2p_l22184_473e93962b_286)
                            value_289 = value_288
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "netLog", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22185_6acda2c5f6_291 = _roots.bind(_Cell(value_291))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_293 = _roots.keep(local_t2p_l22185_6acda2c5f6_291)
                            value_294 = value_293
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "protocol", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22186_2e33b3ab64_296 = _roots.bind(_Cell(value_296))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_298 = _roots.keep(local_t2p_l22186_2e33b3ab64_296)
                            value_299 = value_298
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "serviceWorkers", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22187_6a882b61ae_301 = _roots.bind(_Cell(value_301))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = _roots.keep(local_t2p_l22187_6a882b61ae_301)
                            value_304 = value_303
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "webRequest", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22188_4bc0390282_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l22188_4bc0390282_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "storagePath", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22189_f51cb9f414_311 = _roots.bind(_Cell(value_311))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_313 = _roots.keep(local_t2p_l22189_f51cb9f414_311)
                            value_314 = value_313
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22190_a67565471a_316 = _roots.bind(_Cell(value_316))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_318 = _roots.keep(local_t2p_l22190_a67565471a_316)
                            value_319 = value_318
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_init", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22191_435e6c82b3_321 = _roots.bind(_Cell(value_321))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_323 = _roots.keep(local_t2p_l22191_435e6c82b3_321)
                            value_324 = value_323
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "fetch", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22192_7a8bdf3e49_326 = _roots.bind(_Cell(value_326))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_328 = _roots.keep(local_t2p_l22192_7a8bdf3e49_326)
                            value_329 = value_328
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22193_ee71885721_331 = _roots.bind(_Cell(value_331))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_333 = _roots.keep(local_t2p_l22193_ee71885721_331)
                            value_334 = value_333
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22194_7bb21a659b_336 = _roots.bind(_Cell(value_336))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_338 = _roots.keep(local_t2p_l22194_7bb21a659b_336)
                            value_339 = value_338
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22195_7bd2954fff_341 = _roots.bind(_Cell(value_341))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_343 = _roots.keep(local_t2p_l22195_7bd2954fff_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getAllExtensions", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22196_b107601adf_346 = _roots.bind(_Cell(value_346))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = _roots.keep(local_t2p_l22196_b107601adf_346)
                            value_349 = value_348
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22197_06767db863_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_353 = _roots.keep(local_t2p_l22197_06767db863_351)
                            value_354 = value_353
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "loadExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22198_725c61014f_356 = _roots.bind(_Cell(value_356))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = _roots.keep(local_t2p_l22198_725c61014f_356)
                            value_359 = value_358
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22199_1d30422a8c_361 = _roots.bind(_Cell(value_361))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_363 = _roots.keep(local_t2p_l22199_1d30422a8c_361)
                            value_364 = value_363
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l22200_5317875233_366 = _roots.bind(_Cell(value_366))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_368 = _roots.keep(local_t2p_l22200_5317875233_366)
                            value_369 = value_368
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l22201_62e105598a_371 = _roots.bind(_Cell(value_371))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_373 = _roots.keep(local_t2p_l22201_62e105598a_371)
                            value_374 = value_373
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l22202_ac91513800_376 = _roots.bind(_Cell(value_376))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_378 = _roots.keep(local_t2p_l22202_ac91513800_376)
                            value_379 = value_378
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22203_b8e10e442d_381 = _roots.bind(_Cell(value_381))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_383 = _roots.keep(local_t2p_l22203_b8e10e442d_381)
                            value_384 = value_383
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "get", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22204_1ca0485a3f_386 = _roots.bind(_Cell(value_386))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_388 = _roots.keep(local_t2p_l22204_1ca0485a3f_386)
                            value_389 = value_388
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "remove", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22205_50c07681a1_391 = _roots.bind(_Cell(value_391))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_393 = _roots.keep(local_t2p_l22205_50c07681a1_391)
                            value_394 = value_393
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "set", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22206_98ae64934f_396 = _roots.bind(_Cell(value_396))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = _roots.keep(local_t2p_l22206_98ae64934f_396)
                            value_399 = value_398
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "flushStore", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22207_d7f6c142b3_401 = _roots.bind(_Cell(value_401))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_403 = _roots.keep(local_t2p_l22207_d7f6c142b3_401)
                            value_404 = value_403
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22208_deb22b803e_406 = _roots.bind(_Cell(value_406))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_408 = _roots.keep(local_t2p_l22208_deb22b803e_406)
                            value_409 = value_408
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l22209_419707de34_411 = _roots.bind(_Cell(value_411))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_413 = _roots.keep(local_t2p_l22209_419707de34_411)
                            value_414 = value_413
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l22210_b50688dda5_416 = _roots.bind(_Cell(value_416))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_418 = _roots.keep(local_t2p_l22210_b50688dda5_416)
                            value_419 = value_418
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l22211_d0d7eb0be4_421 = _roots.bind(_Cell(value_421))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_423 = _roots.keep(local_t2p_l22211_d0d7eb0be4_421)
                            value_424 = value_423
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22212_192d5a7583_426 = _roots.bind(_Cell(value_426))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_428 = _roots.keep(local_t2p_l22212_192d5a7583_426)
                            value_429 = value_428
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRequest", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22213_e5b38a8e45_431 = _roots.bind(_Cell(value_431))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_433 = _roots.keep(local_t2p_l22213_e5b38a8e45_431)
                            value_434 = value_433
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22214_dd3a71ed17_436 = _roots.bind(_Cell(value_436))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_438 = _roots.keep(local_t2p_l22214_dd3a71ed17_436)
                            value_439 = value_438
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onHeadersReceived", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22215_40f70de159_441 = _roots.bind(_Cell(value_441))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_443 = _roots.keep(local_t2p_l22215_40f70de159_441)
                            value_444 = value_443
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22216_45929696d1_446 = _roots.bind(_Cell(value_446))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_448 = _roots.keep(local_t2p_l22216_45929696d1_446)
                            value_449 = value_448
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRedirect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22217_e568026870_451 = _roots.bind(_Cell(value_451))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_453 = _roots.keep(local_t2p_l22217_e568026870_451)
                            value_454 = value_453
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onResponseStarted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22218_864870bed5_456 = _roots.bind(_Cell(value_456))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_458 = _roots.keep(local_t2p_l22218_864870bed5_456)
                            value_459 = value_458
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onErrorOccurred", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22219_2487d68010_461 = _roots.bind(_Cell(value_461))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_463 = _roots.keep(local_t2p_l22219_2487d68010_461)
                            value_464 = value_463
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onCompleted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22220_02918a6d55_466 = _roots.bind(_Cell(value_466))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_468 = _roots.keep(local_t2p_l22220_02918a6d55_466)
                            value_469 = value_468
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22221_77662a405c_471 = _roots.bind(_Cell(value_471))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_473 = _roots.keep(local_t2p_l22221_77662a405c_471)
                            value_474 = value_473
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l22222_59b3e3fcc6_476 = _roots.bind(_Cell(value_476))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_478 = _roots.keep(local_t2p_l22222_59b3e3fcc6_476)
                            value_479 = value_478
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l22223_6c60a8b131_481 = _roots.bind(_Cell(value_481))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_483 = _roots.keep(local_t2p_l22223_6c60a8b131_481)
                            value_484 = value_483
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l22224_a41c3117fc_486 = _roots.bind(_Cell(value_486))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_488 = _roots.keep(local_t2p_l22224_a41c3117fc_486)
                            value_489 = value_488
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22225_aa47e580cf_491 = _roots.bind(_Cell(value_491))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_493 = _roots.keep(local_t2p_l22225_aa47e580cf_491)
                            value_494 = value_493
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22226_b70a33227e_496 = _roots.bind(_Cell(value_496))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_498 = _roots.keep(local_t2p_l22226_b70a33227e_496)
                            value_499 = value_498
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22227_81b8af4148_501 = _roots.bind(_Cell(value_501))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_503 = _roots.keep(local_t2p_l22227_81b8af4148_501)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "hasOwnProperty", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22228_25d24489e0_506 = _roots.bind(_Cell(value_506))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_508 = _roots.keep(local_t2p_l22228_25d24489e0_506)
                            value_509 = value_508
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22229_9667308556_511 = _roots.bind(_Cell(value_511))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_513 = _roots.keep(local_t2p_l22229_9667308556_511)
                            value_514 = value_513
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22230_3f9a898b54_516 = _roots.bind(_Cell(value_516))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_518 = _roots.keep(local_t2p_l22230_3f9a898b54_516)
                            value_519 = value_518
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "isPrototypeOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22231_b3286d0b03_521 = _roots.bind(_Cell(value_521))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_523 = _roots.keep(local_t2p_l22231_b3286d0b03_521)
                            value_524 = value_523
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "propertyIsEnumerable", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22232_9f502a6374_526 = _roots.bind(_Cell(value_526))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_528 = _roots.keep(local_t2p_l22232_9f502a6374_526)
                            value_529 = value_528
                        value_530 = _Cell(value_529)
                        _stmt_stack[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22233_cdeba6b912_531 = _roots.bind(_Cell(value_531))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_533 = _roots.keep(local_t2p_l22233_cdeba6b912_531)
                            value_534 = value_533
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "valueOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22234_971d973813_536 = _roots.bind(_Cell(value_536))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_538 = _roots.keep(local_t2p_l22234_971d973813_536)
                            value_539 = value_538
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__proto__", False, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22235_987d2a1221_541 = _roots.bind(_Cell(value_541))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_543 = _roots.keep(local_t2p_l22235_987d2a1221_541)
                            value_544 = value_543
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toLocaleString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22236_16688ed3b6_546 = _roots.bind(_Cell(value_546))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_548 = _roots.keep(local_t2p_l22236_16688ed3b6_546)
                            value_549 = value_548
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAccentColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22237_73582d14d8_551 = _roots.bind(_Cell(value_551))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_553 = _roots.keep(local_t2p_l22237_73582d14d8_551)
                            value_554 = value_553
                        value_555 = _Cell(value_554)
                        _stmt_stack[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22238_22c6baf88b_556 = _roots.bind(_Cell(value_556))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_558 = _roots.keep(local_t2p_l22238_22c6baf88b_556)
                            value_559 = value_558
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getMediaAccessStatus", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22239_16b218fddb_561 = _roots.bind(_Cell(value_561))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = _roots.keep(local_t2p_l22239_16b218fddb_561)
                            value_564 = value_563
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22240_417e50cc11_566 = _roots.bind(_Cell(value_566))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_568 = _roots.keep(local_t2p_l22240_417e50cc11_566)
                            value_569 = value_568
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22241_bc379e43b1_571 = _roots.bind(_Cell(value_571))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_573 = _roots.keep(local_t2p_l22241_bc379e43b1_571)
                            value_574 = value_573
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22242_2e339625fa_576 = _roots.bind(_Cell(value_576))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_578 = _roots.keep(local_t2p_l22242_2e339625fa_576)
                            value_579 = value_578
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22243_20e2b0c6e1_581 = _roots.bind(_Cell(value_581))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_583 = _roots.keep(local_t2p_l22243_20e2b0c6e1_581)
                            value_584 = value_583
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22244_f5f71a982b_586 = _roots.bind(_Cell(value_586))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_588 = _roots.keep(local_t2p_l22244_f5f71a982b_586)
                            value_589 = value_588
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22245_808af7551c_591 = _roots.bind(_Cell(value_591))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_593 = _roots.keep(local_t2p_l22245_808af7551c_591)
                            value_594 = value_593
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22246_108265f4a1_596 = _roots.bind(_Cell(value_596))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_598 = _roots.keep(local_t2p_l22246_108265f4a1_596)
                            value_599 = value_598
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22247_0523087ea8_601 = _roots.bind(_Cell(value_601))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_603 = _roots.keep(local_t2p_l22247_0523087ea8_601)
                            value_604 = value_603
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22248_213dc29772_606 = _roots.bind(_Cell(value_606))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_608 = _roots.keep(local_t2p_l22248_213dc29772_606)
                            value_609 = value_608
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "registerDefaults", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22249_bffc844f89_611 = _roots.bind(_Cell(value_611))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_613 = _roots.keep(local_t2p_l22249_bffc844f89_611)
                            value_614 = value_613
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22250_9eed6e4614_616 = _roots.bind(_Cell(value_616))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_618 = _roots.keep(local_t2p_l22250_9eed6e4614_616)
                            value_619 = value_618
                        value_620 = _Cell(value_619)
                        _stmt_stack[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "setUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22251_7e49bfe212_621 = _roots.bind(_Cell(value_621))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_623 = _roots.keep(local_t2p_l22251_7e49bfe212_621)
                            value_624 = value_623
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "removeUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22252_9f58136f1f_626 = _roots.bind(_Cell(value_626))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_628 = _roots.keep(local_t2p_l22252_9f58136f1f_626)
                            value_629 = value_628
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isSwipeTrackingFromScrollEventsEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22253_98130d465d_631 = _roots.bind(_Cell(value_631))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_633 = _roots.keep(local_t2p_l22253_98130d465d_631)
                            value_634 = value_633
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getEffectiveAppearance", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22254_aaca83c83b_636 = _roots.bind(_Cell(value_636))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_638 = _roots.keep(local_t2p_l22254_aaca83c83b_636)
                            value_639 = value_638
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getSystemColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22255_3dfb4a277c_641 = _roots.bind(_Cell(value_641))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = _roots.keep(local_t2p_l22255_3dfb4a277c_641)
                            value_644 = value_643
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "canPromptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22256_c6c31c8119_646 = _roots.bind(_Cell(value_646))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_648 = _roots.keep(local_t2p_l22256_c6c31c8119_646)
                            value_649 = value_648
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "promptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22257_d30b3312ca_651 = _roots.bind(_Cell(value_651))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_653 = _roots.keep(local_t2p_l22257_d30b3312ca_651)
                            value_654 = value_653
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isTrustedAccessibilityClient", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22258_f76b2eb65c_656 = _roots.bind(_Cell(value_656))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_658 = _roots.keep(local_t2p_l22258_f76b2eb65c_656)
                            value_659 = value_658
                        value_660 = _Cell(value_659)
                        _stmt_stack[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "askForMediaAccess", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22259_7e4d7daee8_661 = _roots.bind(_Cell(value_661))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_663 = _roots.keep(local_t2p_l22259_7e4d7daee8_661)
                            value_664 = value_663
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "accessibilityDisplayShouldReduceTransparency", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22260_d911293427_666 = _roots.bind(_Cell(value_666))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_668 = _roots.keep(local_t2p_l22260_d911293427_666)
                            value_669 = value_668
                        value_670 = _Cell(value_669)
                        _stmt_stack[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAnimationSettings", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22261_d58f89be09_671 = _roots.bind(_Cell(value_671))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_673 = _roots.keep(local_t2p_l22261_d58f89be09_671)
                            value_674 = value_673
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "effectiveAppearance", False, False, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22262_49fc95dbb1_676 = _roots.bind(_Cell(value_676))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_678 = _roots.keep(local_t2p_l22262_49fc95dbb1_676)
                            value_679 = value_678
                        value_680 = _Cell(value_679)
                        _stmt_stack[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22263_e557b3a05b_681 = _roots.bind(_Cell(value_681))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_683 = _roots.keep(local_t2p_l22263_e557b3a05b_681)
                            value_684 = value_683
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l22264_ad964f5622_686 = _roots.bind(_Cell(value_686))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_688 = _roots.keep(local_t2p_l22264_ad964f5622_686)
                            value_689 = value_688
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l22265_1cdb8d7ed9_691 = _roots.bind(_Cell(value_691))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = _roots.keep(local_t2p_l22265_1cdb8d7ed9_691)
                            value_694 = value_693
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l22266_4a6c4343fa_696 = _roots.bind(_Cell(value_696))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_698 = _roots.keep(local_t2p_l22266_4a6c4343fa_696)
                            value_699 = value_698
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22267_a26e31c7f4_701 = _roots.bind(_Cell(value_701))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_703 = _roots.keep(local_t2p_l22267_a26e31c7f4_701)
                            value_704 = value_703
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        with _roots.heap.scope_context:
                            try:
                                value_706 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "resolve", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22268_b62ebb971f_706 = _roots.bind(_Cell(value_706))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_708 = _roots.keep(local_t2p_l22268_b62ebb971f_706)
                            value_709 = value_708
                        value_710 = _Cell(value_709)
                        _stmt_stack[-1].append(value_710)
                        with _roots.heap.scope_context:
                            try:
                                value_711 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "extname", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l22269_3367f1f834_711 = _roots.bind(_Cell(value_711))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_713 = _roots.keep(local_t2p_l22269_3367f1f834_711)
                            value_714 = value_713
                        value_715 = _Cell(value_714)
                        _stmt_stack[-1].append(value_715)
                        with _roots.heap.scope_context:
                            try:
                                value_716 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "sep", True, True, True, False, "string", False, False, 0.0)
                                local_t2p_l22270_0fedb1b789_716 = _roots.bind(_Cell(value_716))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_718 = _roots.keep(local_t2p_l22270_0fedb1b789_716)
                            value_719 = value_718
                        value_720 = _Cell(value_719)
                        _stmt_stack[-1].append(value_720)
                        with _roots.heap.scope_context:
                            try:
                                value_721 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "href", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22271_ebb7975589_721 = _roots.bind(_Cell(value_721))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_723 = _roots.keep(local_t2p_l22271_ebb7975589_721)
                            value_724 = value_723
                        value_725 = _Cell(value_724)
                        _stmt_stack[-1].append(value_725)
                        with _roots.heap.scope_context:
                            try:
                                value_726 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "origin", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l22272_cd744ba7a6_726 = _roots.bind(_Cell(value_726))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_728 = _roots.keep(local_t2p_l22272_cd744ba7a6_726)
                            value_729 = value_728
                        value_730 = _Cell(value_729)
                        _stmt_stack[-1].append(value_730)
                        with _roots.heap.scope_context:
                            try:
                                value_731 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "protocol", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22273_63bd795d82_731 = _roots.bind(_Cell(value_731))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_733 = _roots.keep(local_t2p_l22273_63bd795d82_731)
                            value_734 = value_733
                        value_735 = _Cell(value_734)
                        _stmt_stack[-1].append(value_735)
                        with _roots.heap.scope_context:
                            try:
                                value_736 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "host", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22274_70c780b3fe_736 = _roots.bind(_Cell(value_736))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_738 = _roots.keep(local_t2p_l22274_70c780b3fe_736)
                            value_739 = value_738
                        value_740 = _Cell(value_739)
                        _stmt_stack[-1].append(value_740)
                        with _roots.heap.scope_context:
                            try:
                                value_741 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "hostname", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l22275_e46ae9aa79_741 = _roots.bind(_Cell(value_741))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_743 = _roots.keep(local_t2p_l22275_e46ae9aa79_741)
                            value_744 = value_743
                        value_745 = _Cell(value_744)
                        _stmt_stack[-1].append(value_745)
                        value_746 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705, value_710, value_715, value_720, value_725, value_730, value_735, value_740, value_745], 149))
                        local_t2p_l22276_a57fc5360e_746 = _roots.bind(_Cell(value_746))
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
                    value_748 = _roots.keep(local_t2p_l22276_a57fc5360e_746)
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
