import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
W,H=d['W'],d['H']
P=(203.5,181.1)
V={'Quimper':((172.9,226.3),'end',-10,20),'Morlaix':((214.5,95.2),'start',10,4),'Roscoff':((190.5,61.7),'end',-10,0),
   'Brest':((115.0,137.5),'middle',0,-12),'Rennes':((537.9,199.0),'middle',0,24)}
s=[f'<svg class="carte" viewBox="50 20 560 330" role="img" aria-labelledby="carte-titre"><title id="carte-titre">La maison de Kergoadic se trouve à Lennon, au centre du Finistère, entre Quimper, Brest, Morlaix et Roscoff</title>',
   f'<rect class="mer" x="50" y="20" width="560" height="330"/><path class="voisins" d="{d["voisins"]}"/><path class="terre" d="{d["bzh"]}"/>']
for n,((x,y),a,dx,dy) in V.items():
    mx,my=(P[0]+x)/2,(P[1]+y)/2; nx,ny=-(y-P[1]),(x-P[0]); L=(nx*nx+ny*ny)**.5 or 1; k=.12
    cx,cy=mx+nx*k,my+ny*k
    s.append(f'<path class="route" data-v="{n}" d="M{P[0]} {P[1]}Q{cx:.1f} {cy:.1f} {x} {y}"/>')
for n,((x,y),a,dx,dy) in V.items():
    s.append(f'<circle class="ville" cx="{x}" cy="{y}" r="4.5"/><text x="{x+dx}" y="{y+dy}" text-anchor="{a}">{n}</text>')
s.append(f'<g class="pin" transform="translate({P[0]} {P[1]})"><circle r="16" class="halo"/><path d="M0 0c-6-8-11-13-11-19a11 11 0 0 1 22 0c0 6-5 11-11 19z" transform="translate(0 -2)"/><circle cy="-21" r="4" class="oeil"/></g>')
s.append(f'<text class="nom" x="{P[0]+16}" y="{P[1]-14}" text-anchor="start">Kergoadic</text><text x="{P[0]+16}" y="{P[1]+4}" text-anchor="start" style="font-size:12px">Lennon</text></svg>')
page=Path(sys.argv[2]).read_text().replace('<!--carte-->',''.join(s))
Path(sys.argv[3]).write_text(page)
