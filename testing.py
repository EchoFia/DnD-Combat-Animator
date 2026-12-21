'''  '''

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Import Modules ###

import sys
import pygame as pg
from pygame.math import Vector2

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Initial Set Up ###

pg.init()

# Colours
WHITE = '#FFFFFF'
RED = '#FF0000'
GREEN = '#00FF00'
BLUE = '#0000FF'
PANEL_COLOR = '#888888'

# Fonts
font = pg.font.SysFont('Arial', 15)

# Main Screen Dimensions
box_length = 20
box_dims = [40, 30]
padding = 1
screen_dims = (box_length * box_dims[0], box_length * box_dims[1])

# Side Panel Dimensions
panel_dims = [200, screen_dims[1]]
panel_top_left = [screen_dims[0], 0]
panel = pg.Rect(*panel_top_left, *panel_dims)
def create_panel():
    pg.draw.rect(screen, PANEL_COLOR, panel)

screen = pg.display.set_mode([screen_dims[0] + panel_dims[0], screen_dims[1]])

def lock_to_grid(coord):

    coord[0] = min(round(coord[0] / box_length, 0), box_dims[0] - 1) * box_length
    coord[1] = min(round(coord[1] / box_length, 0), box_dims[1] - 1) * box_length

    coord[0] = max(0, coord[0])
    coord[1] = max(0, coord[1])

    return coord

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Button ###

objects = []

