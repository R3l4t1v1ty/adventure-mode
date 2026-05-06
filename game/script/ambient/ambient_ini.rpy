init 3 python:
    
    rpgdb.ambient_mngr = AmbientManager()

    am = rpgdb.ambient_mngr

    orderforest = am.add_ambient("orderforest","Alumina Woods",rpgdb.pattern_mngr.make_pack([]))
    orderforest.reventpack = REventPack()
    orderforest.objectpack = ObjectPack()
    am.add_ambient("hellforest","Syn Forest",rpgdb.pattern_mngr.make_pack([]))

    am.add_ambient("sewers","Sewer Depths",rpgdb.pattern_mngr.make_pack([]))