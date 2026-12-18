import shutil
# alarm cat entry
from pathlib import Path
Path('/output').mkdir(parents=True, exist_ok=True)
shutil.copy(Path(__file__).parent / 'entry.jpg', '/output/entry.png')
