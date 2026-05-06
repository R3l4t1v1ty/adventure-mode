init python:
    class CombatCard:
        base_path = ""
        def __init__(self, key :str, name :str, tip :str, rarity :str, character :str, mana_cost :int, target_type :str, tags :List[str]):
            self.key = key
            self.name = name
            self.tip = tip 
            self.rarity = rarity
            self.character = character

            self.mana_cost = mana_cost
            
            self.disp = create_disp()

            self.tags = tags

        def create_disp(self) -> 'Composite':
            pass

        def get_cost(self,player):
            if 'x' in self.tags:
                return player.get_remaining_mana()
            return self.mana_cost
        
        def play(self, player,targets):
            for tag in self.tags:
                pass

    class CardFieryClaws(CombatCard):
        def __init__(self):
            super().__init__("fiery_claw","Fiery Claw","attack","common","nemu",0,"target",['damage','ignite'])
            # deals 10 damage
        def play(self, player, target :'CombatEnemy'):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)
            

    class CardFirebolt(CombatCard):
        def __init__(self):
            super().__init__("firebolt","Firebolt","attack","common","nemu",1,"target",['damage','ignite','draw'])
            # deals 10 damage and draw a card
        def play(self,player,target :'CombatEnemy'):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)


    class CardFireball(CombatCard):
        def __init__(self):
            super().__init__("fireball","Fireball","attack","common","nemu",1,"aoe",['damage','ignite'])
        def play(self,player,targets :List['CombatEnemy']):
            for target in targets:
                dealt = target.recieve_attack(dmg=self.dmg)
                ignite = target.recieve_ignite(dmg=dealt)

    class CardFlameblast(CombatCard):
        def __init__(self):
            super().__init__("flameblast","Flameblast","attack","common","nemu",2,"target",['damage','unstable','ignite'])
        def play(self,player,target):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)
        def explode(self,player):
            player.self_damage(dmg=self.exp_dmg)


    class CardHeatingUp(CombatCard):
        def __init__(self):
            super().__init__("heating_up","Heating Up","attack","common","nemu",2,"target",['replenish','damage','ignite'])
            # deal 20 damage. if this kills an enemy, restore 2 mana
        def play(self,player,target):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)
            if not target.is_alive():
                player.replenish(self.mana_replenish)

    class CardCombust(CombatCard):
        def __init__(self):
            super().__init__("combust","Combust","attack","rare","nemu",1,"aoe",['damage','unstable','ignite'])
            # deal 5 damage to self, deal 20 dmg to all enemies
        def play(self,player,targets):
            player.self_damage(dmg=self.self_dmg)
            for target in targets:
                dealt = target.recieve_attack(dmg=self.dmg)
                ignite = target.recieve_ignite(dmg=dealt)

    class CardPurifyingFlame(CombatCard):
        def __init__(self):
            super().__init__("purifying_flame","Purifying Flame","attack","rare","nemu",2,"target",['damage','break','ignite'])
            # remove all shield, then deal 25(35) damage
        def play(self,player,target):
            rma = target.remove_armor()
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)

    class CardCorruptingFlame(CombatCard):
        def __init__(self):
            super().__init__("corrupting_flame","Corrupting Flame","attack","rare","nemu",2,"target",['damage','vulnerable','weak','ignite'])
            # deal 20(25) damage and apply 1(2) stacks of vulnerable and weak
        def play(self,player,target):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)
            target.recieve_vulnerable(vul=self.vul)
            target.recieve_weak(weak=self.weak)

    class CardSchorchingRay(CombatCard):
        def __init__(self):
            super().__init__("schorching_ray","Schorching Ray","attack","rare","nemu",3,"target",['damage','vulnerable','ignite'])
            # deal 30(40) damage, apply 3 vulnerable
        def play(self,player,target):
            dealt = target.recieve_attack(dmg=self.dmg)
            ignite = target.recieve_ignite(dmg=dealt)
            target.recieve_vulnerable(vul=self.vul)
            

    class CardUncontrolledBlaze(CombatCard):
        def __init__(self):
            super().__init__("blazing_salvo","Blazing Salvo","attack","rare","nemu",3,"target",['damage','ignite'])
            # deal 50(70) damage, any overflowing damage is dealt to all other characters (including self)
        def play(self,player,enemies,target):
            ehp = target.hp
            dealt = target.recieve_attack(dmg=self.dmg)
            if dealt > ehp:
                aoedmg = dealt - ehp
                for enemy in enemies:
                    if enemy is not target:
                        d1 = enemy.recieve_attack(dmg=aoedmg)
                        d1 = enemy.recieve_ignite()
            ignite = target.recieve_ignite(dmg=dealt)

    
    class CardSiphoningRay(CombatCard):
        def __init__(self):
            super().__init__("siphoning_ray","Siphoning Ray","attack","unique","nemu",0,"target",['damage','heal','ignite'])
            # remove all ignite stacks, deal damage to the enemy and heal self equal to the number of removed stacks
        def play(self,player,enemies,target):
            ign = target.remove_ignite()
            target.recieve_damage(dmg=ign)
            player.heal(amount=ign)
            ##### questionable

    class CardBlazingSalvo(CombatCard):
        def __init__(self):
            super().__init__("blazing_salvo","Blazing Salvo","attack","unique","nemu",-1,"random",['damage','ignite'])
            # spend all mana and deal 15 damage for each mana spent to random target
        def play(self,player,enemies,target):
            for _ in range(player.get_remaining_mana()):
                dealt = target.recieve_attack(dmg=self.dmg)
                ignite = target.recieve_ignite(dmg=dealt)



    
    class CardFlameSurge(CombatCard):
        def __init__(self):
            super().__init__("flame_surge","Flame Surge","skill","common","nemu",0,"self",['replenish'])
            # restore 2 mana
        def play(self,player,enemies,target):
            player.replenish(self.mana_replenish)
    
    class CardFlameBandage(CombatCard):
        def __init__(self):
            super().__init__("flame_bandage","Flame Bandage","skill","common","nemu",1,"self",['heal'])
            # restore 10 hp
        def play(self,player,enemies,target):
            player.heal(heal=self.heal)

    class CardFlameInfusion(CombatCard):
        def __init__(self):
            super().__init__("flame_infusion","Flame Infusion","skill","common","nemu",2,"target",['heal','ignite'])
            # add 10 ignite to an enemy, heal for the amount equal to ignite stacks on targeted enemy
        def play(self,player,enemies,target):
            target.recieve_ignite(dmg=self.ignite,attack=False)
            ign = target.get_ignite()
            player.heal(heal=ign)


    class CardFlameSalvation(CombatCard):
        def __init__(self):
            super().__init__("flame_salvation","Flame Salvation","skill","common","nemu",1,"target",['heal','draw'])
            # heal for 5, draw cards equal to the number of enemies
        def play(self,player,enemies,target):
            player.heal(heal=self.heal)
            player.draw(draw=len(enemies))
    class CardEmber(CombatCard):
        def __init__(self):
            super().__init__("ember","Ember","skill","common","nemu",0,"self",['heal','draw','replenish'])
            # heal for 5, draw a card, gain 1 mana
        def play(self,player,enemies,target):
            player.heal(heal=self.heal)
            player.draw(draw=self.draw)
            player.replenish(mana=self.mana)

    class CardDyingFire(CombatCard):
        def __init__(self):
            super().__init__("dying_fire","Dying Fire","skill","rare","nemu",1,"self",['exhaust','create'])
            # add 2(3) embers into your hand
        def play(self,player,enemies,target):
            player.add_to_hand(key="ember",amount=self.amount)

    class CardToAshes(CombatCard):
        def __init__(self):
            super().__init__("to_ashes","To Ashes","skill","rare","nemu",3,"aoe",['ignite'])
            # applies 20(30) ignite stacks to all enemies
        def play(self,player,enemies,target):
            for enemy in enemies:
                enemy.recieve_ignite(dmg=self.dmg,attack=False)

    class CardFierySpirit(CombatCard):
        def __init__(self):
            super().__init__("fiery_spirit","Fiery Spirit","skill","rare","nemu",-1,"self",['overflowing','x'])
            # spend all mana, gain double(triple) at the start of the next turn
        def play(self,player,enemies,target):
            player.player.get_remaining_mana()
    class CardSearingCry(CombatCard):
        def __init__(self):
            super().__init__("searing_cry","Searing Cry","skill","rare","nemu",-1,"self",['heal','x'])
            # restore 10(15)hp for every mana spent
    
    class CardEmpower(CombatCard):
        def __init__(self):
            super().__init__("empower","Empower","skill","rare","nemu",1,"self",['heal','overflowing','exhaust'])
            # restore 10hp, gain 1(2) additional mana next turn 


    class CardPyroclasm(CombatCard):
        def __init__(self):
            super().__init__("pyroclasm","Pyroclasm","skill","unique","nemu",-1,"aoe",['x','ignite','weak','vulnerable','exhaust'])
            # for each mana spent, apply 10 ignite stacks, 1 weak stack and 1 vulnerable stack

    class CardIncinerate(CombatCard):
        def __init__(self):
            super().__init__("incinerate","Incinerate","skill","unique","nemu",3,"target",['ignite','echo'])
            # double ignite stacks on target

    

    
    
