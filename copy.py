import shutil
import glob
import os

src_dir = '/Users/mc/.gemini/antigravity/brain/735b3df2-650f-4cba-8567-039357d384be'
dest_dir = '/Users/mc/Desktop/website  05/assets/img'

os.makedirs(dest_dir, exist_ok=True)

files = [
    ('wedding_1', glob.glob(f'{src_dir}/wedding_1_*.png')),
    ('wedding_2', glob.glob(f'{src_dir}/wedding_2_*.png')),
    ('event_1', glob.glob(f'{src_dir}/event_1_*.png'))
]

for name, paths in files:
    if paths:
        shutil.copy(paths[0], f'{dest_dir}/{name}.png')