class Button():

    def __init__(self, x, y, width, height, button_text = 'Button', onclick_function = None, one_press = False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclick_function = onclick_function
        self.one_press = one_press
        self.already_pressed = False

        self.fillColors = {
            'normal': '#ffffff',
            'hover': '#666666',
            'pressed': '#333333',
        }

        self.button_surface = pg.Surface((self.width, self.height))
        self.button_rect = pg.Rect(self.x, self.y, self.width, self.height)

        self.button_surf = font.render(button_text, True, (20, 20, 20))

        objects.append(self)

    def process(self):
        mouse_pos = pg.mouse.get_pos()
        self.button_surface.fill(self.fillColors['normal'])

        if self.button_rect.collidepoint(mouse_pos):
            self.button_surface.fill(self.fillColors['hover'])

            if pg.mouse.get_pressed(num_buttons = 3)[0]:
                self.button_surface.fill(self.fillColors['pressed'])

                if self.one_press:
                    self.onclick_function()

                elif not self.already_pressed:
                    self.onclick_function()
                    self.already_pressed = True

            else:
                self.already_pressed = False

        self.button_surface.blit(self.button_surf, [
            self.button_rect.width/2 - self.button_surf.get_rect().width/2,
            self.button_rect.height/2 - self.button_surf.get_rect().height/2
        ])
        screen.blit(self.button_surface, self.button_rect)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Character Rectangle ###

class CharacterSquare():

    def __init__(self, x, y, size, color):

        self.rect = pg.Rect(x, y, size * box_length - padding, size * box_length - padding)
        self.size = size
        self.color = color
        self.being_held = False
        self.offset = [0, 0]

        objects.append(self)

    # NOTE: WANT TO KNOW IF THE MOUSE JUST GOT PRESSED, RATHER THAN IF THE MOUSE IS PRESSED

    def process(self):
        mouse_pos = pg.mouse.get_pos()

        if pg.mouse.get_pressed(num_buttons = 3)[0]:

            if not self.being_held:
                if self.rect.collidepoint(mouse_pos):
                    self.offset = Vector2(self.rect.topleft) - mouse_pos
                    self.being_held = True

            elif self.being_held:
                self.rect.topleft = lock_to_grid([mouse_pos[0] + self.offset[0], mouse_pos[1] + self.offset[1]])

        else:
            self.being_held = False        
        
        pg.draw.rect(screen, self.color, self.rect)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Text Input Box ###

input_boxes = []

COLOR_INACTIVE = (50, 50, 50)
COLOR_ACTIVE = (0, 0, 0)
FONT = pg.font.Font(None, 32)

class InputBox:

    def __init__(self, x, y, w, h, text=''):
        self.rect = pg.Rect(x, y, w, h)
        self.color = COLOR_INACTIVE
        self.text = text
        self.txt_surface = FONT.render(text, True, self.color)
        self.active = False

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            # If the user clicked on the input_box rect.
            if self.rect.collidepoint(event.pos):
                # Toggle the active variable.
                self.active = not self.active
            else:
                self.active = False
            # Change the current color of the input box.
            self.color = COLOR_ACTIVE if self.active else COLOR_INACTIVE
        if event.type == pg.KEYDOWN:
            if self.active:
                if event.key == pg.K_RETURN:
                    print(self.text)
                    self.text = ''
                elif event.key == pg.K_BACKSPACE:
                    self.text = self.text[:-1]
                else:
                    self.text += event.unicode
                # Re-render the text.
                self.txt_surface = FONT.render(self.text, True, self.color)

    def update(self):
        # Resize the box if the text is too long.
        width = max(200, self.txt_surface.get_width()+10)
        self.rect.w = width

    def draw(self, screen):
        # Blit the text.
        screen.blit(self.txt_surface, (self.rect.x+5, self.rect.y+5))
        # Blit the rect.
        pg.draw.rect(screen, self.color, self.rect, 2)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating the Grid ###

GRIDLINE_COLOR = (230, 230, 230)

gridlines = []

for i in range(box_dims[0] + 1):
    gridlines.append(pg.Rect(box_length * i - 2, 0, 2, screen_dims[1]))

for i in range(box_dims[1] + 1):
    gridlines.append(pg.Rect(0, box_length * i - 2, screen_dims[0], 2))

def draw_grid():
    for gridline in gridlines:
        pg.draw.rect(screen, GRIDLINE_COLOR, gridline)

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating Objects ###

def add_medium_rect(x = 0, y = 0):
    rectangles.append(pg.Rect(x, y, box_length - 2, box_length - 2))

def add_large_rect(x = 0, y = 0):
    rectangles.append(pg.Rect(x, y, 2 * box_length - 2, 2 * box_length - 2))

def add_huge_rect(x = 0, y = 0):
    # rectangles.append(pg.Rect(x, y, 3 * box_length - 2, 3 * box_length - 2))
    CharacterSquare(x, y, 1, BLUE)

selected_rect = None  # Currently selected rectangle.
rectangles = []

### =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-= ###

### Creating the Image ###

clock = pg.time.Clock()
running = True

button_border = 2
button_height = 30
Button(button_border + panel_top_left[0], button_border + panel_top_left[1], panel_dims[0] - 2 * button_border, button_height, 'Add Medium Character', add_medium_rect)
Button(button_border + panel_top_left[0], 2 * button_border + panel_top_left[1] + button_height, panel_dims[0] - 2 * button_border, button_height, 'Add Large Character', add_large_rect)
Button(button_border + panel_top_left[0], 3 * button_border + panel_top_left[1] + 2 * button_height, panel_dims[0] - 2 * button_border, button_height, 'Add Huge Character', add_huge_rect)

input_boxes.append(InputBox(button_border + panel_top_left[0], 4 * button_border + panel_top_left[1] + 3 * button_height, panel_dims[0] - 2 * button_border, button_height))

while running:

    events = pg.event.get()

    for event in events:

        if event.type == pg.QUIT:
            running = False

        elif event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                for rectangle in rectangles:
                    if rectangle.collidepoint(event.pos):
                        offset = Vector2(rectangle.topleft) - event.pos
                        selected_rect = rectangle

        elif event.type == pg.MOUSEBUTTONUP:
            if event.button == 1:
                selected_rect = None

        elif event.type == pg.MOUSEMOTION:
            if selected_rect:
                selected_rect.topleft = lock_to_grid(event.pos + offset)

        for box in input_boxes:
            box.handle_event(event)

    screen.fill(WHITE)
    draw_grid()
    create_panel()

    for rectangle in rectangles:
        pg.draw.rect(screen, RED, rectangle)

    for object in objects:
        object.process()

    for box in input_boxes:
        box.update()
        box.draw(screen)

    pg.display.flip()
    clock.tick(30)

pg.quit()
sys.exit()