# KB_3key_RotaryEncoder

import digitalio
import board

from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.hid import HIDModes
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.modules.holdtap import HoldTap
# マクロ
from kmk.modules.macros import Macros, Press, Release, Tap

#from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.led import LED, AnimationModes

keyboard = KMKKeyboard()

# モジュールの追加
layers = Layers()
encoder_handler = EncoderHandler()
hold_tap = HoldTap()
macros = Macros()
keyboard.modules = [layers, encoder_handler, hold_tap, macros]

# extensions
led = LED(led_pin=[board.GP14, board.GP13, board.GP12], brightness=100, animation_mode=AnimationModes.BREATHING)
keyboard.extensions.append(led)
#keyboard.extensions.append(MediaKeys())

keyboard.col_pins = (board.GP2, board.GP3, board.GP4, )
keyboard.row_pins = (board.GP8, )

# ダイオードの方向 = 列→行
keyboard.diode_orientation = DiodeOrientation.COLUMNS
# デバッグ無効 (Trueにするとターミナルにデバッグメッセージが出力される)
keyboard.debug_enabled = True

encoder_handler.pins = ((board.GP16, board.GP17, board.GP15, False,4,digitalio.Pull.DOWN),)

#led_r = digitalio.DigitalInOut(board.GP14)
#led_r.direction = digitalio.Direction.OUTPUT
#led_g = digitalio.DigitalInOut(board.GP13)
#led_g.direction = digitalio.Direction.OUTPUT
#led_b = digitalio.DigitalInOut(board.GP12)
#led_b.direction = digitalio.Direction.OUTPUT


def LED_SET0(keyboard):
    print("LED_STEP0")
#    rgb.set_rgb_fill((255,255,255))
#    rgb.show()

def LED_SET1(keyboard):
    print("LED_STEP1")
#    rgb.set_rgb_fill((0,0,255))
#    rgb.show()

def LED_SET2(keyboard):
    print("LED_STEP2")
#    rgb.set_rgb_fill((0,255,0))
#    rgb.show()

Def = KC.MACRO(
    Tap(KC.TO(0)),
    LED_SET0,
)

Num = KC.MACRO(
    Tap(KC.MO(1)),
    LED_SET1,
)

Fn  = KC.MACRO(
    Tap(KC.TO(2)),
    LED_SET2,
)

keyboard.keymap = [
[ # デフォルトのレイヤ (レイヤ0)
#    KC.LCTRL(KC.C), KC.LCTRL(KC.V),KC.LSFT],
    KC.LED_SET(80, 0), KC.LCTRL(KC.V),KC.LSFT],
[ # デフォルトのレイヤ (レイヤ1)
    KC.LCTRL(KC.C), KC.LCTRL(KC.V),KC.LSFT],
[ # デフォルトのレイヤ (レイヤ2)
    KC.LCTRL(KC.C), KC.LCTRL(KC.V),KC.LSFT],
]

# Rotary Encoder (1 encoder / 1 definition per layer)
encoder_handler.map = [
    ((KC.LEFT, KC.RIGHT,KC.TO(1)),), # Standard
    ((KC.UP, KC.DOWN,KC.TO(2)),), # Extra
    ((KC.PGUP, KC.PGDN,KC.TO(0)),), # NumPad not yet properly configured
#    ((KC.A, KC.Z),), # Gaming not yet properly configured
]

if __name__ == '__main__':
    keyboard.go(hid_type=HIDModes.USB) # USB HID有効
