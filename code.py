import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.modules.macros import Macros

keyboard=KMKKeyboard()
macros = Macros()
keyboard.modules.append(macros)

keyboard.col_pins = (board.GP0, board.GP1, board.GP2, board.GP3)
keyboard.row_pins = (board.GP4,)

#Key 1 is for website
WEBSITE_LINK = KC.M("https://wecare4cancer.com\n")

# key 2 types care 4 cancer
PHRASE_TEXT = KC.M("Care 4 Cancer")

keyboard.keymap=[
  [WEBSITE_LINK, PHRASE_TEXT, KC.TRNS, KC.TRNS]
]

if __name__=='__main__':
  keyboard.go()
