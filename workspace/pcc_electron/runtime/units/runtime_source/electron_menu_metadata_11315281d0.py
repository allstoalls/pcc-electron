# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656e755f6d657461646174615f7473_s4a734d656e7543616c6c61626c655f313036"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(1)

    @property
    def _slot_member_e31ab643c4(self):
        return self._cell(2)

    @property
    def _slot_native_bef32d2c31(self):
        return self._cell(3)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(4)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(5)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(6)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(7)

class Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656e755f6d657461646174615f7473_s4a734d656e75526f6c655f3138303230"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_role_4b168d88dc(self):
        return self._cell(0)

    @property
    def _slot_label_1aca80e8b5(self):
        return self._cell(1)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(2)

    @property
    def _slot_hasAccelerator_37b2a7a5ab(self):
        return self._cell(3)

    @property
    def _slot_accelerator_0bd36bfd4d(self):
        return self._cell(4)

    @property
    def _slot_registerAccelerator_802777bf17(self):
        return self._cell(5)

    @property
    def _slot_overrideCheck_ef539f22f9(self):
        return self._cell(6)

    @property
    def _slot_submenu_ecdcacc02c(self):
        return self._cell(7)

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c"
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
                                value_1 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu", "", "Menu", True, "Menu", 0.0, "function Menu() { [native code] }", True)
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
                                value_6 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem", "", "MenuItem", False, "MenuItem", 1.0, "function(e){for(const t in e)t in this||(this[t]=e[t]);if((\"string\"==typeof this.role||this.role instanceof String)&&(this.role=this.role.toLowerCase()),this.submenu=this.submenu||o.getDefaultSubmenu(this.role),null!=this.submenu&&this.submenu.constructor!==n.Menu&&(this.submenu=n.Menu.buildFromTemplate(this.submenu)),null==this.type&&null!=this.submenu&&(this.type=\"submenu\"),\"submenu\"===this.type&&(null==this.submenu||this.submenu.constructor!==n.Menu))throw new Error(\"Invalid submenu\");if(this.overrideReadOnlyProperty(\"type\",o.getDefaultType(this.role)),this.overrideReadOnlyProperty(\"role\"),this.overrideReadOnlyProperty(\"accelerator\",o.getDefaultAccelerator(this.role)),this.overrideReadOnlyProperty(\"submenu\"),this.overrideProperty(\"icon\"),this.overrideProperty(\"label\",o.getDefaultLabel(this.role)),this.overrideProperty(\"accessibilityLabel\",\"\"),this.overrideProperty(\"sublabel\",\"\"),this.overrideProperty(\"toolTip\",\"\"),this.overrideProperty(\"enabled\",!0),this.overrideProperty(\"visible\",!0),this.overrideProperty(\"checked\",!1),this.overrideProperty(\"acceleratorWorksWhenHidden\",!0),this.overrideProperty(\"registerAccelerator\",o.shouldRegisterAccelerator(this.role)),\"darwin\"===process.platform){validateBadge(e.badge);let t=e.badge??void 0;Object.defineProperty(this,\"badge\",{get:()=>t,set:e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}},enumerable:!0})}if(!MenuItem.types.includes(this.type))throw new Error(`Unknown menu item type: ${this.type}`);this.overrideReadOnlyProperty(\"commandId\",++s),Object.defineProperty(this,\"userAccelerator\",{get:()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null,enumerable:!0});const t=e.click;this.click=(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}}", True)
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
                                value_11 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.getApplicationMenu", "Menu", "getApplicationMenu", False, "", 0.0, "()=>l", False)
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
                                value_16 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.sendActionToFirstResponder", "Menu", "sendActionToFirstResponder", True, "", 0.0, "function () { [native code] }", True)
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
                                value_21 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.setApplicationMenu", "Menu", "setApplicationMenu", False, "", 1.0, "function(e){if(e&&e.constructor!==a)throw new TypeError(\"Invalid menu\");if(l=e,(0,n.setApplicationMenuWasSet)(),\"darwin\"===process.platform){if(!e)return;e._callMenuWillShow(),i.setApplicationMenu(e)}else{s.BaseWindow.getAllWindows().map(t=>t.setMenu(e))}}", True)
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
                                value_26 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.buildFromTemplate", "Menu", "buildFromTemplate", False, "", 1.0, "function(e){if(!Array.isArray(e))throw new TypeError(\"Invalid template for Menu: Menu template must be an array\");if(!function areValidTemplateItems(e){return e.every(e=>null!=e&&\"object\"==typeof e&&(Object.hasOwn(e,\"label\")||Object.hasOwn(e,\"role\")||\"separator\"===e.type))}(e))throw new TypeError(\"Invalid template for MenuItem: must have at least one of label, role or type\");const t=function removeExtraSeparators(e){let t=e.filter((e,t,r)=>!1===e.visible||(\"separator\"!==e.type||0===t||\"separator\"!==r[t-1].type));return t=t.filter((e,t,r)=>!1===e.visible||(\"separator\"!==e.type||0!==t&&t!==r.length-1)),t}(sortTemplate(e)),r=new a;for(const e of t)e instanceof s.MenuItem?r.append(e):r.append(new s.MenuItem(e));return r}", True)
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
                                value_31 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertItem", "Menu.prototype", "insertItem", True, "insertItem", 0.0, "function insertItem() { [native code] }", False)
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
                                value_36 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertCheckItem", "Menu.prototype", "insertCheckItem", True, "insertCheckItem", 0.0, "function insertCheckItem() { [native code] }", False)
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
                                value_41 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertRadioItem", "Menu.prototype", "insertRadioItem", True, "insertRadioItem", 0.0, "function insertRadioItem() { [native code] }", False)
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
                                value_46 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertSeparator", "Menu.prototype", "insertSeparator", True, "insertSeparator", 0.0, "function insertSeparator() { [native code] }", False)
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
                                value_51 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertSubMenu", "Menu.prototype", "insertSubMenu", True, "insertSubMenu", 0.0, "function insertSubMenu() { [native code] }", False)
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
                                value_56 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setIcon", "Menu.prototype", "setIcon", True, "setIcon", 0.0, "function setIcon() { [native code] }", False)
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
                                value_61 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setToolTip", "Menu.prototype", "setToolTip", True, "setToolTip", 0.0, "function setToolTip() { [native code] }", False)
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
                                value_66 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setRole", "Menu.prototype", "setRole", True, "setRole", 0.0, "function setRole() { [native code] }", False)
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
                                value_71 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setCustomType", "Menu.prototype", "setCustomType", True, "setCustomType", 0.0, "function setCustomType() { [native code] }", False)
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
                                value_76 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setBadge", "Menu.prototype", "setBadge", True, "setBadge", 0.0, "function setBadge() { [native code] }", False)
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
                                value_81 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.clear", "Menu.prototype", "clear", True, "clear", 0.0, "function clear() { [native code] }", False)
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
                                value_86 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getItemCount", "Menu.prototype", "getItemCount", True, "getItemCount", 0.0, "function getItemCount() { [native code] }", False)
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
                                value_91 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getIndexOfCommandId", "Menu.prototype", "getIndexOfCommandId", True, "getIndexOfCommandId", 0.0, "function getIndexOfCommandId() { [native code] }", False)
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
                                value_96 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.popupAt", "Menu.prototype", "popupAt", True, "popupAt", 0.0, "function popupAt() { [native code] }", False)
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
                                value_101 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.closePopupAt", "Menu.prototype", "closePopupAt", True, "closePopupAt", 0.0, "function closePopupAt() { [native code] }", False)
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
                                value_106 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAcceleratorTextAt", "Menu.prototype", "_getAcceleratorTextAt", True, "_getAcceleratorTextAt", 0.0, "function _getAcceleratorTextAt() { [native code] }", False)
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
                                value_111 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getUserAcceleratorAt", "Menu.prototype", "_getUserAcceleratorAt", True, "_getUserAcceleratorAt", 0.0, "function _getUserAcceleratorAt() { [native code] }", False)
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
                                value_116 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._simulateSubmenuCloseSequenceForTesting", "Menu.prototype", "_simulateSubmenuCloseSequenceForTesting", True, "_simulateSubmenuCloseSequenceForTesting", 0.0, "function _simulateSubmenuCloseSequenceForTesting() { [native code] }", False)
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
                                value_121 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.constructor", "Menu.prototype", "constructor", True, "Menu", 0.0, "function Menu() { [native code] }", True)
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
                                value_126 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._init", "Menu.prototype", "_init", False, "", 0.0, "function(){this.commandsMap={},this.groupsMap={},this.items=[]}", True)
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
                                value_131 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdChecked", "Menu.prototype", "_isCommandIdChecked", False, "", 1.0, "function(e){const t=this.commandsMap[e];return!!t&&t.getCheckStatus()}", True)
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
                                value_136 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdEnabled", "Menu.prototype", "_isCommandIdEnabled", False, "", 1.0, "function(e){const t=this.commandsMap[e];if(!t)return!1;const r=s.BaseWindow.getFocusedWindow();return\"minimize\"===t.role&&r?r.isMinimizable():\"togglefullscreen\"===t.role&&r?r.isFullScreenable():\"close\"===t.role&&r?r.isClosable():t.enabled}", True)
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
                                value_141 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._shouldCommandIdWorkWhenHidden", "Menu.prototype", "_shouldCommandIdWorkWhenHidden", False, "", 1.0, "function(e){return this.commandsMap[e]?.acceleratorWorksWhenHidden??!1}", True)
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
                                value_146 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdVisible", "Menu.prototype", "_isCommandIdVisible", False, "", 1.0, "function(e){return this.commandsMap[e]?.visible??!1}", True)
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
                                value_151 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getLabelForCommandId", "Menu.prototype", "_getLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.label??\"\"}", True)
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
                                value_156 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAccessibilityLabelForCommandId", "Menu.prototype", "_getAccessibilityLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.accessibilityLabel??\"\"}", True)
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
                                value_161 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getSecondaryLabelForCommandId", "Menu.prototype", "_getSecondaryLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.sublabel??\"\"}", True)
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
                                value_166 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getIconForCommandId", "Menu.prototype", "_getIconForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.icon??null}", True)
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
                                value_171 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAcceleratorForCommandId", "Menu.prototype", "_getAcceleratorForCommandId", False, "", 2.0, "function(e,t){const r=this.commandsMap[e];if(r)return null!=r.accelerator?r.accelerator:t?r.getDefaultRoleAccelerator():void 0}", True)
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
                                value_176 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._shouldRegisterAcceleratorForCommandId", "Menu.prototype", "_shouldRegisterAcceleratorForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.registerAccelerator??!1}", True)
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
                                value_181 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getSharingItemForCommandId", "Menu.prototype", "_getSharingItemForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.sharingItem??null}", True)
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
                                value_186 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._executeCommand", "Menu.prototype", "_executeCommand", False, "", 2.0, "function(e,t){const r=this.commandsMap[t];if(!r)return;const o=s.BaseWindow.getFocusedWindow();r.click(e,o,s.webContents.getFocusedWebContents())}", True)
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
                                value_191 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._menuWillShow", "Menu.prototype", "_menuWillShow", False, "", 0.0, "function(){for(const e of Object.keys(this.groupsMap)){this.groupsMap[e].find(e=>e.checked)||null||c.set(this.groupsMap[e][0],!0)}}", True)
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
                                value_196 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.popup", "Menu.prototype", "popup", False, "", 0.0, "function(e={}){if(null==e||\"object\"!=typeof e)throw new TypeError(\"Options must be an object\");let{window:t,x:r,y:o,positioningItem:n,sourceType:i,callback:a}=e;a&&\"function\"==typeof a||(a=()=>{}),\"number\"!=typeof r&&(r=-1),\"number\"!=typeof o&&(o=-1),\"number\"!=typeof n&&(n=-1),\"string\"==typeof i&&i||(i=\"mouse\");const c=s.BaseWindow.getAllWindows();if(!(c&&c.includes(t)||(t=s.BaseWindow.getFocusedWindow(),!t&&c&&c.length>0&&(t=c[0]),t)))throw new Error(\"Cannot open Menu without a BaseWindow present\");return this.popupAt(t,e.frame,r,o,n,i,a),{browserWindow:t,x:r,y:o,position:n}}", True)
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
                                value_201 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.closePopup", "Menu.prototype", "closePopup", False, "", 1.0, "function(e){e instanceof s.BaseWindow?this.closePopupAt(e.id):this.closePopupAt(-1)}", True)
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
                                value_206 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getMenuItemById", "Menu.prototype", "getMenuItemById", False, "", 1.0, "function(e){const t=this.items;let r=t.find(t=>t.id===e)||null;for(let o=0;!r&&o<t.length;o++){const{submenu:n}=t[o];n&&(r=n.getMenuItemById(e))}return r}", True)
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
                                value_211 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.append", "Menu.prototype", "append", False, "", 1.0, "function(e){return this.insert(this.getItemCount(),e)}", True)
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
                                value_216 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insert", "Menu.prototype", "insert", False, "", 2.0, "function(e,t){if((t?t.constructor:void 0)!==s.MenuItem)throw new TypeError(\"Invalid item\");if(e<0)throw new RangeError(`Position ${e} cannot be less than 0`);if(e>this.getItemCount())throw new RangeError(`Position ${e} cannot be greater than the total MenuItem count`);insertItemByType.call(this,t,e),t.overrideReadOnlyProperty(\"menu\",this),this.items.splice(e,0,t),this.commandsMap[t.commandId]=t,t.toolTip&&this.setToolTip(e,t.toolTip),t.icon&&this.setIcon(e,t.icon),t.role&&this.setRole(e,t.role),\"palette\"!==t.type&&\"header\"!==t.type||this.setCustomType(e,t.type),\"darwin\"===process.platform&&t.badge&&this.setBadge(e,t.badge)}", True)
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
                                value_221 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._callMenuWillShow", "Menu.prototype", "_callMenuWillShow", False, "", 0.0, "function(){this.delegate&&this.delegate.menuWillShow(this);for(const e of this.items)e.submenu&&e.submenu._callMenuWillShow()}", True)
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
                                value_226 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.constructor", "MenuItem.prototype", "constructor", False, "MenuItem", 1.0, "function(e){for(const t in e)t in this||(this[t]=e[t]);if((\"string\"==typeof this.role||this.role instanceof String)&&(this.role=this.role.toLowerCase()),this.submenu=this.submenu||o.getDefaultSubmenu(this.role),null!=this.submenu&&this.submenu.constructor!==n.Menu&&(this.submenu=n.Menu.buildFromTemplate(this.submenu)),null==this.type&&null!=this.submenu&&(this.type=\"submenu\"),\"submenu\"===this.type&&(null==this.submenu||this.submenu.constructor!==n.Menu))throw new Error(\"Invalid submenu\");if(this.overrideReadOnlyProperty(\"type\",o.getDefaultType(this.role)),this.overrideReadOnlyProperty(\"role\"),this.overrideReadOnlyProperty(\"accelerator\",o.getDefaultAccelerator(this.role)),this.overrideReadOnlyProperty(\"submenu\"),this.overrideProperty(\"icon\"),this.overrideProperty(\"label\",o.getDefaultLabel(this.role)),this.overrideProperty(\"accessibilityLabel\",\"\"),this.overrideProperty(\"sublabel\",\"\"),this.overrideProperty(\"toolTip\",\"\"),this.overrideProperty(\"enabled\",!0),this.overrideProperty(\"visible\",!0),this.overrideProperty(\"checked\",!1),this.overrideProperty(\"acceleratorWorksWhenHidden\",!0),this.overrideProperty(\"registerAccelerator\",o.shouldRegisterAccelerator(this.role)),\"darwin\"===process.platform){validateBadge(e.badge);let t=e.badge??void 0;Object.defineProperty(this,\"badge\",{get:()=>t,set:e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}},enumerable:!0})}if(!MenuItem.types.includes(this.type))throw new Error(`Unknown menu item type: ${this.type}`);this.overrideReadOnlyProperty(\"commandId\",++s),Object.defineProperty(this,\"userAccelerator\",{get:()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null,enumerable:!0});const t=e.click;this.click=(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}}", True)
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
                                value_231 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.getDefaultRoleAccelerator", "MenuItem.prototype", "getDefaultRoleAccelerator", False, "", 0.0, "function(){return o.getDefaultAccelerator(this.role)}", True)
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
                                value_236 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.getCheckStatus", "MenuItem.prototype", "getCheckStatus", False, "", 0.0, "function(){return o.shouldOverrideCheckStatus(this.role)?o.getCheckStatus(this.role):this.checked}", True)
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
                                value_241 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.overrideProperty", "MenuItem.prototype", "overrideProperty", False, "", 1.0, "function(e,t=null){null==this[e]&&(this[e]=t)}", True)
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
                                value_246 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.overrideReadOnlyProperty", "MenuItem.prototype", "overrideReadOnlyProperty", False, "", 2.0, "function(e,t){this.overrideProperty(e,t),Object.defineProperty(this,e,{enumerable:!0,writable:!1,value:this[e]})}", True)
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
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l50_a93244f920_251 = _roots.bind(_Cell(value_251))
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
                    value_253 = _roots.keep(local_t2p_l50_a93244f920_251)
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

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12(state):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12"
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
                                value_1 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("about", "About TAG Menu Reference", "normal", False, "", True, False, "null")
                                local_t2p_l51_495981ac44_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l51_495981ac44_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("close", "Close Window", "normal", True, "CommandOrControl+W", True, False, "null")
                                local_t2p_l52_4223434bf1_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l52_4223434bf1_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("copy", "Copy", "normal", True, "CommandOrControl+C", False, False, "null")
                                local_t2p_l53_5fc9cb59f5_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l53_5fc9cb59f5_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("cut", "Cut", "normal", True, "CommandOrControl+X", False, False, "null")
                                local_t2p_l54_0591951947_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l54_0591951947_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("delete", "Delete", "normal", False, "", True, False, "null")
                                local_t2p_l55_88de113ff7_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l55_88de113ff7_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("forcereload", "Force Reload", "normal", True, "Shift+CmdOrCtrl+R", True, False, "null")
                                local_t2p_l56_3eec12e389_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l56_3eec12e389_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("front", "Bring All to Front", "normal", False, "", True, False, "null")
                                local_t2p_l57_b6d032597d_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l57_b6d032597d_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("help", "Help", "normal", False, "", True, False, "null")
                                local_t2p_l58_6c79e4146d_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l58_6c79e4146d_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("hide", "Hide TAG Menu Reference", "normal", True, "Command+H", True, False, "null")
                                local_t2p_l59_1390630493_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l59_1390630493_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("hideothers", "Hide Others", "normal", True, "Command+Alt+H", True, False, "null")
                                local_t2p_l60_9f8a8b22eb_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l60_9f8a8b22eb_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("minimize", "Minimize", "normal", True, "CommandOrControl+M", True, False, "null")
                                local_t2p_l61_2f58a2b6a6_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l61_2f58a2b6a6_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("paste", "Paste", "normal", True, "CommandOrControl+V", False, False, "null")
                                local_t2p_l62_b3013a9588_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l62_b3013a9588_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("pasteandmatchstyle", "Paste and Match Style", "normal", True, "Cmd+Option+Shift+V", False, False, "null")
                                local_t2p_l63_db453540ac_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l63_db453540ac_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("quit", "Quit TAG Menu Reference", "normal", True, "CommandOrControl+Q", True, False, "null")
                                local_t2p_l64_adcd6ff785_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l64_adcd6ff785_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("redo", "Redo", "normal", True, "Shift+CommandOrControl+Z", True, False, "null")
                                local_t2p_l65_f9c133897b_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l65_f9c133897b_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("reload", "Reload", "normal", True, "CmdOrCtrl+R", True, False, "null")
                                local_t2p_l66_5e235f308e_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l66_5e235f308e_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("resetzoom", "Actual Size", "normal", True, "CommandOrControl+0", True, False, "null")
                                local_t2p_l67_c324e1f797_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l67_c324e1f797_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("selectall", "Select All", "normal", True, "CommandOrControl+A", True, False, "null")
                                local_t2p_l68_7c1e8a52bd_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l68_7c1e8a52bd_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("services", "Services", "normal", False, "", True, False, "null")
                                local_t2p_l69_b7c6e616fa_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l69_b7c6e616fa_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("recentdocuments", "Open Recent", "normal", False, "", True, False, "null")
                                local_t2p_l70_df915044d4_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l70_df915044d4_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("clearrecentdocuments", "Clear Menu", "normal", False, "", True, False, "null")
                                local_t2p_l71_410ee583b3_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l71_410ee583b3_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("showsubstitutions", "Show Substitutions", "normal", False, "", True, False, "null")
                                local_t2p_l72_8a8b358134_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l72_8a8b358134_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglesmartquotes", "Smart Quotes", "normal", False, "", True, False, "null")
                                local_t2p_l73_0c46b7f83c_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l73_0c46b7f83c_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglesmartdashes", "Smart Dashes", "normal", False, "", True, False, "null")
                                local_t2p_l74_dfd2936577_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l74_dfd2936577_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("toggletextreplacement", "Text Replacement", "normal", False, "", True, False, "null")
                                local_t2p_l75_8904cfc5f1_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l75_8904cfc5f1_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("startspeaking", "Start Speaking", "normal", False, "", True, False, "null")
                                local_t2p_l76_7abea40ec6_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l76_7abea40ec6_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("stopspeaking", "Stop Speaking", "normal", False, "", True, False, "null")
                                local_t2p_l77_93acd82ba8_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l77_93acd82ba8_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("toggledevtools", "Toggle Developer Tools", "normal", True, "Alt+Command+I", True, False, "null")
                                local_t2p_l78_74f2c69a00_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l78_74f2c69a00_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglefullscreen", "Toggle Full Screen", "normal", True, "Control+Command+F", True, False, "null")
                                local_t2p_l79_e582939d8a_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l79_e582939d8a_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("undo", "Undo", "normal", True, "CommandOrControl+Z", True, False, "null")
                                local_t2p_l80_57d75c6e32_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l80_57d75c6e32_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("unhide", "Show All", "normal", False, "", True, False, "null")
                                local_t2p_l81_ac80d6242e_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l81_ac80d6242e_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("window", "Window", "normal", False, "", True, False, "null")
                                local_t2p_l82_620cd159b2_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l82_620cd159b2_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoom", "Zoom", "normal", False, "", True, False, "null")
                                local_t2p_l83_8862fa430a_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l83_8862fa430a_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoomin", "Zoom In", "normal", True, "CommandOrControl+Plus", True, False, "null")
                                local_t2p_l84_b80febd6a6_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l84_b80febd6a6_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoomout", "Zoom Out", "normal", True, "CommandOrControl+-", True, False, "null")
                                local_t2p_l85_d19e62c43f_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l85_d19e62c43f_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglespellchecker", "Check Spelling While Typing", "checkbox", False, "", True, True, "null")
                                local_t2p_l86_e42fdd540d_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l86_e42fdd540d_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("appmenu", "TAG Menu Reference", "normal", False, "", True, False, "[{\"role\":\"about\"},{\"type\":\"separator\"},{\"role\":\"services\"},{\"type\":\"separator\"},{\"role\":\"hide\"},{\"role\":\"hideOthers\"},{\"role\":\"unhide\"},{\"type\":\"separator\"},{\"role\":\"quit\"}]")
                                local_t2p_l87_b8501ed3b0_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l87_b8501ed3b0_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("filemenu", "File", "normal", False, "", True, False, "[{\"role\":\"close\"}]")
                                local_t2p_l88_53a4f681e3_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l88_53a4f681e3_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("editmenu", "Edit", "normal", False, "", True, False, "[{\"role\":\"undo\"},{\"role\":\"redo\"},{\"type\":\"separator\"},{\"role\":\"cut\"},{\"role\":\"copy\"},{\"role\":\"paste\"},{\"role\":\"pasteAndMatchStyle\"},{\"role\":\"delete\"},{\"role\":\"selectAll\"},{\"type\":\"separator\"},{\"label\":\"Substitutions\",\"submenu\":[{\"role\":\"showSubstitutions\"},{\"type\":\"separator\"},{\"role\":\"toggleSmartQuotes\"},{\"role\":\"toggleSmartDashes\"},{\"role\":\"toggleTextReplacement\"}]},{\"label\":\"Speech\",\"submenu\":[{\"role\":\"startSpeaking\"},{\"role\":\"stopSpeaking\"}]}]")
                                local_t2p_l89_8ab40717a2_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l89_8ab40717a2_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("viewmenu", "View", "normal", False, "", True, False, "[{\"role\":\"reload\"},{\"role\":\"forceReload\"},{\"role\":\"toggleDevTools\"},{\"type\":\"separator\"},{\"role\":\"resetZoom\"},{\"role\":\"zoomIn\"},{\"role\":\"zoomOut\"},{\"type\":\"separator\"},{\"role\":\"togglefullscreen\"}]")
                                local_t2p_l90_7eadb0def4_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l90_7eadb0def4_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("windowmenu", "Window", "normal", False, "", True, False, "[{\"role\":\"minimize\"},{\"role\":\"zoom\"},{\"type\":\"separator\"},{\"role\":\"front\"}]")
                                local_t2p_l91_73f9084c56_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l91_73f9084c56_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("sharemenu", "Share", "normal", False, "", True, False, "[]")
                                local_t2p_l92_887e886a3b_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l92_887e886a3b_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210], 42))
                        local_t2p_l93_bae8f70828_211 = _roots.bind(_Cell(value_211))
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
                    value_213 = _roots.keep(local_t2p_l93_bae8f70828_211)
                    value_214 = value_213
                _roots.operands[0].append(value_214)
                return value_214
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

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d(state):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("normal", "separator", "submenu", "checkbox", "radio", "header", "palette",)]
                        value_2 = _Vector(value_1, 7)
                        local_t2p_l94_457d2acd90_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l94_457d2acd90_2)
                    value_5 = value_4
                _roots.operands[0].append(value_5)
                return value_5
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

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, local_t2p_l95_83189293b8_0):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706"
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l95_83189293b8_0.get()
                value_3 = value_2 == "Menu"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = [_Cell(item) for item in ("length", "name", "prototype", "getApplicationMenu", "sendActionToFirstResponder", "setApplicationMenu", "buildFromTemplate",)]
                                value_5 = _Vector(value_4, 7)
                                local_t2p_l96_15cb31a92e_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l96_15cb31a92e_5)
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
                value_9 = local_t2p_l95_83189293b8_0.get()
                value_10 = value_9 == "Menu.prototype"
                if value_10:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_11 = [_Cell(item) for item in ("insertItem", "insertCheckItem", "insertRadioItem", "insertSeparator", "insertSubMenu", "setIcon", "setToolTip", "setRole", "setCustomType", "setBadge", "clear", "getItemCount", "getIndexOfCommandId", "popupAt", "closePopupAt", "_getAcceleratorTextAt", "_getUserAcceleratorAt", "_simulateSubmenuCloseSequenceForTesting", "constructor", "_init", "_isCommandIdChecked", "_isCommandIdEnabled", "_shouldCommandIdWorkWhenHidden", "_isCommandIdVisible", "_getLabelForCommandId", "_getAccessibilityLabelForCommandId", "_getSecondaryLabelForCommandId", "_getIconForCommandId", "_getAcceleratorForCommandId", "_shouldRegisterAcceleratorForCommandId", "_getSharingItemForCommandId", "_executeCommand", "_menuWillShow", "popup", "closePopup", "getMenuItemById", "append", "insert", "_callMenuWillShow",)]
                                value_12 = _Vector(value_11, 39)
                                local_t2p_l97_710aa6b62f_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l97_710aa6b62f_12)
                            value_15 = value_14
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
                value_16 = local_t2p_l95_83189293b8_0.get()
                value_17 = value_16 == "MenuItem"
                if value_17:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_18 = [_Cell(item) for item in ("length", "name", "prototype", "types",)]
                                value_19 = _Vector(value_18, 4)
                                local_t2p_l98_fb80d8a83a_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l98_fb80d8a83a_19)
                            value_22 = value_21
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l95_83189293b8_0.get()
                value_24 = value_23 == "MenuItem.prototype"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = [_Cell(item) for item in ("constructor", "getDefaultRoleAccelerator", "getCheckStatus", "overrideProperty", "overrideReadOnlyProperty",)]
                                value_26 = _Vector(value_25, 5)
                                local_t2p_l99_92f082e013_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l99_92f082e013_26)
                            value_29 = value_28
                        _roots.operands[0].append(value_29)
                        return value_29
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
                        value_30 = _Vector([], 0)
                        local_t2p_l100_b145b592de_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l100_b145b592de_30)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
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

def fn_t2p_rt_electron_menu_metadata_ts_t2p_ine_87fc0b5f36(state) -> None:
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_t2p_ine_87fc0b5f36"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
