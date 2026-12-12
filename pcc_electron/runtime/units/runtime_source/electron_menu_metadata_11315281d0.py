# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643635366537353566366436353734363136343631373436313566373437335f73346137333464363536653735343336313663366336313632366336353566333133303336"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643635366537353566366436353734363136343631373436313566373437335f733461373334643635366537353532366636633635356633313338333033323330"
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
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu", "", "Menu", True, "Menu", 0.0, "function Menu() { [native code] }", True)
                                local_t2p_l12696_ef61355f0b_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l12696_ef61355f0b_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem", "", "MenuItem", False, "MenuItem", 1.0, "function(e){for(const t in e)t in this||(this[t]=e[t]);if((\"string\"==typeof this.role||this.role instanceof String)&&(this.role=this.role.toLowerCase()),this.submenu=this.submenu||o.getDefaultSubmenu(this.role),null!=this.submenu&&this.submenu.constructor!==n.Menu&&(this.submenu=n.Menu.buildFromTemplate(this.submenu)),null==this.type&&null!=this.submenu&&(this.type=\"submenu\"),\"submenu\"===this.type&&(null==this.submenu||this.submenu.constructor!==n.Menu))throw new Error(\"Invalid submenu\");if(this.overrideReadOnlyProperty(\"type\",o.getDefaultType(this.role)),this.overrideReadOnlyProperty(\"role\"),this.overrideReadOnlyProperty(\"accelerator\",o.getDefaultAccelerator(this.role)),this.overrideReadOnlyProperty(\"submenu\"),this.overrideProperty(\"icon\"),this.overrideProperty(\"label\",o.getDefaultLabel(this.role)),this.overrideProperty(\"accessibilityLabel\",\"\"),this.overrideProperty(\"sublabel\",\"\"),this.overrideProperty(\"toolTip\",\"\"),this.overrideProperty(\"enabled\",!0),this.overrideProperty(\"visible\",!0),this.overrideProperty(\"checked\",!1),this.overrideProperty(\"acceleratorWorksWhenHidden\",!0),this.overrideProperty(\"registerAccelerator\",o.shouldRegisterAccelerator(this.role)),\"darwin\"===process.platform){validateBadge(e.badge);let t=e.badge??void 0;Object.defineProperty(this,\"badge\",{get:()=>t,set:e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}},enumerable:!0})}if(!MenuItem.types.includes(this.type))throw new Error(`Unknown menu item type: ${this.type}`);this.overrideReadOnlyProperty(\"commandId\",++s),Object.defineProperty(this,\"userAccelerator\",{get:()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null,enumerable:!0});const t=e.click;this.click=(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}}", True)
                                local_t2p_l12697_542ffa2613_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l12697_542ffa2613_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.getApplicationMenu", "Menu", "getApplicationMenu", False, "", 0.0, "()=>l", False)
                                local_t2p_l12698_6ce693ab42_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l12698_6ce693ab42_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.sendActionToFirstResponder", "Menu", "sendActionToFirstResponder", True, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l12699_1bdf550bde_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l12699_1bdf550bde_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.setApplicationMenu", "Menu", "setApplicationMenu", False, "", 1.0, "function(e){if(e&&e.constructor!==a)throw new TypeError(\"Invalid menu\");if(l=e,(0,n.setApplicationMenuWasSet)(),\"darwin\"===process.platform){if(!e)return;e._callMenuWillShow(),i.setApplicationMenu(e)}else{s.BaseWindow.getAllWindows().map(t=>t.setMenu(e))}}", True)
                                local_t2p_l12700_a55d38f08c_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l12700_a55d38f08c_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.buildFromTemplate", "Menu", "buildFromTemplate", False, "", 1.0, "function(e){if(!Array.isArray(e))throw new TypeError(\"Invalid template for Menu: Menu template must be an array\");if(!function areValidTemplateItems(e){return e.every(e=>null!=e&&\"object\"==typeof e&&(Object.hasOwn(e,\"label\")||Object.hasOwn(e,\"role\")||\"separator\"===e.type))}(e))throw new TypeError(\"Invalid template for MenuItem: must have at least one of label, role or type\");const t=function removeExtraSeparators(e){let t=e.filter((e,t,r)=>!1===e.visible||(\"separator\"!==e.type||0===t||\"separator\"!==r[t-1].type));return t=t.filter((e,t,r)=>!1===e.visible||(\"separator\"!==e.type||0!==t&&t!==r.length-1)),t}(sortTemplate(e)),r=new a;for(const e of t)e instanceof s.MenuItem?r.append(e):r.append(new s.MenuItem(e));return r}", True)
                                local_t2p_l12701_0f5d13205b_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l12701_0f5d13205b_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertItem", "Menu.prototype", "insertItem", True, "insertItem", 0.0, "function insertItem() { [native code] }", False)
                                local_t2p_l12702_fe25adef63_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l12702_fe25adef63_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertCheckItem", "Menu.prototype", "insertCheckItem", True, "insertCheckItem", 0.0, "function insertCheckItem() { [native code] }", False)
                                local_t2p_l12703_08cf5fa0ab_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l12703_08cf5fa0ab_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertRadioItem", "Menu.prototype", "insertRadioItem", True, "insertRadioItem", 0.0, "function insertRadioItem() { [native code] }", False)
                                local_t2p_l12704_c8fd9be52e_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l12704_c8fd9be52e_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertSeparator", "Menu.prototype", "insertSeparator", True, "insertSeparator", 0.0, "function insertSeparator() { [native code] }", False)
                                local_t2p_l12705_5c761f2b10_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l12705_5c761f2b10_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insertSubMenu", "Menu.prototype", "insertSubMenu", True, "insertSubMenu", 0.0, "function insertSubMenu() { [native code] }", False)
                                local_t2p_l12706_b050e66ed2_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l12706_b050e66ed2_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setIcon", "Menu.prototype", "setIcon", True, "setIcon", 0.0, "function setIcon() { [native code] }", False)
                                local_t2p_l12707_f123097766_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l12707_f123097766_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setToolTip", "Menu.prototype", "setToolTip", True, "setToolTip", 0.0, "function setToolTip() { [native code] }", False)
                                local_t2p_l12708_7eb7504341_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l12708_7eb7504341_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setRole", "Menu.prototype", "setRole", True, "setRole", 0.0, "function setRole() { [native code] }", False)
                                local_t2p_l12709_6f6f4a23c3_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l12709_6f6f4a23c3_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setCustomType", "Menu.prototype", "setCustomType", True, "setCustomType", 0.0, "function setCustomType() { [native code] }", False)
                                local_t2p_l12710_c20df88def_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l12710_c20df88def_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.setBadge", "Menu.prototype", "setBadge", True, "setBadge", 0.0, "function setBadge() { [native code] }", False)
                                local_t2p_l12711_3efa4d17de_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l12711_3efa4d17de_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.clear", "Menu.prototype", "clear", True, "clear", 0.0, "function clear() { [native code] }", False)
                                local_t2p_l12712_0f2982e86d_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l12712_0f2982e86d_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getItemCount", "Menu.prototype", "getItemCount", True, "getItemCount", 0.0, "function getItemCount() { [native code] }", False)
                                local_t2p_l12713_2ef51b95d2_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l12713_2ef51b95d2_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getIndexOfCommandId", "Menu.prototype", "getIndexOfCommandId", True, "getIndexOfCommandId", 0.0, "function getIndexOfCommandId() { [native code] }", False)
                                local_t2p_l12714_ad6e17cd8f_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l12714_ad6e17cd8f_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.popupAt", "Menu.prototype", "popupAt", True, "popupAt", 0.0, "function popupAt() { [native code] }", False)
                                local_t2p_l12715_266bad3792_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l12715_266bad3792_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.closePopupAt", "Menu.prototype", "closePopupAt", True, "closePopupAt", 0.0, "function closePopupAt() { [native code] }", False)
                                local_t2p_l12716_75ae8c55a8_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l12716_75ae8c55a8_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAcceleratorTextAt", "Menu.prototype", "_getAcceleratorTextAt", True, "_getAcceleratorTextAt", 0.0, "function _getAcceleratorTextAt() { [native code] }", False)
                                local_t2p_l12717_2da0266e0c_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l12717_2da0266e0c_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getUserAcceleratorAt", "Menu.prototype", "_getUserAcceleratorAt", True, "_getUserAcceleratorAt", 0.0, "function _getUserAcceleratorAt() { [native code] }", False)
                                local_t2p_l12718_ee4149239d_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l12718_ee4149239d_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._simulateSubmenuCloseSequenceForTesting", "Menu.prototype", "_simulateSubmenuCloseSequenceForTesting", True, "_simulateSubmenuCloseSequenceForTesting", 0.0, "function _simulateSubmenuCloseSequenceForTesting() { [native code] }", False)
                                local_t2p_l12719_68b5955393_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l12719_68b5955393_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.constructor", "Menu.prototype", "constructor", True, "Menu", 0.0, "function Menu() { [native code] }", True)
                                local_t2p_l12720_fb00663b2a_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l12720_fb00663b2a_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._init", "Menu.prototype", "_init", False, "", 0.0, "function(){this.commandsMap={},this.groupsMap={},this.items=[]}", True)
                                local_t2p_l12721_7553efbf63_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l12721_7553efbf63_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdChecked", "Menu.prototype", "_isCommandIdChecked", False, "", 1.0, "function(e){const t=this.commandsMap[e];return!!t&&t.getCheckStatus()}", True)
                                local_t2p_l12722_51623a5151_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l12722_51623a5151_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdEnabled", "Menu.prototype", "_isCommandIdEnabled", False, "", 1.0, "function(e){const t=this.commandsMap[e];if(!t)return!1;const r=s.BaseWindow.getFocusedWindow();return\"minimize\"===t.role&&r?r.isMinimizable():\"togglefullscreen\"===t.role&&r?r.isFullScreenable():\"close\"===t.role&&r?r.isClosable():t.enabled}", True)
                                local_t2p_l12723_5cd1518fe9_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l12723_5cd1518fe9_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._shouldCommandIdWorkWhenHidden", "Menu.prototype", "_shouldCommandIdWorkWhenHidden", False, "", 1.0, "function(e){return this.commandsMap[e]?.acceleratorWorksWhenHidden??!1}", True)
                                local_t2p_l12724_798d07df09_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l12724_798d07df09_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._isCommandIdVisible", "Menu.prototype", "_isCommandIdVisible", False, "", 1.0, "function(e){return this.commandsMap[e]?.visible??!1}", True)
                                local_t2p_l12725_00edccd951_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l12725_00edccd951_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getLabelForCommandId", "Menu.prototype", "_getLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.label??\"\"}", True)
                                local_t2p_l12726_ebfeef8a50_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l12726_ebfeef8a50_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAccessibilityLabelForCommandId", "Menu.prototype", "_getAccessibilityLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.accessibilityLabel??\"\"}", True)
                                local_t2p_l12727_bfbc2ea1ba_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l12727_bfbc2ea1ba_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getSecondaryLabelForCommandId", "Menu.prototype", "_getSecondaryLabelForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.sublabel??\"\"}", True)
                                local_t2p_l12728_3c99f0004e_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l12728_3c99f0004e_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getIconForCommandId", "Menu.prototype", "_getIconForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.icon??null}", True)
                                local_t2p_l12729_7cce9824a9_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l12729_7cce9824a9_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getAcceleratorForCommandId", "Menu.prototype", "_getAcceleratorForCommandId", False, "", 2.0, "function(e,t){const r=this.commandsMap[e];if(r)return null!=r.accelerator?r.accelerator:t?r.getDefaultRoleAccelerator():void 0}", True)
                                local_t2p_l12730_43d0f4eb40_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l12730_43d0f4eb40_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._shouldRegisterAcceleratorForCommandId", "Menu.prototype", "_shouldRegisterAcceleratorForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.registerAccelerator??!1}", True)
                                local_t2p_l12731_abe344c070_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l12731_abe344c070_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._getSharingItemForCommandId", "Menu.prototype", "_getSharingItemForCommandId", False, "", 1.0, "function(e){return this.commandsMap[e]?.sharingItem??null}", True)
                                local_t2p_l12732_88d13c48d4_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l12732_88d13c48d4_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._executeCommand", "Menu.prototype", "_executeCommand", False, "", 2.0, "function(e,t){const r=this.commandsMap[t];if(!r)return;const o=s.BaseWindow.getFocusedWindow();r.click(e,o,s.webContents.getFocusedWebContents())}", True)
                                local_t2p_l12733_ecc0d28aa4_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l12733_ecc0d28aa4_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._menuWillShow", "Menu.prototype", "_menuWillShow", False, "", 0.0, "function(){for(const e of Object.keys(this.groupsMap)){this.groupsMap[e].find(e=>e.checked)||null||c.set(this.groupsMap[e][0],!0)}}", True)
                                local_t2p_l12734_cc7234255d_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l12734_cc7234255d_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.popup", "Menu.prototype", "popup", False, "", 0.0, "function(e={}){if(null==e||\"object\"!=typeof e)throw new TypeError(\"Options must be an object\");let{window:t,x:r,y:o,positioningItem:n,sourceType:i,callback:a}=e;a&&\"function\"==typeof a||(a=()=>{}),\"number\"!=typeof r&&(r=-1),\"number\"!=typeof o&&(o=-1),\"number\"!=typeof n&&(n=-1),\"string\"==typeof i&&i||(i=\"mouse\");const c=s.BaseWindow.getAllWindows();if(!(c&&c.includes(t)||(t=s.BaseWindow.getFocusedWindow(),!t&&c&&c.length>0&&(t=c[0]),t)))throw new Error(\"Cannot open Menu without a BaseWindow present\");return this.popupAt(t,e.frame,r,o,n,i,a),{browserWindow:t,x:r,y:o,position:n}}", True)
                                local_t2p_l12735_69177e2046_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l12735_69177e2046_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.closePopup", "Menu.prototype", "closePopup", False, "", 1.0, "function(e){e instanceof s.BaseWindow?this.closePopupAt(e.id):this.closePopupAt(-1)}", True)
                                local_t2p_l12736_3bfecb9774_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l12736_3bfecb9774_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.getMenuItemById", "Menu.prototype", "getMenuItemById", False, "", 1.0, "function(e){const t=this.items;let r=t.find(t=>t.id===e)||null;for(let o=0;!r&&o<t.length;o++){const{submenu:n}=t[o];n&&(r=n.getMenuItemById(e))}return r}", True)
                                local_t2p_l12737_dda369fd1b_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l12737_dda369fd1b_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.append", "Menu.prototype", "append", False, "", 1.0, "function(e){return this.insert(this.getItemCount(),e)}", True)
                                local_t2p_l12738_04854f4aed_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l12738_04854f4aed_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype.insert", "Menu.prototype", "insert", False, "", 2.0, "function(e,t){if((t?t.constructor:void 0)!==s.MenuItem)throw new TypeError(\"Invalid item\");if(e<0)throw new RangeError(`Position ${e} cannot be less than 0`);if(e>this.getItemCount())throw new RangeError(`Position ${e} cannot be greater than the total MenuItem count`);insertItemByType.call(this,t,e),t.overrideReadOnlyProperty(\"menu\",this),this.items.splice(e,0,t),this.commandsMap[t.commandId]=t,t.toolTip&&this.setToolTip(e,t.toolTip),t.icon&&this.setIcon(e,t.icon),t.role&&this.setRole(e,t.role),\"palette\"!==t.type&&\"header\"!==t.type||this.setCustomType(e,t.type),\"darwin\"===process.platform&&t.badge&&this.setBadge(e,t.badge)}", True)
                                local_t2p_l12739_137912313e_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l12739_137912313e_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("Menu.prototype._callMenuWillShow", "Menu.prototype", "_callMenuWillShow", False, "", 0.0, "function(){this.delegate&&this.delegate.menuWillShow(this);for(const e of this.items)e.submenu&&e.submenu._callMenuWillShow()}", True)
                                local_t2p_l12740_5649c1d33d_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l12740_5649c1d33d_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.constructor", "MenuItem.prototype", "constructor", False, "MenuItem", 1.0, "function(e){for(const t in e)t in this||(this[t]=e[t]);if((\"string\"==typeof this.role||this.role instanceof String)&&(this.role=this.role.toLowerCase()),this.submenu=this.submenu||o.getDefaultSubmenu(this.role),null!=this.submenu&&this.submenu.constructor!==n.Menu&&(this.submenu=n.Menu.buildFromTemplate(this.submenu)),null==this.type&&null!=this.submenu&&(this.type=\"submenu\"),\"submenu\"===this.type&&(null==this.submenu||this.submenu.constructor!==n.Menu))throw new Error(\"Invalid submenu\");if(this.overrideReadOnlyProperty(\"type\",o.getDefaultType(this.role)),this.overrideReadOnlyProperty(\"role\"),this.overrideReadOnlyProperty(\"accelerator\",o.getDefaultAccelerator(this.role)),this.overrideReadOnlyProperty(\"submenu\"),this.overrideProperty(\"icon\"),this.overrideProperty(\"label\",o.getDefaultLabel(this.role)),this.overrideProperty(\"accessibilityLabel\",\"\"),this.overrideProperty(\"sublabel\",\"\"),this.overrideProperty(\"toolTip\",\"\"),this.overrideProperty(\"enabled\",!0),this.overrideProperty(\"visible\",!0),this.overrideProperty(\"checked\",!1),this.overrideProperty(\"acceleratorWorksWhenHidden\",!0),this.overrideProperty(\"registerAccelerator\",o.shouldRegisterAccelerator(this.role)),\"darwin\"===process.platform){validateBadge(e.badge);let t=e.badge??void 0;Object.defineProperty(this,\"badge\",{get:()=>t,set:e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}},enumerable:!0})}if(!MenuItem.types.includes(this.type))throw new Error(`Unknown menu item type: ${this.type}`);this.overrideReadOnlyProperty(\"commandId\",++s),Object.defineProperty(this,\"userAccelerator\",{get:()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null,enumerable:!0});const t=e.click;this.click=(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}}", True)
                                local_t2p_l12741_8908c33302_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l12741_8908c33302_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.getDefaultRoleAccelerator", "MenuItem.prototype", "getDefaultRoleAccelerator", False, "", 0.0, "function(){return o.getDefaultAccelerator(this.role)}", True)
                                local_t2p_l12742_dfa25a18b8_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l12742_dfa25a18b8_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.getCheckStatus", "MenuItem.prototype", "getCheckStatus", False, "", 0.0, "function(){return o.shouldOverrideCheckStatus(this.role)?o.getCheckStatus(this.role):this.checked}", True)
                                local_t2p_l12743_a8c5bd522a_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l12743_a8c5bd522a_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.overrideProperty", "MenuItem.prototype", "overrideProperty", False, "", 1.0, "function(e,t=null){null==this[e]&&(this[e]=t)}", True)
                                local_t2p_l12744_f04503f9b6_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l12744_f04503f9b6_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuC_19647926b6("MenuItem.prototype.overrideReadOnlyProperty", "MenuItem.prototype", "overrideReadOnlyProperty", False, "", 2.0, "function(e,t){this.overrideProperty(e,t),Object.defineProperty(this,e,{enumerable:!0,writable:!1,value:this[e]})}", True)
                                local_t2p_l12745_6a41c44651_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l12745_6a41c44651_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l12746_f839eec646_251 = _roots.bind(_Cell(value_251))
                    value_253 = _roots.keep(local_t2p_l12746_f839eec646_251)
                    value_254 = _roots.keep(value_253)
                _roots.operands[0].append(value_254)
                return value_254
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12(state):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("about", "About TAG Menu Reference", "normal", False, "", True, False, "null")
                                local_t2p_l12747_fa4d3ec9df_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l12747_fa4d3ec9df_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("close", "Close Window", "normal", True, "CommandOrControl+W", True, False, "null")
                                local_t2p_l12748_8b661bf4fa_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l12748_8b661bf4fa_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("copy", "Copy", "normal", True, "CommandOrControl+C", False, False, "null")
                                local_t2p_l12749_41b3739ee0_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l12749_41b3739ee0_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("cut", "Cut", "normal", True, "CommandOrControl+X", False, False, "null")
                                local_t2p_l12750_fa34e9f39a_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l12750_fa34e9f39a_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("delete", "Delete", "normal", False, "", True, False, "null")
                                local_t2p_l12751_ee296c96cc_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l12751_ee296c96cc_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("forcereload", "Force Reload", "normal", True, "Shift+CmdOrCtrl+R", True, False, "null")
                                local_t2p_l12752_698d19906c_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l12752_698d19906c_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("front", "Bring All to Front", "normal", False, "", True, False, "null")
                                local_t2p_l12753_33b18f9341_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l12753_33b18f9341_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("help", "Help", "normal", False, "", True, False, "null")
                                local_t2p_l12754_e4624f0bcd_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l12754_e4624f0bcd_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("hide", "Hide TAG Menu Reference", "normal", True, "Command+H", True, False, "null")
                                local_t2p_l12755_4aa670bd02_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l12755_4aa670bd02_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("hideothers", "Hide Others", "normal", True, "Command+Alt+H", True, False, "null")
                                local_t2p_l12756_fab17e6dde_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l12756_fab17e6dde_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("minimize", "Minimize", "normal", True, "CommandOrControl+M", True, False, "null")
                                local_t2p_l12757_2ff919db21_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l12757_2ff919db21_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("paste", "Paste", "normal", True, "CommandOrControl+V", False, False, "null")
                                local_t2p_l12758_4e01ec51ca_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l12758_4e01ec51ca_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("pasteandmatchstyle", "Paste and Match Style", "normal", True, "Cmd+Option+Shift+V", False, False, "null")
                                local_t2p_l12759_d142235068_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l12759_d142235068_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("quit", "Quit TAG Menu Reference", "normal", True, "CommandOrControl+Q", True, False, "null")
                                local_t2p_l12760_23c3a1baa2_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l12760_23c3a1baa2_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("redo", "Redo", "normal", True, "Shift+CommandOrControl+Z", True, False, "null")
                                local_t2p_l12761_7639eb427c_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l12761_7639eb427c_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("reload", "Reload", "normal", True, "CmdOrCtrl+R", True, False, "null")
                                local_t2p_l12762_36f6fd1929_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l12762_36f6fd1929_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("resetzoom", "Actual Size", "normal", True, "CommandOrControl+0", True, False, "null")
                                local_t2p_l12763_a37025a7c8_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l12763_a37025a7c8_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("selectall", "Select All", "normal", True, "CommandOrControl+A", True, False, "null")
                                local_t2p_l12764_d3b08be505_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l12764_d3b08be505_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("services", "Services", "normal", False, "", True, False, "null")
                                local_t2p_l12765_268f5dd47a_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l12765_268f5dd47a_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("recentdocuments", "Open Recent", "normal", False, "", True, False, "null")
                                local_t2p_l12766_60662b2951_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l12766_60662b2951_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("clearrecentdocuments", "Clear Menu", "normal", False, "", True, False, "null")
                                local_t2p_l12767_9c122e793f_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l12767_9c122e793f_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("showsubstitutions", "Show Substitutions", "normal", False, "", True, False, "null")
                                local_t2p_l12768_ffa268220e_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l12768_ffa268220e_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglesmartquotes", "Smart Quotes", "normal", False, "", True, False, "null")
                                local_t2p_l12769_fda1f888a5_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l12769_fda1f888a5_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglesmartdashes", "Smart Dashes", "normal", False, "", True, False, "null")
                                local_t2p_l12770_1341ce9d4b_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l12770_1341ce9d4b_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("toggletextreplacement", "Text Replacement", "normal", False, "", True, False, "null")
                                local_t2p_l12771_9aafd51ecf_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l12771_9aafd51ecf_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("startspeaking", "Start Speaking", "normal", False, "", True, False, "null")
                                local_t2p_l12772_82605a5837_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l12772_82605a5837_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("stopspeaking", "Stop Speaking", "normal", False, "", True, False, "null")
                                local_t2p_l12773_feab20d31f_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l12773_feab20d31f_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("toggledevtools", "Toggle Developer Tools", "normal", True, "Alt+Command+I", True, False, "null")
                                local_t2p_l12774_9af15e00c8_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l12774_9af15e00c8_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglefullscreen", "Toggle Full Screen", "normal", True, "Control+Command+F", True, False, "null")
                                local_t2p_l12775_fe499e8ac0_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l12775_fe499e8ac0_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("undo", "Undo", "normal", True, "CommandOrControl+Z", True, False, "null")
                                local_t2p_l12776_56d2fbbb13_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l12776_56d2fbbb13_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("unhide", "Show All", "normal", False, "", True, False, "null")
                                local_t2p_l12777_88191870bf_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l12777_88191870bf_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("window", "Window", "normal", False, "", True, False, "null")
                                local_t2p_l12778_960183b6ba_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l12778_960183b6ba_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoom", "Zoom", "normal", False, "", True, False, "null")
                                local_t2p_l12779_cf2aabc34f_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l12779_cf2aabc34f_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoomin", "Zoom In", "normal", True, "CommandOrControl+Plus", True, False, "null")
                                local_t2p_l12780_a5ba9520cd_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l12780_a5ba9520cd_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("zoomout", "Zoom Out", "normal", True, "CommandOrControl+-", True, False, "null")
                                local_t2p_l12781_d38fe4113a_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l12781_d38fe4113a_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("togglespellchecker", "Check Spelling While Typing", "checkbox", False, "", True, True, "null")
                                local_t2p_l12782_bf66557828_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l12782_bf66557828_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("appmenu", "TAG Menu Reference", "normal", False, "", True, False, "[{\"role\":\"about\"},{\"type\":\"separator\"},{\"role\":\"services\"},{\"type\":\"separator\"},{\"role\":\"hide\"},{\"role\":\"hideOthers\"},{\"role\":\"unhide\"},{\"type\":\"separator\"},{\"role\":\"quit\"}]")
                                local_t2p_l12783_e200a4bdae_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l12783_e200a4bdae_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("filemenu", "File", "normal", False, "", True, False, "[{\"role\":\"close\"}]")
                                local_t2p_l12784_4884914ab3_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l12784_4884914ab3_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("editmenu", "Edit", "normal", False, "", True, False, "[{\"role\":\"undo\"},{\"role\":\"redo\"},{\"type\":\"separator\"},{\"role\":\"cut\"},{\"role\":\"copy\"},{\"role\":\"paste\"},{\"role\":\"pasteAndMatchStyle\"},{\"role\":\"delete\"},{\"role\":\"selectAll\"},{\"type\":\"separator\"},{\"label\":\"Substitutions\",\"submenu\":[{\"role\":\"showSubstitutions\"},{\"type\":\"separator\"},{\"role\":\"toggleSmartQuotes\"},{\"role\":\"toggleSmartDashes\"},{\"role\":\"toggleTextReplacement\"}]},{\"label\":\"Speech\",\"submenu\":[{\"role\":\"startSpeaking\"},{\"role\":\"stopSpeaking\"}]}]")
                                local_t2p_l12785_aa33bc9ee3_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l12785_aa33bc9ee3_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("viewmenu", "View", "normal", False, "", True, False, "[{\"role\":\"reload\"},{\"role\":\"forceReload\"},{\"role\":\"toggleDevTools\"},{\"type\":\"separator\"},{\"role\":\"resetZoom\"},{\"role\":\"zoomIn\"},{\"role\":\"zoomOut\"},{\"type\":\"separator\"},{\"role\":\"togglefullscreen\"}]")
                                local_t2p_l12786_6c1437ff00_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l12786_6c1437ff00_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("windowmenu", "Window", "normal", False, "", True, False, "[{\"role\":\"minimize\"},{\"role\":\"zoom\"},{\"type\":\"separator\"},{\"role\":\"front\"}]")
                                local_t2p_l12787_0036bce21a_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l12787_0036bce21a_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_menu_metadata_ts_JsMenuR_595bb38a20("sharemenu", "Share", "normal", False, "", True, False, "[]")
                                local_t2p_l12788_0d2c35115b_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l12788_0d2c35115b_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        value_211 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210], 42))
                        local_t2p_l12789_183a032f10_211 = _roots.bind(_Cell(value_211))
                    value_213 = _roots.keep(local_t2p_l12789_183a032f10_211)
                    value_214 = _roots.keep(value_213)
                _roots.operands[0].append(value_214)
                return value_214
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d(state):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("normal", "separator", "submenu", "checkbox", "radio", "header", "palette",)]
                        value_2 = _Vector(value_1, 7)
                        local_t2p_l12790_2434d74e13_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l12790_2434d74e13_2)
                    value_5 = _roots.keep(value_4)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, local_t2p_l12791_8a9fbd967a_0):
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706"
    with state._heap.frame(state, (local_t2p_l12791_8a9fbd967a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12791_8a9fbd967a_0.get()
                value_3 = value_2 == "Menu"
                if value_3:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = [_Cell(item) for item in ("length", "name", "prototype", "getApplicationMenu", "sendActionToFirstResponder", "setApplicationMenu", "buildFromTemplate",)]
                                value_5 = _Vector(value_4, 7)
                                local_t2p_l12792_18ea008b27_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l12792_18ea008b27_5)
                            value_8 = _roots.keep(value_7)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l12791_8a9fbd967a_0.get()
                value_10 = value_9 == "Menu.prototype"
                if value_10:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_11 = [_Cell(item) for item in ("insertItem", "insertCheckItem", "insertRadioItem", "insertSeparator", "insertSubMenu", "setIcon", "setToolTip", "setRole", "setCustomType", "setBadge", "clear", "getItemCount", "getIndexOfCommandId", "popupAt", "closePopupAt", "_getAcceleratorTextAt", "_getUserAcceleratorAt", "_simulateSubmenuCloseSequenceForTesting", "constructor", "_init", "_isCommandIdChecked", "_isCommandIdEnabled", "_shouldCommandIdWorkWhenHidden", "_isCommandIdVisible", "_getLabelForCommandId", "_getAccessibilityLabelForCommandId", "_getSecondaryLabelForCommandId", "_getIconForCommandId", "_getAcceleratorForCommandId", "_shouldRegisterAcceleratorForCommandId", "_getSharingItemForCommandId", "_executeCommand", "_menuWillShow", "popup", "closePopup", "getMenuItemById", "append", "insert", "_callMenuWillShow",)]
                                value_12 = _Vector(value_11, 39)
                                local_t2p_l12793_b2665e60db_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l12793_b2665e60db_12)
                            value_15 = _roots.keep(value_14)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l12791_8a9fbd967a_0.get()
                value_17 = value_16 == "MenuItem"
                if value_17:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_18 = [_Cell(item) for item in ("length", "name", "prototype", "types",)]
                                value_19 = _Vector(value_18, 4)
                                local_t2p_l12794_e0bd963da3_19 = _roots.bind(_Cell(value_19))
                            finally:
                                _roots.heap.poll()
                            value_21 = _roots.keep(local_t2p_l12794_e0bd963da3_19)
                            value_22 = _roots.keep(value_21)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l12791_8a9fbd967a_0.get()
                value_24 = value_23 == "MenuItem.prototype"
                if value_24:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = [_Cell(item) for item in ("constructor", "getDefaultRoleAccelerator", "getCheckStatus", "overrideProperty", "overrideReadOnlyProperty",)]
                                value_26 = _Vector(value_25, 5)
                                local_t2p_l12795_5133adfc5a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l12795_5133adfc5a_26)
                            value_29 = _roots.keep(value_28)
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l12796_65227bf82a_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l12796_65227bf82a_30)
                    value_33 = _roots.keep(value_32)
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_metadata_ts_t2p_ine_87fc0b5f36(state) -> None:
    "Generated function: fn_t2p_rt_electron_menu_metadata_ts_t2p_ine_87fc0b5f36"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
