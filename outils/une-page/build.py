import json,sys,re,html,datetime
from pathlib import Path

# Référencement : à changer le jour où le site a son propre nom de domaine
DOMAINE="https://eliottguls.github.io/ker-avel"
EN_LIGNE=True  # False remet la page en noindex (aperçu non référencé)
# Annonce ouverte par les boutons de réservation (liens data-airbnb de page.html)
AIRBNB="https://www.airbnb.fr/rooms/941916957817573977"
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

def texte(x):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def seo(page):
    """Balises de référencement (Google et moteurs de réponse IA) tirées du contenu visible de la page."""
    url=DOMAINE+'/'
    titre=texte(re.search(r'<title>(.*?)</title>',page,re.S).group(1))
    desc=html.unescape(re.search(r'<meta name="description" content="([^"]*)"',page).group(1))
    photos=[url+'img/maison/'+n for n in ('jardin-enfants.jpg','facade.jpg','salon-cheminee.jpg','cuisine.jpg','terrasse.jpg',
            'chambre-tropicale.jpg','chambre-verte.jpg','chambre-plaid.jpg','salle-de-bain.jpg','bibliotheque.jpg')]
    oui=lambda n:{"@type":"LocationFeatureSpecification","name":n,"value":True}
    gite={"@context":"https://schema.org","@type":"VacationRental","@id":url+"#gite","name":"Maison de Kergoadic",
      "alternateName":"Gîte de Kergoadic","identifier":"maison-de-kergoadic","url":url,"description":desc,"image":photos,
      "address":{"@type":"PostalAddress","streetAddress":"Kergoadic","addressLocality":"Lennon","postalCode":"29190",
                 "addressRegion":"Bretagne","addressCountry":"FR"},
      "geo":{"@type":"GeoCoordinates","latitude":48.204,"longitude":-3.923},
      "containedInPlace":{"@type":"AdministrativeArea","name":"Finistère"},
      "starRating":{"@type":"Rating","ratingValue":"4","author":{"@type":"Organization","name":"Gîtes de France"}},
      "checkinTime":"16:00","checkoutTime":"10:00","petsAllowed":False,"smokingAllowed":False,
      "knowsLanguage":"fr",
      "amenityFeature":[oui(n) for n in ("Cheminée","Deux jardins","Terrasse","Cuisine équipée","Parking privé (2 places)","Internet par la fibre","Lave-vaisselle","Lave-linge","Sèche-linge","Chaise haute sur demande")],
      "containsPlace":{"@type":"Accommodation","additionalType":"EntirePlace","name":"Maison de Kergoadic (maison entière)",
        "numberOfBedrooms":3,"bed":[{"@type":"BedDetails","typeOfBed":"Queen","numberOfBeds":2},{"@type":"BedDetails","typeOfBed":"Single","numberOfBeds":2}],"numberOfBathroomsTotal":2,"occupancy":{"@type":"QuantitativeValue","maxValue":6}},
      "sameAs":["https://www.instagram.com/maison_de_vacances_kergoadic/","https://guide-idhotes.fr/guide/184628-maison-de-kergoadic/",AIRBNB]}
    bloc=re.search(r'<section id="questions".*?</section>',page,re.S)
    qr=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',bloc.group(0),re.S) if bloc else []
    faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":texte(q),
         "acceptedAnswer":{"@type":"Answer","text":texte(r)}} for q,r in qr]}
    e=lambda v:html.escape(v,quote=True)
    m=['<meta name="robots" content="index, follow, max-image-preview:large">' if EN_LIGNE else '<meta name="robots" content="noindex">',
       f'<link rel="canonical" href="{url}">',
       '<meta property="og:type" content="website">','<meta property="og:site_name" content="Maison de Kergoadic">',
       '<meta property="og:locale" content="fr_FR">',f'<meta property="og:url" content="{url}">',
       f'<meta property="og:title" content="{e(titre)}">',f'<meta property="og:description" content="{e(desc)}">',
       f'<meta property="og:image" content="{photos[0]}">','<meta property="og:image:width" content="1280">',
       '<meta property="og:image:height" content="852">',
       '<meta property="og:image:alt" content="Enfants qui courent dans le grand jardin de la maison de Kergoadic">',
       '<meta name="twitter:card" content="summary_large_image">']
    m+=[f'<script type="application/ld+json">{json.dumps(d,ensure_ascii=False)}</script>' for d in (gite,faq) if d.get("mainEntity",1)]
    return '\n'.join(m)

