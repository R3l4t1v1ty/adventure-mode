init python:
    class Action:

        # this class is a set of methods for resolving various actions between origin and target
        # every method gives a dictionary of important values that are produced during resolution of that action
        # example:
        # damage returns:
        # 'dealt' : int - damage dealt to the target
        # 'dead' : bool - was it a killing blow
        # 'shielded' : int - amount of damage shielded
        #
        # Some actions produce effects 
        @staticmethod
        def damage(origin,target,value) -> dict: # possible keys: 
            pass
        @staticmethod
        def damage_peek(origin,target,value) -> dict: # possible keys:
            pass
        @staticmethod
        def heal(origin,target,value) -> dict: # possible keys: 
            pass
        @staticmethod
        def ignite(origin,target,value,attack=False) -> dict: # possible keys:  
            pass
        @staticmethod
        def fade(origin,target,value) -> dict: # possible keys:
            pass
        @staticmethod
        def shield(origin,target,value) -> dict: # possible keys:
            pass
        @staticmethod
        def draw(player,value) -> dict: # possible keys:
            pass
        @staticmethod
        def create(player,value,card_key) -> dict: # possible keys:
            pass
        @staticmethod
        def discard(player,value):
            pass
        @staticmethod
        def seek(player):
            pass
        @staticmethod
        def return_card(player):
            pass
        @staticmethod
        def echo(player,card):
            pass
        @staticmethod
        def replenish(player,value):
            pass
        @staticmethod
        def break_shield(origin,target):
            pass
        @staticmethod
        def weak(origin,target,value):
            pass
        @staticmethod
        def vulnerable(origin,target,value):
            pass
        @staticmethod
        def poison(origin,target,value):
            pass


    class Effect:
        def __init__(self):
            pass

    class EffectIgnite(Effect):
        def __init__(self):
            pass

    class EffectFade(Effect):
        pass

    class EffectShield(Effect):
        pass

    class EffectEcho(Effect):
        pass

    class EffectOverflowing(Effect):
        pass

    class EffectUnstable(Effect):####
        pass

    class EffectWeak(Effect):
        pass

    class EffectVulnerable(Effect):
        pass

    class EffectPoison(Effect):
        pass

    class EffectBound(Effect):
        pass

    class EffectDrained(Effect):
        pass

    class EffectX(Effect):
        pass

    class EffectExhaust(Effect):
        pass

