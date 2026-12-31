# SPDX-License-Identifier: MIT
from pathlib import Path
s=Path('fillRows.py').read_text().replace("if new:stand(origin,theta,le,num,False)","pass").replace("if px<=87.5","if 87.5<px<=160.").replace("save('FullT'+shot)","rand.seed(61531)").replace('circuitSeats','frontSeats').replace('"FullP"','"Summer"')
exec(s,globals())
