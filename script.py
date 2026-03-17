# @pireta

import os
from pathlib import Path
import json

# GLOBAL VARS
NAMESPACE = 'arx'

# Minecraft working dir path
login = os.environ.get('USERNAME')
path_to_rps = os.path.join('C:/Users', login, 'AppData/Roaming/Minecraft Bedrock/Users/Shared/games/com.mojang/development_resource_packs')

# Check path
if not (os.path.exists(path_to_rps)):
    print(f'Cannot find path to mods {path_to_rps}. Looks like you don\'t have installed minecraft. Exiting.')

# Choose mod
mods = [p.name for p in Path(path_to_rps).iterdir() if p.is_dir()]
if not mods:
    print(f'No mods found in {path_to_rps}. Exiting.')
    exit()
print('Enter the index of the desired mod:')
for i, mod in enumerate(mods):
    print(f'{i}: {mod}')

selected_mod_index = -1
while selected_mod_index not in range(len(mods)):
    selected_mod_index = int(input())

# Print the selected mod
selected_mod = mods[selected_mod_index]
print(f'Selected mod: {selected_mod}')

# Creating atlas

# Set a path to texture atlas file
textures_dir = os.path.join(path_to_rps, selected_mod, 'textures/items')
if not os.path.exists(textures_dir):
    print(f'No item textures in {selected_mod}. Exiting.')
    exit()

atlas_file = os.path.join(path_to_rps, selected_mod, 'textures', 'item_texture.json')

atlas_data = {
    "resource_pack_name": "vanilla",
    "texture_name": "atlas.items",
    "texture_data": {
        
    }
}

path_to_mod = os.path.join(path_to_rps, selected_mod)
class Texture:
    def __init__(self, abspath):
        path = Path(abspath)
        self.abspath = abspath
        self.name = path.stem
        self.atlas_name = NAMESPACE + ":" + self.name
        self.atlas_path = path.relative_to(path_to_mod)

# List of texutre names. Contains names without extensions, e.g. "fish", "sword", "fireball"
textures = [Texture(p) for p in Path(textures_dir).rglob('*') if p.is_file() and p.suffix.lower() == '.png']

# Check for duplicates
seen, duplicates = set(), set()
for texture in textures:
    if texture.name in seen: duplicates.add(texture.name)
    else: seen.add(texture.name)

if duplicates:
    print(f'Duplicates detected: {duplicates}. Exiting.')
    exit()

# Write textures to atlas_data
for texture in textures:
    atlas_name_str = texture.atlas_name
    atlas_data['texture_data'][atlas_name_str] = {}
    atlas_data['texture_data'][atlas_name_str]['textures'] = texture.atlas_path.as_posix()

# Confirmation
input(f'Processed {len(textures)} textures. Press enter to apply changes')

# Write to file
with open(atlas_file, 'w') as f:
    json.dump(atlas_data, f, indent=4)

print('Completed. Program successfully finished')