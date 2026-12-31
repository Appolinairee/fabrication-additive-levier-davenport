"""Prototype photographique Davenport. Millimètres hypothétiques, non métrologiques.

Depuis le dossier parent : .cad-venv/bin/python cad-model/build.py
CadQuery 2.8.0 et trimesh. Les coordonnées du contour sont aussi modifiables ici.
X : grand alésage vers œillet. Z=0 : face plane. Z+ : face en relief.
"""
import json
from pathlib import Path
import cadquery as cq
import trimesh

SRC = Path(__file__).resolve().parent
OUT = SRC/"output"
OUT.mkdir(exist_ok=True)


def contour():
    # Silhouette estimée sur les vues arrière, moins masquées par les reliefs.
    return (cq.Workplane("XY").moveTo(0, 22).lineTo(88, 22)
            .threePointArc((98, 12), (88, 2))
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
    Le chevauchement de 0,20 mm avec le trou évite une simple tangence CAO.
    """
    # Une révolution par outil limite les auto-intersections numériques des
    # longs balayages hélicoïdaux fins dans OpenCascade.
    before = part.val().Volume()
    result = part
    import math
    for turn in range(math.ceil(length/pitch)):
        path = cq.Wire.makeHelix(pitch, pitch, radius)
        half_width = pitch*.30
        groove = (cq.Workplane("XZ").moveTo(radius-.20, -half_width)
                  .lineTo(radius+depth,0).lineTo(radius-.20,half_width).close()
                  .sweep(cq.Workplane(obj=path),isFrenet=True)
                  .translate((0,0,turn*pitch))
                  .rotate((0,0,0),(1,0,0),-90).translate(origin))
        cut = result.val().cut(groove.val(),tol=1e-6).clean()
        if not cut.isValid():
            raise RuntimeError("Soustraction d'un tour de filet invalide.")
        result = cq.Workplane(obj=cut)
    if before-result.val().Volume() < 1:
        raise RuntimeError("La rainure hélicoïdale n'enlève pas de matière.")
    return result


def entree_arrondie(radius, arrondi, origin, axis="Y"):
    """Outil de coupe à entrée évasée en quart de cercle, puis alésage droit."""
    a=arrondi
    tool=(cq.Workplane("XZ").moveTo(0,-2).lineTo(radius+a,-2)
          .lineTo(radius+a,0)
          .threePointArc((radius+a*.292893,a*.292893),(radius,a))
          .lineTo(0,a).close().revolve())
    if axis=="Y":
        tool=tool.rotate((0,0,0),(1,0,0),-90)
    elif axis=="-Z":
        tool=tool.rotate((0,0,0),(1,0,0),180)
    return tool.translate(origin)


def build(p):
    base = p["epaisseur_base"]
    tall = p["epaisseur_cadre"]
    nums=[v for v in p.values() if isinstance(v,(int,float)) and not isinstance(v,bool)]
    if min(nums) <= 0:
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
    head=p["epaisseur_grand_bossage"]-.8
    eye=p["epaisseur_oeillet"]-1.0
    envelope = (cq.Workplane("XZ").moveTo(-30,0).lineTo(105,0)
        .lineTo(105,eye).lineTo(82,eye)
        .spline([(77,eye+.5),(72,tall-2),(66,tall)],
                tangents=[(-1,0),(-1,0)],includeCurrent=True)
        .lineTo(34,tall)
        .spline([(29,tall-1),(25,head+4.8),(21,head)],
                tangents=[(-1,0),(-1,0)],includeCurrent=True)
        .lineTo(-30,head).close().extrude(80,both=True))
    part = blank.intersect(envelope)
    # Le disque atteint le contour du talon : pas de fausse collerette périphérique.
    pg,po=p["pt_alesage_grand"],p["pt_oeillet"]
    part = part.union(cq.Workplane("XY").center(*pg).circle(p["rayon_disque_grand"]).extrude(p["epaisseur_grand_bossage"]))
    part = part.union(cq.Workplane("XY").center(*po).circle(p["rayon_bossage_oeillet"]).extrude(p["epaisseur_oeillet"]))
    # Ouverture centrale traversante, arrondis continus sur toute la profondeur.
    pf=p["pt_fenetre"]
    window = (cq.Workplane("XY").center(*pf)
              .rect(p["fenetre_largeur"],p["fenetre_hauteur"]).extrude(tall+4)
              .edges("|Z").fillet(p["fenetre_rayon"]))
    part = part.cut(window)
    # Arrondis extérieurs construits par un profil circulaire, sans congé global
    # fragile aux jonctions des surfaces splines. La face inférieure reste plane.
    rad=p.get("rayon_bords",2.0)
    cap_profile=(cq.Workplane("YZ").moveTo(-28,0).lineTo(22,0)
        .lineTo(22,tall-rad)
        .threePointArc((22-rad*.292893,tall-rad*.292893),(22-rad,tall))
        .lineTo(-28+rad,tall)
        .threePointArc((-28+rad*.292893,tall-rad*.292893),(-28,tall-rad))
        .close().extrude(160,both=True))
    part=part.intersect(cap_profile)
    for pt,key in [(pg,"diametre_grand_alesage"),(po,"diametre_petit_alesage")]:
        x,y=pt
        r=p[key]/2
        part = part.cut(cylinder(r,tall+4,(x,y,-1),(0,0,1)))
        # Petits chanfreins d'entrée modélisés explicitement, sans affecter les gradins.
        top=p["epaisseur_grand_bossage"] if pt==pg else p["epaisseur_oeillet"]
        cone=cq.Solid.makeCone(r,r+.5,.5,cq.Vector(x,y,top-.5),cq.Vector(0,0,1))
        part=part.cut(cq.Workplane(obj=cone))
    # Gros passage latéral dans une seule paroi, débouchant dans la lumière.
    pe,pi=p["pt_trou_lateral_cadre_ext"],p["pt_trou_lateral_cadre_int"]
    zc=p["z_trou_lateral_cadre"]
    part=part.cut(cylinder(p["diametre_trou_lateral_cadre"]/2,16,(*pe,zc),(0,1,0)))
    # L'élément bombé observé dans la paroi opposée n'est plus un faux trou traversant.
    # Sa nature restant inconnue, il est uniquement figuré par un petit relief solidaire.
    rc=p["relief_bombe_rayon"]
    cap=cq.Workplane(obj=cq.Solid.makeSphere(rc,cq.Vector(*p["relief_bombe_centre"]),angleDegrees1=-90))
    part=part.union(cap)
    # Passage radial de l'œillet : il croise son alésage principal, sans traverser l'autre côté.
    qe,qi=p["pt_trou_lateral_oeillet_ext"],p["pt_trou_lateral_oeillet_int"]
    zo=p["z_trou_lateral_oeillet"]
    part=part.cut(cylinder(p["diametre_trou_lateral_oeillet"]/2,14,(*qe,zo),(0,1,0)))
    part=part.cut(entree_arrondie(p["diametre_trou_lateral_cadre"]/2,.65,(*pi,zc)))
    part=part.cut(entree_arrondie(p["diametre_trou_lateral_oeillet"]/2,.75,(*qi,zo)))
    part=part.cut(entree_arrondie(p["diametre_petit_alesage"]/2,.7,
                                (*po,p["epaisseur_oeillet"]),axis="-Z"))
    if p.get("taraudages_visuels", True):
        part=taraudage_visuel(part,p["diametre_trou_lateral_cadre"]/2,
                             p["pas_filet_cadre"],p["profondeur_filet_cadre"],14,
                             (pe[0],pe[1]+2,zc))
        part=taraudage_visuel(part,p["diametre_trou_lateral_oeillet"]/2,
                             p["pas_filet_oeillet"],p["profondeur_filet_oeillet"],12,
                             (qe[0],qe[1]+1,zo))
    shape=part.val().clean().scale(p["echelle"])
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise RuntimeError("Le résultat CAO doit être un solide unique valide.")
    # Régression du rebord signalé : le talon est plein jusqu'à sa face haute.
    assert shape.isInside(cq.Vector(-21*p["echelle"],0,(p["epaisseur_grand_bossage"]-.5)*p["echelle"]))
    return shape


def export():
    p=json.loads((SRC/"parameters.json").read_text())
    shape=build(p)
    cq.exporters.export(shape,str(OUT/"levier-prototype.step"))
    cq.exporters.export(shape,str(OUT/"levier-prototype.stl"),tolerance=.035,angularTolerance=.12)
    mesh=trimesh.load_mesh(OUT/"levier-prototype.stl")
    # Les coutures des petits outils hélicoïdaux créent quelques sommets doubles
    # à ~10 µm. Souder à 0,0001 mm puis éliminer uniquement les triangles dégénérés.
    mesh.merge_vertices(digits_vertex=4)
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.remove_unreferenced_vertices()
    mesh.export(OUT/"levier-prototype.stl")
    mesh=trimesh.load_mesh(OUT/"levier-prototype.stl")
    report={"version":3,"statut":p["statut"],"taraudages_geometriques":2,
            "transitions_courbes":True,"entrees_evasees":3,
            "element_bombe": "Relief illustratif, nature et dimensions non identifiées",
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
    report["volume_step_reimporte_mm3"] = imported.Volume()
    report["ecart_relatif_step"] = abs(imported.Volume()-shape.Volume())/shape.Volume()
    assert abs(imported.Volume()-shape.Volume())/shape.Volume()<.001
    (OUT/"verification.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
    # Exactement le même maillage pour l'aperçu : pas de modèle illustratif distinct.
    (OUT/"mesh.json").write_text(json.dumps({
        "vertices":mesh.vertices.round(3).tolist(),"faces":mesh.faces.tolist()
    },separators=(',',':')))
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=="__main__":
    export()
