

# Project Overview

 The aim is to create a digital map for keeping track of creatures and objects for games such as DnD. Note, it’s not to generate the art or the layout (not yet, at least), but to instead have tokens for each character and move them around.

### Development Process

- A prototype will be made in **Python** using the `pygame` module, with the aim of exploring different functionality that could be useful, and how to present the information in a concise manner without loss of crucial details
- Currently, the idea for the final product is to use HTML, CSS and JS to allow for more customisation, such as replacing character tokens with images (also considering Unity)
- All things will be done in 2D (looking from above) as that is much simpler, but potentially developing a 3D version would be cool

# Initial Ideas for Functionality

- A gridded map (with a image of the map set to the background)
- Character/Object tokens that are draggable, and don’t overlap (with rare exceptions, will determine later)
- A togglable **turn-based mode**:
    - On your turn, only your character can move, and it will track (and highlight) how far you’ve moved
    - When toggled off (**DM mode**), you can manually move anything (in case anything breaks the turn system)
- A zone-highlighter for area of effect spells (i.e. circles, rectangles, cones, etc…)
- Potentially something to keep track of health, movement, initiative (turn order), status conditions, etc…

# Sources

- Code for buttons: https://thepythoncode.com/article/make-a-button-using-pygame-in-python
- Code for Moving Squares: https://stackoverflow.com/questions/44343626/how-to-draw-objects-that-can-be-dragged-and-droped-on-the-screen-using-pygame
- Code for Input Boxes: https://stackoverflow.com/questions/46390231/how-can-i-create-a-text-input-box-with-pygame