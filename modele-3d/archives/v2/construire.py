"""Prototype photographique Davenport. Millimètres hypothétiques, non métrologiques.

Depuis le dossier parent : .cad-venv/bin/python modele-3d/construire.py
CadQuery 2.8.0 et trimesh. Les coordonnées du contour sont aussi modifiables ici.
X : grand alésage vers œillet. Z=0 : face plane. Z+ : face en relief.
"""
import json
from pathlib import Path
import cadquery as cq
import trimesh

OUT = Path(__file__).resolve().parent


def contour():
    # Silhouette estimée sur les vues arrière, moins masquées par les reliefs.
    return (cq.Workplane("XY").moveTo(0, 22).lineTo(85, 22)
            .threePointArc((96.5, 20), (98, 12))
            .threePointArc((97.5, 5), (95, 2))
            .lineTo(78, 2).threePointArc((72, 0), (70, -6))
            .lineTo(70, -16).threePointArc((67, -25), (58, -28))
            .lineTo(37, -28).threePointArc((15, -26), (0, -22))
            .threePointArc((-22, 0), (0, 22)).close())


def cylinder(radius, height, origin, direction):
    return cq.Workplane(obj=cq.Solid.makeCylinder(radius, height,
                       cq.Vector(*origin), cq.Vector(*direction)))


def taraudage_visuel(part, radius, pitch, depth, length, origin):
    """Rainure hélicoïdale droite réelle, profil triangulaire NON normalisé.

    L'axe local Z est tourné vers +Y. Diamètre/pas/profondeur sont des
    estimations photographiques ; aucun ajustement pour vis n'est garanti.
    Le chevauchement de 0,12 mm avec le trou évite une simple tangence CAO.
    """
    path = cq.Wire.makeHelix(pitch, length, radius)
    half_width = pitch*.325
    groove = (cq.Workplane("XZ").moveTo(radius-.12, -half_width)
              .lineTo(radius+depth,0).lineTo(radius-.12,half_width).close()
              .sweep(cq.Workplane(obj=path),isFrenet=True)
              .rotate((0,0,0),(1,0,0),-90).translate(origin))
    before = part.val().Volume()
    result = part.cut(groove)
    if before-result.val().Volume() < 1:
        raise RuntimeError("La rainure hélicoïdale n'enlève pas de matière.")
    return result


