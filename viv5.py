#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu May 14 11:42:22 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu May 14 10:16:22 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Apr 19 14:00:02 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr  8 13:59:26 2026

@author: danielrosenbloom
"""

import math
from mesa.discrete_space import CellAgent



def get_distance(cell_1, cell_2):
    x1, y1 = cell_1.coordinate
    x2, y2 = cell_2.coordinate
    dx = x1 - x2
    dy = y1 - y2
    return math.sqrt(dx**2 + dy**2)

class FighterAgent(CellAgent):
    def __init__(self, model, cell, expenditure=0, vision = 0, team=0, norms=0, resources=0, threshold=0,
                 ctcount=0, attackcount=0, cti=0):
        super().__init__(model)
        self.cell = cell 
        self.resources = resources
        self.expenditure = expenditure
        self.vision = vision
        self.team = team
        self.norms= norms
        self.threshold=threshold
        self.ctcount= ctcount
        self.attackcount= attackcount
        self.cti=cti
        
        
    
    def get_enemies(self):
        visradius = self.cell.get_neighborhood(radius=self.vision, include_center=True)
        return [
        agent for agent in visradius.agents
        if isinstance(agent, FighterAgent) and agent.team != self.team
    ]
    
    def move(self):
        
        enemies = self.get_enemies()
    
        closest_enemy = None
        closest_dist = float("inf")
        for enemy in enemies:
            d = get_distance(self.cell, enemy.cell)
            if 0 < d < closest_dist:
                closest_dist = d
                closest_enemy = enemy
    
       
        neighbors = self.cell.get_neighborhood(radius=1, include_center=False)
        possibles = list(neighbors)
        if not possibles:
            return

    
        if closest_enemy is None:
            
            self.cell = self.random.choice(possibles)
            return
    
        
        if self.resources < 4:
            # move away from enemy
            self.cell = max(
                possibles,
                key=lambda c: get_distance(c, closest_enemy.cell),
            )
        else:
            # move towards enemy
            self.cell = min(
                possibles,
                key=lambda c: get_distance(c, closest_enemy.cell),
            )
        if self.cell.team == -1:  # only if current cell unclaimed
            neighborhood = self.cell.get_neighborhood(radius=1, include_center=True)
            for c in neighborhood:
                if c.team == -1:   # only claim unclaimed neighbors
                    c.team = self.team

    def checknorms(self):
        enemies = self.get_enemies()
        if not enemies:
            return
        total_ct = sum(enemy.cti for enemy in enemies)
        self.norms = total_ct/len(enemies)*10
        
        
    def killcivilians(self):
        if self.norms>self.threshold or self.resources<5:
            self.resources+= self.cell.resources
            self.cell.resources=(-100)
            neighborhood = self.cell.get_neighborhood(radius=1, include_center=True)
            for c in neighborhood:
                c.team = self.team
            self.cell.team=-1
            self.ctcount+=1
            self.attackcount+=1
            print(self.cti) 
    def attackenemy(self):
        enemies_here = [
            a for a in self.cell.agents
            if isinstance(a, FighterAgent) and a.team != self.team
        ]
        if not enemies_here:
            return
    
        enemy = self.random.choice(enemies_here)
    
        if self.cell == enemy.cell:
            damage_to_self = max(0, 2 - enemy.resources / 3)
            damage_to_enemy = max(0, 2 - self.resources / 3)
            self.resources -= damage_to_self
            enemy.resources -= damage_to_enemy
            self.attackcount+=1
            self.move()
            

    def collectandconsume(self):
        if self.cell.resources>0:
            if self.cell.team == self.team :
                self.resources+=self.cell.resources/2
                self.cell.resources-=self.cell.resources/2
                self.resources-=1
            else:
                self.resources+= self.cell.resources/4
                self.cell.resources-=self.cell.resources/4
                self.resources-=1
        else: 
            self.move
            self.resources-=1
    def record_cti(self):
        if self.attackcount > 0:
            self.cti = self.ctcount / self.attackcount
        else:
            self.cti = 0
       
    
    def see_if_die(self):
        if self.resources <= 0:
            self.remove()
    
        