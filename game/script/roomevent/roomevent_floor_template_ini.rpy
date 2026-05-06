init 2 python:
    ft = RoomEvent.floor_templates

    ft10 = ft[(1,0)] # no, short, mid, long, wave
    ft01 = ft[(0,1)] # no, short, mid, long, midleft, midright
    ft20 = ft[(2,0)] # no, str, strmid, wave, split
    ft02 = ft[(0,2)] # no, str, strleft, strright, split
    ft11 = ft[(1,1)] # no, str, diag, split, strright, strmid
    ft21 = ft[(2,1)] # no, str, triangle, strmid, split, splitup, splitleft, splitright, splitleftstr, splitrightstr
    ft12 = ft[(1,2)] # no, str, triangle, split, splitleft, splitup, splitdown, 
    ft22 = ft[(2,2)] # no, str, split, splitup, splitdown, splitleft, splitright, diamond
    
###############################################################################################
######################################### (1,0) ###############################################
###############################################################################################

    ft10["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft10["short"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft10["mid"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True, False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft10["long"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft10["wave"] = [
        [False,False,False,False,False,False,True ,True ,True ,True ,True ,False,False],
        [False,False,False,False,False,False,True ,False,False,False,True ,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,True ,False,False],
        [True ,True ,False,True ,False,False,True ,False,False,True ,True ,True ,False],
        [False,False,False,True ,False,False,True ,False,False,True ,True ,True ,False],
        [False,False,False,True ,True ,True ,True ,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (0,1) ###############################################
###############################################################################################

    ft01["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft01["short"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft01["mid"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft01["long"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft01["midleft"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft01["midright"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,True ,True ,True ,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (2,0) ###############################################
###############################################################################################

    ft20["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft20["str"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft20["strmid"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft20["wave"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,True ,True ,False,False,False,False],
        [False,False,False,True ,False,False,False,False,True ,False,False,False,False],
        [True ,True ,True ,True ,False,False,False,False,True ,False,False,True ,True ],
        [False,False,False,False,False,False,False,False,True ,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft20["split"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (0,2) ###############################################
###############################################################################################

    ft02["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft02["str"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft02["strleft"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft02["strright"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,True ,True ,True ,True ,True ,True ,False],
        [False,False,False,False,False,False,True ,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft02["split"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (1,1) ###############################################
###############################################################################################

    ft11["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft11["str"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft11["diag"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,False,False,False,False,False,False,False],
        [True ,True ,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft11["split"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft11["strright"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,True ,True ,True ,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,True ,True ,True ,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft11["strmid"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (2,1) ###############################################
###############################################################################################

    ft21["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["str"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["triangle"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,True ,True ,True ,False,False,False],
        [False,True ,True ,True ,False,False,False,False,False,True ,True ,True ,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["strmid"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,True ,True ,True ,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["split"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["splitup"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["splitleft"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,False,False,False,False,False,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["splitright"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["splitleftstr"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,True ,True ,True ,False,False,False],
        [False,False,False,False,False,False,False,False,False,True ,True ,True ,False],
        [True ,False,False,False,False,False,False,False,False,False,False,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft21["splitrightstr"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,False,False,False,False,False,False,False],
        [True ,True ,False,False,False,False,False,False,False,False,False,False,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (1,2) ###############################################
###############################################################################################

    ft12["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft12["str"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft12["split"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft12["triangle"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,False,False,False],
        [True ,True ,False,False,False,False,True ,False,False,False,False,False,False],
        [False,True ,True ,True ,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft12["splitleft"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft12["splitup"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft12["splitdown"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

###############################################################################################
######################################### (2,2) ###############################################
###############################################################################################

    ft22["no"] = [
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False]
    ]

    ft22["str"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["split"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,False,False,False,False,False,False,False,False,False,False,False,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["splitup"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["splitdown"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,False,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["splitleft"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,False,False,False,False,False,True ,True ,True ,True ,True ,True ,True ],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["splitright"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [True ,True ,True ,True ,True ,True ,True ,False,False,False,False,False,True ],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]

    ft22["diamond"] = [
        [False,False,False,False,False,False,True ,False,False,False,False,False,False],
        [False,False,False,True ,True ,True ,True ,True ,True ,True ,False,False,False],
        [False,True ,True ,True ,False,False,False,False,False,True ,True ,True ,False],
        [True ,True ,False,False,False,False,False,False,False,False,False,True ,True ],
        [False,True ,True ,True ,False,False,False,False,False,True ,True ,True ,False],
        [False,False,False,True ,True ,True ,True ,True ,True ,True ,False,False,False],
        [False,False,False,False,False,False,True ,False,False,False,False,False,False]
    ]