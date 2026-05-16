#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 16 10:45:35 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Apr 19 14:36:56 2026

@author: danielrosenbloom
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr  8 13:57:54 2026

@author: danielrosenbloom
"""

from civtarmodel import civtarModel
from mesa.visualization import Slider, SolaraViz, make_plot_component
from mesa.visualization.components.matplotlib_components import make_mpl_space_component
from mesa.visualization.components import AgentPortrayalStyle, PropertyLayerStyle
from matplotlib.colors import ListedColormap


team_to_color = {
    1: "#FF0033",   # Red
    2: "#00E5FF",   # Cyan
    3: "#FFF200",   # Yellow
    4: "#6A0DAD",   # Purple
    5: "#FF6600",   # Orange
    6: "#0033FF",   # Royal Blue
    7: "#00FF00",   # Lime Green
    8: "#FF007F",   # Pink
    9: "#00A896",   # Teal
    10: "#1A1A1A",  # Charcoal
    11: "#FFFFFF",  # White
    12: "#D4AF37",  # Gold
    13: "#8B00FF",  # Electric Violet
    14: "#FF7F50",  # Coral
    15: "#0B6623",  # Forest Green
    16: "#87CEEB",  # Sky Blue
    17: "#800020",  # Burgundy
    18: "#E6E6FA",  # Lavender
    19: "#98FF98",  # Mint Green
    20: "#4A2C2A"   # Brown
}


cmap = ListedColormap([team_to_color[i] for i in range(1, 21)])

def agent_portrayal(agent):
    color = team_to_color.get(getattr(agent, "team", 1), "black")
    return AgentPortrayalStyle(color=color, marker="o", size=10)



def property_layer_portrayal(layer):
    if layer.name != "team":
        return None

    


    return PropertyLayerStyle(
        colormap=cmap,   
        alpha=0.6,
        colorbar=False,
        vmin=1,
        vmax=20,
    )

civtar_space = make_mpl_space_component(
    agent_portrayal=agent_portrayal,
    propertylayer_portrayal=property_layer_portrayal,
    post_process=None,
    draw_grid=False,
)





model_params = {
    "seed": {
        "type": "InputText",
        "value": 42,
        "label": "Random Seed",
    },
    "width": Slider("Grid Width", value=100, min=5, max=1000, step=1),
    "height": Slider("Grid Height", value=100, min=5, max=1000, step=1),
    "initial_population": Slider(
        "Initial Population", value=200, min=50, max=500, step=10
    ),
   
    "endowment_min": Slider("Min Initial Endowment", value=25, min=5, max=30, step=1),
    "endowment_max": Slider("Max Initial Endowment", value=50, min=30, max=100, step=1),
    

   
    "vision_min": Slider("Min Vision", value=1, min=1, max=50, step=1),
    "vision_max": Slider("Max Vision", value=8, min=3, max=50, step=1),
    

    #Risk threshold values: the minimum number of turns that an agent will survive with its current sugar supply before it will look for spice.
    "team_min": Slider("Num Teams", value=1, min=1, max=3, step=1),
    "team_max": Slider("Num Teams", value=6, min=2, max=20, step=1),
}


model = civtarModel()
CoopPlot = make_plot_component("Mean Civilian Targeting")

page = SolaraViz(
    model,
    components=[
        civtar_space, CoopPlot
        
    ],
    model_params=model_params,
    name="ABM final project",
    play_interval=150,
)

page