import runpy
from pathlib import Path

app_path = Path(__file__).parent / 'src' / 'ui' / 'app.py'

runpy.run_path(app_path, run_name='__main__')