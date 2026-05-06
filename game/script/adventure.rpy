
screen adventure_screen(adv):
    modal True
    zorder 20
    key "toggle_skip" action [NullAction()]
    key "hide_windows" action [NullAction()]
    
    key "K_w" action [NullAction()]
    key "K_a" action [NullAction()]
    key "K_s" action [NullAction()]
    key "K_d" action [NullAction()]
    add adv.rpgma

    textbutton _("Exit"):
        action [Hide("adventure_screen"),Jump("adventure_end_label")]

    

screen adventure_screen(adv):
    variant "mobile"
    modal True
    zorder 20
    key "toggle_skip" action [NullAction()]
    key "hide_windows" action [NullAction()]
    add adv.rpgma

    textbutton _("Exit"):
        action [Hide("adventure_screen"),Jump("adventure_end_label")]
    


label adventure_setup_label:
    $ adventure = rpgdb.create_adventure("orderforest")
    $ renpy.block_rollback()
    label adventure_show_label:
        show screen adventure_screen(adv=adventure)
        pause
        jump adventure_show_label

label adventure_end_label:
    $ adventure = None
    jump start