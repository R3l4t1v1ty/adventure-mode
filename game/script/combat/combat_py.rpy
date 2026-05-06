init python:
    """
    RULESET:
    I - card types:
        1) Attack Cards - These are cards that deal damage to enemies, they can have another effect but dealing damage is a must.
        2) Skill Cards - These cards are everything else.
        3) Negative Cards - These cards are crowd control or curses.

    II - about cards:
        - cards have base mana cost of 0-3
        - there are 3 tiers of cards:
            1) common - These cards are always available in any amount, they don't have any restraints.
            2) rare - Rare cards are crafted via materials. These cards can be upgraded to 'Infernal'/'Atomic' versions.
            3) unique - There is only one copy of these cards, they are unlocked via campaign or events.
        - a deck consists of at least 10 cards without an upper limit.

    III - turn cycle:
        1) Start phase
            - card draw
            - mana reset
            - start of turn effects
        2) Play phase
            - play cards until pressing end of turn button
            - check draw pile
            - check discard pile
        3) End phase
            - hand discard
            - end of turn effects

    IV - base character stats:
        1) STR - Increases maximum HP.
        2) DEX - Increases card drawn each turn.
        3) INT - Increases soft mana cap.
    
    V - card game stats:
        1) HP - Health points, durability etc, can be increased through trinkets and STR increase.
        2) Shield - Protects HP. It's automatically lost at the start of your new turn. Can be gained through cards and trinkets.
        3) Crit Chance - Chance that an attack will deal double damage. Increased via CHA.
        4) Mana - Resource for using cards. There is soft mana cap that is refreshed each turn, but card effects can bypass that soft cap. Unused mana is wasted. Soft mana cap is increased by INT.  
        5) Card Draw - Number of cards drawn each turn. It is increased via DEX. 

    VI - trinkets:
        - There is a maximum of 5 trinkets.
        - Trinkets are items that give certain effect .
        - Trinkets are crafted or gained through campaign.
        - Some trinkets can grant base stats.

    VII - card keywords:
        - damage - removes HP
        - heal - restores HP
        - shield - protects HP
        - draw - draw certain amount of cards
        - discard - discard certain amount of cards
        - seek - find exactly one card from draw pile
        - return - find exactly one card from discard pile
        - echo - card returns to hand at the begining of the next turn if played this turn and not already in hand
        - replenish - restore certain amount of mana
        - overflowing - buff - gain certain amount of mana next turn
        - ignite - debuff - attacks apply debuff equal to 1/4 od damage dealt as damage over time debuff (similar to poison) #nemu
        - fade - debuff -attack apply debuff that reduces damage dealt by 10% and increases damage taken by 10%, stack up to 5 times. #ayumu
        - unstable - if this card is not played, it detonates and deals certain amount of damage to the player.
        - break - remove shield
        - weak - debuff - deal 30% less damage
        - vulnerable - debuff - recieve 50% more damage
        - poison - debuff - similar to ignite, but monsters have it
        - bound - debuff - next time you draw a card, draw 1 less card and remove one stack of bound
        - drained - debuff - next time you would gain mana, gain 1 less mana and remove one stack of drained
        - x - spends all mana
        - exhaust - remove from the game after using it
        - create - adds new cards in hand/deck
    
    VIII - targeting:
        1) Targeted - select the card and set it's target
        2) AoE - activate by dragging it out of hand
        3) Random - activate by dragging it out of hand
        4) Self - activate by dragging it out of hand
        - AoE, Random and Self are the same from players perspective
    """
    class CombatGame(renpy.Displayable):
        def __init__(self, player :CombatCharacter, enemies :List['CombatEnemy'], ambient :Ambient) -> None:
            super().__init__()        
            self.player = player
            self.enemies = enemies
            self.ambient = ambient

