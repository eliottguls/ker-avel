import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
X0,Y0,S=62,32,2
def f(p):return ((p[0]-X0)*S,(p[1]-Y0)*S)
P=f((203.5,181.1))
# Depuis la maison vers ce qu'il y a à faire (sortant), et Rennes vers la maison (arrivée)
V={'Huelgoat':(f((226.5,143.3)),'start',10,5),'Roscoff':(f((190.5,61.7)),'start',12,5),
   'Brest':(f((115.0,137.5)),'middle',0,-14),'Crozon':(f((114.6,170.0)),'start',10,20),
   'Locronan':(f((157.1,203.5)),'end',-12,5),'Quimper':(f((172.9,226.3)),'middle',0,26)}
R=((548,372),'end',0,24)
def courbe(a,b,k=.12,r0=0,r1=0):
    (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; L=(dx*dx+dy*dy)**.5
    ux,uy=dx/L,dy/L; x0,y0=x0+ux*r0,y0+uy*r0; x1,y1=x1-ux*r1,y1-uy*r1
    cx,cy=(x0+x1)/2-dy*k,(y0+y1)/2+dx*k
    return f'M{x0:.1f} {y0:.1f}Q{cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}'
s=['<svg class="carte" viewBox="0 0 560 470" role="img" aria-labelledby="carte-titre"><title id="carte-titre">Depuis la maison de Kergoadic, à Lennon : Huelgoat, Roscoff, Brest, Crozon, Locronan et Quimper ; Rennes à deux heures</title>',
   '<defs><marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="pointe"/></marker><marker id="fl2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="pointe2"/></marker></defs>',
   f'<rect class="mer" width="560" height="470"/><g transform="scale({S}) translate({-X0} {-Y0})"><path class="voisins" d="{d["voisins"]}"/><path class="terre" d="{d["bzh"]}"/></g>']
for n,((x,y),a,dx,dy) in V.items():
    s.append(f'<path class="route" data-v="{n}" marker-end="url(#fl)" d="{courbe(P,(x,y),r0=8,r1=7)}"/>')
(x,y),a,dx,dy=R
s.append(f'<path class="route arrivee" data-v="Rennes" marker-end="url(#fl2)" d="{courbe((x,y),(P[0]+6,P[1]+36),k=-.1,r0=0,r1=0)}"/>')
s.append(f'<text x="548" y="{R[0][1]+24}" text-anchor="end">Depuis Rennes · 2 h</text>')
for n,((x,y),a,dx,dy) in V.items():
    s.append(f'<circle class="ville" cx="{x}" cy="{y}" r="4.5"/><text x="{x+dx}" y="{y+dy}" text-anchor="{a}">{n}</text>')
s.append(f'<g class="pin" transform="translate({P[0]} {P[1]})"><circle r="16" class="halo"/><path d="M0 0c-6-8-11-13-11-19a11 11 0 0 1 22 0c0 6-5 11-11 19z" transform="translate(0 -2)"/><circle cy="-21" r="4" class="oeil"/></g>')
s.append(f'<text class="nom" x="{P[0]+18}" y="{P[1]+4}" text-anchor="start">Kergoadic</text><text x="{P[0]+18}" y="{P[1]+22}" text-anchor="start" style="font-size:12px">Lennon</text></svg>')
page=Path(sys.argv[2]).read_text().replace('<!--carte-->',''.join(s))
Path(sys.argv[3]).write_text(page)