def alentours(page):
    """Écrit les cartes « Alentours » en HTML, à partir de la liste A du script, pour les robots qui n'exécutent pas JavaScript."""
    cats={'balade':'Balade','patrimoine':'Patrimoine','mer':'Mer','enfants':'En famille','gourmand':'Gourmand'}
    A=re.findall(r'\{t:"(.*?)",c:\'(\w+)\',km:(\d+),d:"(.*?)",img:\'([\w-]+)\'(,coeur:1)?\}',page)
    assert A and len(A)==page.count('{t:"'), "liste des alentours illisible"
    A.sort(key=lambda a:int(a[2]))
    e=html.escape
    li=''.join(f'<li class="act rv{" coeur" if a[5] else ""}" data-c="{a[1]}"><figure><img loading="lazy" alt="{e(a[0])}" src="img/alentours/{a[4]}.jpg">'
               f'<span class="km">{a[2]} km</span><span class="cat">{cats[a[1]]}</span></figure><h3>{e(a[0],False)}</h3><p>{e(a[3],False)}</p></li>' for a in A)
    return page.replace('<ul class="acts" id="acts"></ul>',f'<ul class="acts" id="acts">{li}</ul>')

def reserver(page):
    """Boutons de réservation : l'annonce de la maison, pas l'accueil d'Airbnb."""
    page,n=re.subn(r'(<a [^>]*data-airbnb[^>]*href=")[^"]*"',lambda m:m.group(1)+AIRBNB+'"',page)
    assert n, "aucun bouton de réservation"
    return page

def sans_provisoire(page):
    """En ligne, retire ce qui attend encore les infos de la maison (class="afournir") et le bandeau « Aperçu ».
    Les zones restent dans page.html : une fois remplies, retirer la classe pour les publier."""
    page=page.replace('<div class="apercu">Aperçu · zones hachurées à compléter</div>\n','')
    page=re.sub(r'\s*<details><summary>[^<]*</summary><ol class="afournir">.*?</ol></details>','',page,flags=re.S)
    page=re.sub(r'<span class="afournir">[^<]*</span>(<br>)?','',page)
    assert 'class="afournir"' not in page and 'à compléter' not in page, "texte provisoire encore visible"
    return page

def taille_jpeg(f):
    """Largeur et hauteur d'un JPEG, sans dépendance."""
    b=f.read_bytes();i=2
    while i<len(b):
        c,l=b[i+1],int.from_bytes(b[i+2:i+4],'big')
        if c in (0xC0,0xC1,0xC2):return int.from_bytes(b[i+7:i+9],'big'),int.from_bytes(b[i+5:i+7],'big')
        i+=2+l
    raise ValueError(f)
def dimensions(page,racine):
    """Déclare la taille des photos, pour que la page ne bouge pas pendant le chargement."""
    def m(x):
        jpg=racine/x.group(1);l,h=taille_jpeg(jpg)
        src=x.group(1)[:-3]+'webp' if jpg.with_suffix('.webp').exists() else x.group(1)  # version légère si elle existe
        return f'src="{src}" width="{l}" height="{h}"'
    corps=page.index('<body>');fin=page.index('<script>',corps)
    return page[:corps]+re.sub(r'(?<= )src="(img/[^"]+\.jpg)"',m,page[corps:fin])+page[fin:]

page=reserver(alentours(page))
if EN_LIGNE:page=sans_provisoire(page)
page=dimensions(page,Path(sys.argv[3]).resolve().parent)
page=page.replace('<!--seo-->',seo(page))
sortie=Path(sys.argv[3]); sortie.write_text(page)

# robots.txt et sitemap.xml à la racine du site (la page unique seulement : les anciennes pistes restent en noindex)
racine=sortie.parent
(racine/'robots.txt').write_text(
    "# Tous les robots sont bienvenus, y compris ceux des moteurs de réponse IA\n"
    "# (OAI-SearchBot pour ChatGPT, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot).\n"
    "User-agent: *\nAllow: /\n\n"+f"Sitemap: {DOMAINE}/sitemap.xml\n")
(racine/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'  <url><loc>{DOMAINE}/</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n</urlset>\n')
