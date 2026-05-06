
screen adventure_demo_screen(adv):
    modal True
    zorder 20

    vbox:
        box_wrap True

        for m in adv.maps:
            textbutton _(m.start.event.key):
                action [Function(adv.set_rpgma,m=m),Hide("adventure_demo_screen"),Jump("specific_room")]

screen asdasd(rpgma):
    modal True
    zorder 20
    add rpgma
    textbutton _("Exit"):
        action [Hide("asdasd"),Jump("demo_setup_label")]

label specific_room:
    show screen asdasd(demo_adventure.rpgma)
    pause
label demo_setup_label:
    
    $ demo_adventure = rpgdb.create_demo_adventure("orderforest")
    label demo_adventure_show_label:
        show screen adventure_demo_screen(adv=demo_adventure)
        pause
        jump demo_adventure_show_label