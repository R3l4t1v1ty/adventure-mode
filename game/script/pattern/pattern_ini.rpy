
init 2 python:

    rpgdb.pattern_mngr = PatternManager()
    pm = rpgdb.pattern_mngr

    pm.add_pattern(key="cone",
        pattern=
        [
        ["f","f","f","e","e","e","e","e"],
        ["f","e","e","e","e","e","e","e"],
        ["s","e","e","e","e","e","e","e"],
        ["f","e","e","e","e","e","e","e"],
        ["f","f","f","e","e","e","e","e"],
        ],
        start=(2,0))

    pm.add_pattern(key="elipse",
        pattern=
        [
        ["f","f","f","e","e","f","f","f"],
        ["f","e","e","e","e","e","e","f"],
        ["s","e","e","e","e","e","e","e"],
        ["f","e","e","e","e","e","e","f"],
        ["f","f","f","e","e","f","f","f"],
        ],
        start=(2,0))

    pm.add_pattern(key="3holes",
        pattern=
        [
        ["f","e","e","e","e","e","e","e"],
        ["f","e","e","e","e","e","e","e"],
        ["s","e","f","e","f","e","f","e"],
        ["f","e","e","e","e","e","e","e"],
        ["f","e","e","e","e","e","e","e"],
        ],
        start=(2,0))
        
    pm.add_pattern(key="zigzag",
        pattern=
        [
        ["f","e","e","e","f","e","e","e"],
        ["f","e","e","e","f","e","e","e"],
        ["s","e","f","e","f","e","f","e"],
        ["f","e","f","e","e","e","f","e"],
        ["f","e","f","e","e","e","f","e"],
        ],
        start=(2,0))