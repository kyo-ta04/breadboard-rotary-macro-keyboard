# KB_3key_RotaryEncoder
# WeAct Studio RP2350B CoreBoard + Pico2ROMEmuCB
#
# A- GP20
# B- GP15
# 
# COM(5)  - 3V3
# BLUE(4) - GP17
# SW(3)   - GP16
# GREEN(2)- GP21
# RED(1)  - GP22
# 
# ROW - GP19
# COL1 - GP24
# COL2 - GP18
# COL3 - GP23
#

import digitalio
import board

from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.hid import HIDModes
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.modules.holdtap import HoldTap
from kmk.modules.macros import Macros, Press, Release, Tap
from kmk.extensions.LED import LED, AnimationModes

keyboard = KMKKeyboard()

# モジュールの追加
layers = Layers()
encoder_handler = EncoderHandler()
hold_tap = HoldTap()
macros = Macros()
keyboard.modules = [layers, encoder_handler, hold_tap, macros]

# extensions
led = LED(led_pin=[board.GP22, board.GP21, board.GP17],brightness=100)
keyboard.extensions.append(led)

keyboard.col_pins = (board.GP24, board.GP18, board.GP23, )
keyboard.row_pins = (board.GP19, )

# ダイオードの方向 = 列→行
keyboard.diode_orientation = DiodeOrientation.COLUMNS
# デバッグ無効 (Trueにするとターミナルにデバッグメッセージが出力される)
keyboard.debug_enabled = True

encoder_handler.pins = ((board.GP20, board.GP15, board.GP16, False,4,digitalio.Pull.DOWN),)

keyboard.keymap = [
[ # デフォルトのレイヤ (レイヤ0)
    KC.LCTRL(KC.C), KC.LCTRL(KC.V), KC.LSFT],
[ # レイヤ1
    KC.LCTRL(KC.C), KC.LCTRL(KC.V), KC.LSFT],
[ # レイヤ2
    KC.LCTRL(KC.C), KC.LCTRL(KC.V), KC.LSFT],
]

Rs0 = KC.MACRO(
    Tap(KC.TO(0)), Tap(KC.LED_SET(100,0)), Tap(KC.LED_SET(100,1)), Tap(KC.LED_SET(100,2)),
)

Rs1 = KC.MACRO(
    Tap(KC.TO(1)), Tap(KC.LED_SET(0,0)), Tap(KC.LED_SET(100,1)), Tap(KC.LED_SET(100,2)),
)

Rs2 = KC.MACRO(
    Tap(KC.TO(2)), Tap(KC.LED_SET(100,0)), Tap(KC.LED_SET(0,1)), Tap(KC.LED_SET(100,2)),
)

encoder_handler.map = [
    ((KC.LEFT, KC.RIGHT, Rs1 ),), # layer0
    ((KC.UP, KC.DOWN,    Rs2 ),), # layer1
    ((KC.PGUP, KC.PGDN,  Rs0 ),), # layer2
]

if __name__ == '__main__':
    keyboard.go(hid_type=HIDModes.USB) # USB HID有効
