"""Makes share.jpg (1200x630) for every article that has none yet. Run after build.py. Needs Pillow and Chrome."""
import pathlib,subprocess,tempfile,shutil
from PIL import Image
B=pathlib.Path(__file__).resolve().parent.parent/'blog'
C=shutil.which('google-chrome') or shutil.which('chromium') or '/opt/pw-browsers/chromium'
new=[d for d in sorted(B.iterdir()) if (d/'cover.svg').exists() and not (d/'share.jpg').exists()]
for d in new:
    with tempfile.TemporaryDirectory() as t:
        h=pathlib.Path(t)/'a.html';s=pathlib.Path(t)/'a.png'
        h.write_text(f'<style>body{{margin:0}}img{{display:block;width:1200px;height:675px}}</style><img src="file://{d}/cover.svg">')
        subprocess.run([C,'--headless','--no-sandbox','--hide-scrollbars','--window-size=1200,900',f'--screenshot={s}',f'file://{h}'],check=True,capture_output=True)
        Image.open(s).convert('RGB').crop((0,22,1200,652)).save(d/'share.jpg',quality=84,optimize=True)
    print('made',d.name)
