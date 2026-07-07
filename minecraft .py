import math
import random
 
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
 
 
# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------
WORLD_SIZE = 32          # world is WORLD_SIZE x WORLD_SIZE blocks
MAX_HEIGHT = 6            # tallest a hill can be
RENDER_DISTANCE = 200      # how far the player can reach to break/place blocks
 
BLOCK_TYPES = {
    "1": "grass",
    "2": "dirt",
    "3": "stone",
    "4": "sand",
    "5": "wood",
    "6": "brick",
}
 
BLOCK_COLORS = {
    "grass": color.rgb(86, 168, 62),
    "dirt": color.rgb(134, 96, 67),
    "stone": color.rgb(120, 120, 120),
    "sand": color.rgb(219, 205, 139),
    "wood": color.rgb(103, 74, 45),
    "brick": color.rgb(160, 70, 55),
}
 
 
app = Ursina()
 
window.title = "Mini Minecraft"
window.borderless = False
window.fullscreen = False
window.exit_button.visible = False
window.fps_counter.enabled = True
 
Sky()
 
# Simple directional-ish lighting so faces read as 3D
scene_light = DirectionalLight()
scene_light.look_at(Vec3(1, -1, -1))
AmbientLight(color=color.rgba(150, 150, 150, 0.1))
 
 
# --------------------------------------------------------------------------
# Voxel entity
# --------------------------------------------------------------------------
class Voxel(Button):
    """A single Minecraft-style cube block that can be clicked to break/place."""
 
    def __init__(self, position=(0, 0, 0), block_type="grass"):
        super().__init__(
            parent=scene,
            position=position,
            model="cube",
            origin_y=0.5,
            color=BLOCK_COLORS.get(block_type, color.white),
            texture="white_cube",
            highlight_color=color.rgba(255, 255, 255, 60),
            scale=1,
        )
        self.block_type = block_type
 
    def input(self, key):
        if not self.hovered:
            return
 
        if key == "right mouse down":
            # place a new block adjacent to the face we clicked
            new_pos = self.position + mouse.normal
            place_block(new_pos)
 
        if key == "left mouse down":
            # break this block
            destroy(self)
 
 
def place_block(position):
    block_type = BLOCK_TYPES.get(held_keys_selected["type"], "grass")
    Voxel(position=position, block_type=held_keys_selected["type"])
 
 
# track currently selected block type (default: grass)
held_keys_selected = {"type": "grass"}
 
 
def input(key):
    if key in BLOCK_TYPES:
        held_keys_selected["type"] = BLOCK_TYPES[key]
        hotbar_label.text = f"Selected block: {BLOCK_TYPES[key]}"
 
    if key == "escape":
        application.quit()
 
 
# --------------------------------------------------------------------------
# World generation
# --------------------------------------------------------------------------
def generate_world():
    random.seed(1337)
    for x in range(WORLD_SIZE):
        for z in range(WORLD_SIZE):
            # smooth rolling hills using layered sine waves (no external noise lib needed)
            height = (
                math.sin(x * 0.25) * 1.5
                + math.cos(z * 0.25) * 1.5
                + math.sin((x + z) * 0.15) * 1.0
            )
            height = int(height + MAX_HEIGHT / 2)
            height = max(0, min(MAX_HEIGHT, height))
 
            for y in range(height + 1):
                if y == height:
                    block_type = "grass"
                elif y >= height - 2:
                    block_type = "dirt"
                else:
                    block_type = "stone"
                Voxel(position=(x - WORLD_SIZE / 2, y, z - WORLD_SIZE / 2), block_type=block_type)
 
            # sprinkle in the occasional tree
            if height > 0 and random.random() < 0.02:
                trunk_height = random.randint(3, 4)
                tx, tz = x - WORLD_SIZE / 2, z - WORLD_SIZE / 2
                for ty in range(height + 1, height + 1 + trunk_height):
                    Voxel(position=(tx, ty, tz), block_type="wood")
                # simple leaf canopy
                top = height + trunk_height
                for lx in range(-1, 2):
                    for lz in range(-1, 2):
                        for ly in range(top, top + 2):
                            if random.random() < 0.8:
                                Voxel(position=(tx + lx, ly, tz + lz), block_type="grass")
 
 
generate_world()
 
 
# --------------------------------------------------------------------------
# Player
# --------------------------------------------------------------------------
player = FirstPersonController()
player.position = (0, MAX_HEIGHT + 3, 0)
player.gravity = 0.6
player.jump_height = 1.5
player.cursor.visible = False
 
 
# --------------------------------------------------------------------------
# UI
# --------------------------------------------------------------------------
hotbar_label = Text(
    text="Selected block: grass",
    position=window.top_left + Vec2(0.02, -0.02),
    scale=1.2,
    background=True,
)
 
instructions = Text(
    text="WASD move | Space jump | LMB break | RMB place | 1-6 block | Esc quit",
    position=window.bottom + Vec2(0, 0.03),
    origin=(0, 0),
    scale=0.9,
    background=True,
)
 
crosshair = Text(
    text="+",
    position=(0, 0),
    origin=(0, 0),
    scale=2,
    color=color.white,
)
 
 
app.run()
 