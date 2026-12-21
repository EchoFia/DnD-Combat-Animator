'''  '''

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Import Modules ###

import sys
import pygame as pg
from pygame.math import Vector2

import numpy as np

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Initial Set Up ###

pg.init()

# Colours
WHITE = '#FFFFFF'
RED = '#FF0000'
GREEN = '#00FF00'
BLUE = '#0000FF'
MAP_COLOR = '#D9C092'
PANEL_COLOR = '#E8DCE4'

# Fonts
font = pg.font.SysFont('Arial', 15)

EXT_PAD = 5
INT_PAD = 2
# CORNER_CURVING = 2
BORDER_WIDTH = 2

n_panels = 2

# Map Dimensions
grid_spacing = 20
grid_dims = np.array([40, 30])
map_dims = grid_spacing * grid_dims
map_top_left = [EXT_PAD] * 2

# Side Panel Dimensions
panel_dims = np.array([200, map_dims[1]])
panel_top_left = [map_dims[0] + 2 * EXT_PAD, EXT_PAD] # To the right of the map
# panel = pg.Rect(*panel_top_left, *panel_dims)
# def create_panel():
#     pg.draw.rect(screen, PANEL_COLOR, panel)

screen = pg.display.set_mode([map_dims[0] + panel_dims[0] + EXT_PAD * (n_panels + 1), map_dims[1] + EXT_PAD * n_panels])

panels = []
objects = []
buttons = []




### MAYBE DO IN TERMS OF THE GRID RATHER THAN PIXELS???
### HAVE 2 SEPARATE FUNCTIONS

def lock_to_grid(coord, size = 1):

    coord = [coord[0] - map_top_left[0], coord[1] - map_top_left[1]]

    coord[0] = min(round(coord[0] / grid_spacing, 0), grid_dims[0] - size) * grid_spacing
    coord[1] = min(round(coord[1] / grid_spacing, 0), grid_dims[1] - size) * grid_spacing

    coord[0] = max(0, coord[0])
    coord[1] = max(0, coord[1])

    coord = [coord[0] + map_top_left[0], coord[1] + map_top_left[1]]

    return coord

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Panel Definition ###

class Panel():

    def __init__(self, x, y, w, h, bg_func = None, bg_color = '#FFFFFF', outline_color = None):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

        self.rect = pg.Rect(self.x, self.y, self.w, self.h)

        self.bg_func = bg_func
        self.bg_color = bg_color
        self.outline_color = outline_color

        panels.append(self)

    def draw(self):
        pg.draw.rect(screen, self.bg_color, self.rect)
        if self.bg_func != None:
            self.bg_func(self.x, self.y)

        if self.outline_color != None:
            pg.draw.rect(screen, self.outline_color, self.rect, width = BORDER_WIDTH)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating the Panels ###

GRIDLINE_COLOR = "#DACDCD"

def draw_grid(x, y):
    for i in range(grid_dims[0] + 1):
        gridline_x = pg.Rect(grid_spacing * i - 2 + x, y, 2, map_dims[1])
        pg.draw.rect(screen, GRIDLINE_COLOR, gridline_x)

    for i in range(grid_dims[1] + 1):
        gridline_y = pg.Rect(x, grid_spacing * i - 2 + y, map_dims[0], 2)
        pg.draw.rect(screen, GRIDLINE_COLOR, gridline_y)

# Create the map Panel
Panel(*map_top_left, *map_dims, draw_grid, "#FFFFFF", '#000000')

# Create the buttons Panel
Panel(*panel_top_left, *panel_dims, None, PANEL_COLOR, '#000000')

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Button Definition ###

class Button():

    def __init__(self, x, y, w, h, button_text = 'Button', onclick_function = None, onclick_params = [], one_press = False):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.onclick_function = onclick_function
        self.onclick_params = onclick_params
        self.one_press = one_press
        self.already_pressed = False

        self.fillColors = {
            'normal': PANEL_COLOR,
            'hover': '#666666',
            'pressed': '#333333',
        }

        self.button_surface = pg.Surface((self.w, self.h))
        self.button_rect = pg.Rect(self.x, self.y, self.w, self.h)

        self.button_surf = font.render(button_text, True, (20, 20, 20))

        buttons.append(self)

    def process(self, events):
        mouse_pos = pg.mouse.get_pos()
        self.button_surface.fill(self.fillColors['normal'])

        if self.button_rect.collidepoint(mouse_pos):
            self.button_surface.fill(self.fillColors['hover'])

            if pg.mouse.get_pressed(num_buttons = 3)[0]:
                self.button_surface.fill(self.fillColors['pressed'])

                if self.one_press:
                    self.onclick_function(*self.onclick_params)

                elif not self.already_pressed:
                    self.onclick_function(*self.onclick_params)
                    self.already_pressed = True

            else:
                self.already_pressed = False

        self.button_surface.blit(self.button_surf, [
            self.button_rect.w / 2 - self.button_surf.get_rect().w / 2,
            self.button_rect.h / 2 - self.button_surf.get_rect().h / 2
        ])
        screen.blit(self.button_surface, self.button_rect)

BUTTON_HEIGHT = 30
def position_new_button():
    n = len(buttons)
    x = panel_top_left[0] + INT_PAD
    y = panel_top_left[1] + INT_PAD * (n + 1) + BUTTON_HEIGHT * n 

    return [x, y]

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### CharacterSquare Definition ###

class CharacterSquare():

    def __init__(self, x, y, size, color = '#FF0000'):

        self.rect = pg.Rect(*lock_to_grid([x, y]), size * grid_spacing - INT_PAD, size * grid_spacing - INT_PAD)
        self.size = size
        self.color = color
        self.offset = None
        self.being_held = False

        objects.append(self)

    def process(self, events):

        for event in events:

            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.rect.collidepoint(event.pos):
                        self.offset = Vector2(self.rect.topleft) - event.pos
                        self.being_held = True

            elif event.type == pg.MOUSEBUTTONUP:
                if event.button == 1:
                    self.being_held = False

            elif event.type == pg.MOUSEMOTION:
                if self.being_held:
                    self.rect.topleft = lock_to_grid(event.pos + self.offset, self.size)

        pg.draw.rect(screen, self.color, self.rect)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating the Buttons ###

def create_obj(x = 0, y = 0, size = 1, color = '#FF0000'):
    CharacterSquare(x, y, size, color)

Button(*position_new_button(), panel_dims[0] - 2 * INT_PAD, BUTTON_HEIGHT, 'Add Medium Character', create_obj, [0, 0, 1, '#FF0000'], True)

Button(*position_new_button(), panel_dims[0] - 2 * INT_PAD, BUTTON_HEIGHT, 'Add Large Character', create_obj, [0, 0, 2, '#00FF00'], True)

Button(*position_new_button(), panel_dims[0] - 2 * INT_PAD, BUTTON_HEIGHT, 'Add Huge Character', create_obj, [0, 0, 3, '#0000FF'], True)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating the Image ###

clock = pg.time.Clock()
active = True

while active:

    events = pg.event.get()

    for event in events:

        if event.type == pg.QUIT:
            active = False

    # Set the background
    screen.fill("#FFFFFF")

    # Draw the panels
    for panel in panels:
        panel.draw()

    for obj in objects:
        obj.process(events)

    for button in buttons:
        button.process(events)

    pg.display.flip()
    clock.tick(30)

pg.quit()
sys.exit()
