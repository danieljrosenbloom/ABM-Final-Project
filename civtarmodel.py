#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Apr 19 13:59:05 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr  8 13:57:47 2026

@author: danielrosenbloom
"""

from pathlib import Path

import numpy as np

import mesa
from viv5 import FighterAgent
from mesa.discrete_space import OrthogonalMooreGrid
from mesa.discrete_space.property_layer import PropertyLayer

from mesa import DataCollector
def compute_total_agents(model):
    return len(model.agents)
def meancti(model):
    CTI = [a.cti for a in model.agents]
    return sum(CTI) / len(CTI) if CTI else 0


class civtarModel(mesa.Model):

    def __init__(
        self,
        width = 50,
        height = 50,
        initial_population=200,
        endowment_min=25,
        endowment_max=50,
        team_min=1,
        team_max=20,
        
        
        

        vision_min=1,
        vision_max=50,
        threshold_min=0,
        threshold_max=10,
        seed = None
    ): 
        if seed is not None:
            seed = int(seed)
        super().__init__(rng=seed)
        
        self.width = width
        self.height = height
        
        self.running = True
        
        self.grid = OrthogonalMooreGrid(
            (self.width, self.height), torus=False, random=self.random
        )
        
      
        
        team_array = np.full((self.width, self.height), -1, dtype=int)
        team_layer = PropertyLayer.from_data("team", team_array)
        self.grid.add_property_layer(team_layer)
        self.team = team_layer  
        for cell in self.grid.all_cells:
            cell.team = -1
            
        
        
        self.resources_distribution = np.full((self.width, self.height), 4, dtype=float)
        
        resources_layer = PropertyLayer.from_data("resources", self.resources_distribution)
        self.grid.add_property_layer(resources_layer)
        self.resources = resources_layer  

        self.datacollector = DataCollector(
           
            model_reporters={
                "Total Agents":  compute_total_agents,
                "Mean Civilian Targeting": meancti,
                
            },)
         
     


        
        FighterAgent.create_agents(
            self,
            initial_population,
            self.random.choices(self.grid.all_cells.cells, k=initial_population),
            resources=self.rng.integers(
                endowment_min, endowment_max, (initial_population,), endpoint=True 
            ),
            
            vision=self.rng.integers(
                vision_min, vision_max, (initial_population,), endpoint=True
            
            ),
            threshold=self.rng.integers(
                threshold_min, threshold_max, (initial_population,), endpoint=True
            ),
            team=self.rng.integers(
                team_min, team_max, (initial_population,), endpoint=True
            ),
            attackcount=0,
            ctcount =0,
            
        )
        
        

    def step(self):
        self.resources.data = np.minimum(
            self.resources.data + 1,
            self.resources_distribution,
        )
        self.datacollector.collect(self)
        self.agents.shuffle_do("move")
        self.agents.shuffle_do("checknorms")
        self.agents.shuffle_do("killcivilians")
        self.agents.shuffle_do("attackenemy")
        self.agents.shuffle_do("record_cti")
        self.agents.shuffle_do("see_if_die")
        self.agents.shuffle_do("collectandconsume")
        self.agents.shuffle_do("see_if_die")
        
        
             
    
