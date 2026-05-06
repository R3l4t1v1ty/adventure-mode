init 4 python:
    ofop = rpgdb.ambient_mngr.get("orderforest").objectpack
    oftp = rpgdb.ambient_mngr.get("orderforest").texpack
###############################################################################################################
############################################### DECOR OBJECTS #################################################
###############################################################################################################

    ofop.add_obj("flowers", MoveAreaObject("images/ambients/orderforest/flower.png",0,0,120,120))
    ofop.add_obj("bush", MoveAreaObject("images/ambients/orderforest/bush.png",0,0,120,120))
    ofop.add_obj("stump", MoveAreaObject("images/ambients/orderforest/stump.png",0,0,120,120))
    ofop.add_obj("rock", MoveAreaObject("images/ambients/orderforest/rock.png",0,0,120,120))
    ofop.add_obj("lake", MoveAreaObject("images/ambients/orderforest/lake.png",0,0,120,120))

    oftp.add_autotex("rock","images/ambients/orderforest/auto_rock.png")
    oftp.add_autotex("lake","images/ambients/orderforest/auto_lake.png")
    oftp.add_autotex("stump","images/ambients/orderforest/auto_stump.png")
    oftp.add_autotex("bush","images/ambients/orderforest/auto_bush.png")

    ofop.add_obj("bossactivator1", MoveAreaObject("",0,0,0,0))
    ofop.add_obj("bossactivator2", MoveAreaObject("",0,0,0,0))
    ofop.add_obj("bossactivator3", MoveAreaObject("",0,0,0,0))

###############################################################################################################
############################################### SPECIFIC OBJECTS ##############################################
###############################################################################################################
    
    ofop.add_obj("mana_hungry_tree", MoveAreaSummoner("", 0, 0, 0, 0, 2, "Mana-Hungry Tree","mana_hungry_bubble",-1,2))
    ofop.add_obj("mana_hungry_bubble", MoveAreaErraticBubble("", 0, 0, 0, 0, 2, "Siphon Bubble", 5, ["mana_drain"]))

###############################################################################################################
############################################### PICKUP OBJECTS ################################################
###############################################################################################################

    # def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, item_key :str, amount :list[int]) -> None:

    ofop.add_obj("pickup1", MoveAreaPickup("Shadowleaf",0,0,0,0,1,"Shadowleaf","shadowleaf", [1,2,3]))
    ofop.add_obj("pickup2", MoveAreaPickup("Shroomie Powder",0,0,0,0,1,"Shroomie Powder", "shroomie_powder", [-1,69,420]))
    ofop.add_obj("pickup3", MoveAreaPickup("Deep Moss Ore",0,0,0,0,1,"Deep Moss Ore", "deep_moss_ore", [1]))

###############################################################################################################
###################################################### NPCS ###################################################
###############################################################################################################

    # def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, label) -> None:

    ofop.add_obj("poison_shroomie", MoveAreaNPC("",0,0,0,0,3, "Poison Shroomie", "adv_poison_shroomie_label")) # unq
    ofop.add_obj("yellow_shroomie", MoveAreaNPC("",0,0,0,0,3, "Yellow Shroomie", "adv_yellow_shroomie_label")) # unq
    ofop.add_obj("water_nymph", MoveAreaNPC("",0,0,0,0,3, "Water Nymph", "adv_water_nymph_label")) # lewd

###############################################################################################################
#################################################### ENEMIES ##################################################
###############################################################################################################

    # def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, enemies :list[str]) -> None:

    ofop.add_obj("boar_pack", MoveAreaEnemy("",0,0,0,0,3, "Pack of Boars",["big_boar","boar","boar"]))