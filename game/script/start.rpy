init -100 python:
    import random
    import math
    import typing
    import copy
    from typing import List, Tuple, T


screen start_screen():
    modal True
    zorder 20

    vbox:
        xalign 0.5
        yalign 0.5
        textbutton _("Start Adventure!"):
            action [Hide("start_screen"),Jump("adventure_setup_label")]

        textbutton _("Demo Adventure!"):
            action [Hide("start_screen"),Jump("demo_setup_label")]
        textbutton _("Demo Joystick!"):
            action [Hide("start_screen"),Jump("demo_joystick_label")]

label start:
    show screen start_screen()
    pause
    return