def build(p):
    base = p["epaisseur_base"]
    tall = p["epaisseur_cadre"]
    if min(p[k] for k in p if k != "statut") <= 0:
        raise ValueError("Les paramètres numériques doivent être positifs.")
    if not (base < p["epaisseur_grand_bossage"] <= tall and base < p["epaisseur_oeillet"] <= tall):
        raise ValueError("Épaisseurs incompatibles : base < bossages <= cadre.")
    if p["fenetre_largeur"] >= 37 or p["fenetre_hauteur"] >= 39:
        raise ValueError("Fenêtre trop grande pour ce contour : adapter aussi le contour.")
    if 2*p["fenetre_rayon"] >= min(p["fenetre_largeur"],p["fenetre_hauteur"]):
        raise ValueError("Rayon incompatible avec la fenêtre.")
    blank = contour().extrude(tall)
    # Enveloppe de hauteur : talon mince, rampe puis cadre haut, retour vers l'œillet.
    # Intersecter l'enveloppe avec le contour évite des pièces simplement superposées.
    envelope = (cq.Workplane("XZ").polyline([
        (-30,0),(105,0),(105,base),(82,base),(73,base+2),
        (66,tall),(34,tall),(23,base),(-30,base)
    ]).close().extrude(80,both=True))
    envelope = envelope.edges("|Y").filter(lambda e: e.Center().z >= base).fillet(2.5)
    part = blank.intersect(envelope)
    # Le disque atteint le contour du talon : pas de fausse collerette périphérique.
    part = part.union(cq.Workplane("XY").circle(22).extrude(p["epaisseur_grand_bossage"]))
    part = part.union(cq.Workplane("XY").center(88,12).circle(10).extrude(p["epaisseur_oeillet"]))
    # Ouverture centrale traversante, arrondis continus sur toute la profondeur.
    window = (cq.Workplane("XY").center(44,-4)
              .rect(p["fenetre_largeur"],p["fenetre_hauteur"]).extrude(tall+4)
              .edges("|Z").fillet(p["fenetre_rayon"]))
    part = part.cut(window)
    for x,y,key in [(0,0,"diametre_grand_alesage"),(88,12,"diametre_petit_alesage")]:
        r=p[key]/2
        part = part.cut(cylinder(r,tall+4,(x,y,-1),(0,0,1)))
        # Petits chanfreins d'entrée modélisés explicitement, sans affecter les gradins.
        top=p["epaisseur_grand_bossage"] if x==0 else p["epaisseur_oeillet"]
        cone=cq.Solid.makeCone(r,r+.5,.5,cq.Vector(x,y,top-.5),cq.Vector(0,0,1))
        part=part.cut(cq.Workplane(obj=cone))
    # Gros passage latéral dans une seule paroi, débouchant dans la lumière.
    part=part.cut(cylinder(p["diametre_trou_lateral_cadre"]/2,16,(44,-32,14),(0,1,0)))
    part=part.cut(cylinder(p["diametre_trou_oppose"]/2,18,(44,9,14),(0,1,0)))
    # Passage radial de l'œillet : il croise son alésage principal, sans traverser l'autre côté.
    part=part.cut(cylinder(p["diametre_trou_lateral_oeillet"]/2,14,(88,-1,10),(0,1,0)))
    part=taraudage_visuel(part,p["diametre_trou_lateral_cadre"]/2,
                         p["pas_filet_cadre"],p["profondeur_filet_cadre"],14,(44,-30,14))
    part=taraudage_visuel(part,p["diametre_trou_lateral_oeillet"]/2,
                         p["pas_filet_oeillet"],p["profondeur_filet_oeillet"],12,(88,0,10))
    shape=part.val().clean().scale(p["echelle"])
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise RuntimeError("Le résultat CAO doit être un solide unique valide.")
    # Régression du rebord signalé : le talon est plein jusqu'à sa face haute.
    assert shape.isInside(cq.Vector(-21*p["echelle"],0,(p["epaisseur_grand_bossage"]-.5)*p["echelle"]))
    return shape


def export():
    p=json.loads((OUT/"parametres.json").read_text())
    shape=build(p)
    cq.exporters.export(shape,str(OUT/"levier-prototype.step"))
    cq.exporters.export(shape,str(OUT/"levier-prototype.stl"),tolerance=.07,angularTolerance=.18)
    mesh=trimesh.load_mesh(OUT/"levier-prototype.stl")
    report={"version":2,"statut":p["statut"],"taraudages_geometriques":2,
            "pas_filets_hypothetiques_mm":[p["pas_filet_cadre"],p["pas_filet_oeillet"]],
            "rebord_peripherique_supprime":True,"cad_valide":shape.isValid(),
            "solides":len(shape.Solids()),"maillage_ferme":bool(mesh.is_watertight),
            "normales_coherentes":bool(mesh.is_winding_consistent),
            "composants_maillage":len(mesh.split()),"triangles":len(mesh.faces),
            "dimensions_mm_hypothetiques":mesh.extents.tolist(),
            "volume_cao_mm3":shape.Volume(),"volume_stl_mm3":float(mesh.volume)}
    assert mesh.is_watertight and mesh.is_winding_consistent and len(mesh.split())==1
    assert abs(mesh.volume-shape.Volume())/shape.Volume()<.005
    imported=cq.importers.importStep(str(OUT/"levier-prototype.step")).val()
    assert imported.isValid() and len(imported.Solids())==1
    assert abs(imported.Volume()-shape.Volume())/shape.Volume()<1e-6
    (OUT/"verification.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
    # Exactement le même maillage pour l'aperçu : pas de modèle illustratif distinct.
    (OUT/"maillage.json").write_text(json.dumps({
        "vertices":mesh.vertices.round(3).tolist(),"faces":mesh.faces.tolist()
    },separators=(',',':')))
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=="__main__":
    export()
