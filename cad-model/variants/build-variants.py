"""Variantes A (réplique + surépaisseurs d'usinage) et B (DfAM) du levier.

Base : parameters.json (estimations visuelles — pas de cotes mesurées).
À relancer après le relevé avec les cotes réelles.

Usage : .cad-venv/bin/python cad-model/variants/build-variants.py
"""
import json
import sys
from pathlib import Path
import cadquery as cq
import trimesh

SRC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SRC))
import build as base_mod

OUT = SRC/"output"
OUT.mkdir(exist_ok=True)

# Surépaisseur d'usinage par face (mm) — hypothèse LPBF + reprise.
ALV = 0.5


def params():
    return json.loads((SRC/"parameters.json").read_text())


def export_shape(shape, name, report_extra):
    stem = OUT/name
    cq.exporters.export(shape, str(stem.with_suffix(".step")))
    cq.exporters.export(shape, str(stem.with_suffix(".stl")), tolerance=.035, angularTolerance=.12)
    # Même réparation que build.export : coutures des outils hélicoïdaux.
    mesh = trimesh.load_mesh(stem.with_suffix(".stl"))
    mesh.merge_vertices(digits_vertex=4)
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.remove_unreferenced_vertices()
    mesh.export(stem.with_suffix(".stl"))
    mesh = trimesh.load_mesh(stem.with_suffix(".stl"))
    report = {"variante": name, "cad_valide": shape.isValid(),
              "solides": len(shape.Solids()), "maillage_ferme": bool(mesh.is_watertight),
              "normales_coherentes": bool(mesh.is_winding_consistent),
              "composants_maillage": len(mesh.split()),
              "volume_cao_mm3": shape.Volume(), "volume_stl_mm3": float(mesh.volume),
              "dimensions_mm": mesh.extents.tolist(), **report_extra}
    assert mesh.is_watertight and mesh.is_winding_consistent and len(mesh.split()) == 1
    assert abs(mesh.volume - shape.Volume()) / shape.Volume() < .005
    (OUT/(name+"-verification.json")).write_text(json.dumps(report, indent=2, ensure_ascii=False))
    return report


def variante_a(p):
    """Réplique : mêmes formes, alésages/trous réduits de la surépaisseur
    (re-percés/alésés après impression). Filets gardés visuellement."""
    q = dict(p)
    q["diametre_grand_alesage"] = p["diametre_grand_alesage"] - 2*ALV
    q["diametre_petit_alesage"] = p["diametre_petit_alesage"] - 2*ALV*0.6
    q["diametre_trou_lateral_cadre"] = p["diametre_trou_lateral_cadre"] - 2*ALV*0.8
    q["diametre_trou_lateral_oeillet"] = p["diametre_trou_lateral_oeillet"] - 2*ALV*0.6
    q["statut"] = "VARIANTE A — réplique + surépaisseurs d'usinage (hypothèses)"
    # Filets usinés après impression : rainures visuelles désactivées.
    q["taraudages_visuels"] = False
    shape = base_mod.build(q)
    return shape, {"sur_epaisseur_usinage_mm": ALV,
                   "alesages_reduits": ["grand", "petit", "trou_lateral_cadre", "trou_lateral_oeillet"]}


def variante_b(p):
    """DfAM : interfaces identiques, formes libérées.

    Hypothèses en attendant les cotes réelles :
    - coins de fenêtre plus arrondis (auto-support,rayon ≥ 6 mm)
    - rayons de bord supérieurs (3,5 mm)
    - section de base allégée (8 → 6,5 mm)
    - poche de décharge organique à droite de la fenêtre (si géométrie valide)
    """
    q = dict(p)
    q.update({
        "statut": "VARIANTE B — DfAM (hypothèses, à recaler sur relevé)",
        "fenetre_rayon": 6.0,
        "rayon_bords": 3.5,
        "epaisseur_base": 6.5,
        "taraudages_visuels": False,
        # interfaces inchangées : diamètres de perçage = variante A (reprise d'usinage)
        "diametre_grand_alesage": p["diametre_grand_alesage"] - 2*ALV,
        "diametre_petit_alesage": p["diametre_petit_alesage"] - 2*ALV*0.6,
        "diametre_trou_lateral_cadre": p["diametre_trou_lateral_cadre"] - 2*ALV*0.8,
        "diametre_trou_lateral_oeillet": p["diametre_trou_lateral_oeillet"] - 2*ALV*0.6,
    })
    shape = base_mod.build(q)
    # Poche de décharge : ellipsoïde dans la zone pleine à droite de la fenêtre.
    # Fenêtre : x∈[30,58], y∈[-18,10]. Poche centrée x≈72, évite l'œillet (88,12,r10).
    poche = cq.Workplane("XY").center(71, -2).ellipse(7, 5).extrude(30, both=True)
    try:
        test = shape.cut(poche.val())
        if test.isValid() and len(test.Solids()) == 1:
            shape = test
            poche_ok = True
        else:
            poche_ok = False
    except Exception:
        poche_ok = False
    return shape, {"poche_decharge": poche_ok, "fenetre_rayon": q["fenetre_rayon"],
                   "rayon_bords": q["rayon_bords"], "epaisseur_base": q["epaisseur_base"]}


def main():
    p = params()
    for name, fn in [("levier-A", variante_a), ("levier-B", variante_b)]:
        shape, extra = fn(p)
        report = export_shape(shape, name, extra)
        print(name, json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
