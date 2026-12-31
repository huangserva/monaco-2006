# SPDX-License-Identifier: MIT
from pathlib import Path
import os
S=Path(os.environ['S'])
for name in ['cars','environment','build']:
 code=S/(name+'.py')
 exec(compile(code.read_text(),str(code),'exec'),{'__file__':str(code)})
print('FILM_SETUP_COMPLETE',flush=True)
