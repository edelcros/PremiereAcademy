#!/usr/bin/env python3
"""Construit le site Première Académie.

Usage : python3 build.py   (depuis la racine du dépôt)

- src/base.css            styles communs (palette reprise d'ExploitAcademy)
- src/<matiere>/<slug>.html  contenu d'une leçon (sections <section id=...>)
- MATIERES ci-dessous      liste des briques et sous-briques (leçons)

Pour ajouter une leçon : écrire src/maths/<slug>.html, l'ajouter dans la bonne
brique de MATIERES (avec "slug"), puis relancer le script. Les pages produites
(index.html, maths/*.html) sont autonomes et s'ouvrent sans connexion.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
VERSION = "5 décembre 2026"

# État : "pas commencé" | "en cours" | "complet"
MATIERES = [
    {
        "id": "maths",
        "nom": "Mathématiques",
        "sous_titre": "Tronc commun de 1re générale (programme intégré à l'enseignement scientifique, BO du 2 avril 2026)",
        "briques": [
            {
                "id": "algebre", "nom": "Algèbre & calcul", "css": "Ls",
                "desc": "Calculer, transformer, faire évoluer des nombres.",
                "lecons": [
                    {"slug": "evolutions-variations", "chap": "Ch. 2", "titre": "Évolutions et variations",
                     "resume": "Proportions, taux d'évolution, coefficient multiplicateur", "etat": "en cours"},
                    {"chap": "Ch. 4", "titre": "Suites arithmétiques", "resume": "croissance linéaire"},
                    {"chap": "Ch. 6", "titre": "Suites géométriques", "resume": "croissance exponentielle"},
                ],
            },
            {
                "id": "fonctions", "nom": "Fonctions", "css": "La",
                "desc": "Décrire comment une grandeur dépend d'une autre.",
                "lecons": [
                    {"chap": "Ch. 4", "titre": "Fonctions affines", "resume": "rappel de Seconde"},
                    {"chap": "Ch. 5", "titre": "Fonctions du second degré", "resume": "parabole, sommet, signe"},
                    {"chap": "Ch. 6", "titre": "Fonctions exponentielles", "resume": "x ↦ aˣ, taux moyen"},
                    {"chap": "Ch. 7", "titre": "Nombre dérivé et fonction dérivée", "resume": "tangente, variations"},
                ],
            },
            {
                "id": "stats", "nom": "Statistiques & probabilités", "css": "Ld",
                "desc": "Lire des données et mesurer le hasard.",
                "lecons": [
                    {"slug": "statistiques", "chap": "Ch. 1", "titre": "Statistiques à deux caractères",
                     "resume": "Tableaux croisés, diagrammes, nuage de points, écart-type", "etat": "en cours"},
                    {"slug": "probabilites-conditionnelles", "chap": "Ch. 3", "titre": "Fréquences et probabilités conditionnelles",
                     "resume": "Fréquences marginales et conditionnelles, probabilité « sachant que », arbres", "etat": "en cours"},
                ],
            },
            {
                "id": "geometrie", "nom": "Géométrie", "css": "Li",
                "desc": "Figures, repères, mesures. Peu présente dans le tronc commun de 1re : la brique se remplira si le cours en parle.",
                "lecons": [],
            },
        ],
        "transverse": {
            "nom": "Automatismes — toute l'année",
            "lecons": [
                {"slug": "automatismes-fractions", "chap": "Auto.", "titre": "Calcul avec les fractions",
                 "resume": "Priorités, fractions, changements d'écriture", "etat": "en cours"},
            ],
        },
    },
]

AUTRES_MATIERES = ["Français", "Physique-chimie", "SVT", "Histoire-géographie", "Anglais"]

EXTRA_CSS = """
.subj{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.state{font:600 11.5px var(--f-body);letter-spacing:.04em;padding:2px 8px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--muted);white-space:nowrap}
.state.encours{color:var(--app);border-color:var(--app);background:var(--app-bg)}
.state.complet{color:var(--data);border-color:var(--data);background:var(--data-bg)}
.cell .ch{font:500 11px var(--f-mono);color:var(--muted);display:block}
.brick-desc{font-size:12.5px;font-weight:400;color:var(--muted);display:block;margin-top:4px}
.empty{flex:1 1 100%;font-size:13.5px;color:var(--muted);border:1px dashed var(--line);border-radius:7px;padding:8px 10px}
.rule{background:var(--surface);border:2px solid var(--socle);border-radius:12px;padding:16px 20px;margin:16px 0;max-width:86ch}
.rule b.t{display:block;font:700 11.5px var(--f-body);letter-spacing:.1em;text-transform:uppercase;color:var(--socle);margin-bottom:8px}
.rule ul{margin:0;padding-left:18px}.rule li{margin:6px 0}
.formula{font:600 17px/1.5 var(--f-body);text-align:center;background:var(--socle-bg);border-radius:8px;padding:10px 14px;margin:12px 0;max-width:86ch}
.ex{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--data);border-radius:0 10px 10px 0;padding:14px 18px;margin:14px 0;max-width:86ch}
.ex h3{margin-top:0}
.ex ol,.ex ul{margin:6px 0;padding-left:22px}.ex li{margin:4px 0}
.lvl{font:600 11.5px var(--f-body);padding:2px 8px;border-radius:999px;margin-left:8px;vertical-align:2px}
.lvl.f{background:var(--data-bg);color:var(--data)}.lvl.m{background:var(--app-bg);color:var(--app)}.lvl.d{background:var(--run-bg);color:var(--run)}
details.corr{margin-top:10px;border-top:1px dashed var(--line);padding-top:8px}
details.corr summary{cursor:pointer;font-weight:700;color:var(--accent);list-style:none}
details.corr summary::before{content:"▸ ";}
details.corr[open] summary::before{content:"▾ ";}
details.corr>div{margin-top:8px;background:var(--data-bg);border-radius:8px;padding:10px 14px}
.errs{list-style:none;padding:0;margin:14px 0;display:grid;gap:8px;max-width:86ch}
.errs li{background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--run);border-radius:0 8px 8px 0;padding:10px 14px}
.done-box{display:flex;align-items:center;gap:10px;margin-top:16px;font-weight:600}
.done-box input{width:20px;height:20px;accent-color:var(--data)}
td:first-child{font-weight:400}
table.small{min-width:0}
.layer>h4{flex-direction:column;align-items:flex-start;justify-content:center;gap:2px}
div.cell{border-style:dashed!important;background:transparent;color:var(--muted)}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700'
         '&family=Source+Sans+3:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap">')

PROGRESS_JS = """<script>
document.querySelectorAll('[data-done]').forEach(function(box){
  var k='pa-done-'+box.dataset.done;
  try{box.checked=localStorage.getItem(k)==='1';}catch(e){}
  box.addEventListener('change',function(){try{localStorage.setItem(k,box.checked?'1':'0');}catch(e){}});
});
document.querySelectorAll('[data-badge]').forEach(function(el){
  try{if(localStorage.getItem('pa-done-'+el.dataset.badge)==='1'){el.textContent='✓ compris';el.classList.add('complet');}}catch(e){}
});
</script>"""


def css():
    return (SRC / "base.css").read_text(encoding="utf-8") + EXTRA_CSS


def page(title, toc, body, back=None):
    toc_html = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc)
    back_html = f'<a class="back" href="{back}">← Retour à Première Académie</a>' if back else ""
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{FONTS}
<style>{css()}</style></head><body>
<div class="wrap">
<nav class="toc" aria-label="Sommaire">
  {back_html}
  <p>Sommaire</p>
  <ol>{toc_html}</ol>
</nav>
<main>
{body}
</main></div>
{PROGRESS_JS}
</body></html>
"""


def state_badge(lecon):
    etat = lecon.get("etat", "pas commencé")
    cls = {"en cours": "encours", "complet": "complet"}.get(etat, "")
    return f'<span class="state {cls}">{etat}</span>'


def build_lessons(mat):
    out = ROOT / mat["id"]
    out.mkdir(exist_ok=True)
    all_bricks = mat["briques"] + [dict(mat["transverse"], id="auto", nom=mat["transverse"]["nom"])]
    n = 0
    for brique in all_bricks:
        for lec in brique["lecons"]:
            if "slug" not in lec:
                continue
            frag = (SRC / mat["id"] / f'{lec["slug"]}.html').read_text(encoding="utf-8")
            toc = []
            for part in frag.split('<section id="')[1:]:
                sid = part.split('"', 1)[0]
                h2 = part.split("<h2>", 1)[1].split("</h2>", 1)[0]
                toc.append((sid, html.unescape(h2.split("</span>")[-1])))
            hero = f"""<header class="hero">
  <p class="eyebrow">{html.escape(mat['nom'])} · {html.escape(brique['nom'])} · {html.escape(lec['chap'])}</p>
  <h1>{html.escape(lec['titre'])}</h1>
  <p class="lead">{html.escape(lec['resume'])}.</p>
  <label class="done-box"><input type="checkbox" data-done="{lec['slug']}"> J'ai compris cette leçon</label>
</header>"""
            foot = f'<footer>Première Académie · {html.escape(mat["nom"])} · mis à jour le {VERSION}. <a href="../index.html">Retour aux briques</a></footer>'
            (out / f'{lec["slug"]}.html').write_text(
                page(f'{lec["titre"]} — Première Académie', toc, hero + frag + foot, back="../index.html"),
                encoding="utf-8")
            n += 1
    return n


def cell(mat_id, lec):
    ch = f'<span class="ch">{html.escape(lec["chap"])}</span>'
    if "slug" in lec:
        return (f'<a class="cell" href="{mat_id}/{lec["slug"]}.html">{ch}{html.escape(lec["titre"])}'
                f'<small>{html.escape(lec["resume"])} — ouvrir →</small>'
                f'<span class="state encours" data-badge="{lec["slug"]}" style="margin-top:6px;display:inline-block">{lec.get("etat","en cours")}</span></a>')
    return f'<div class="cell">{ch}{html.escape(lec["titre"])}<small>{html.escape(lec["resume"])} — à venir</small></div>'


def build_index():
    sections, toc = [], [("accueil", "Comment ça marche")]
    for mat in MATIERES:
        layers = []
        for b in mat["briques"]:
            cells = "".join(cell(mat["id"], l) for l in b["lecons"]) or '<div class="empty">Aucune leçon pour l\'instant.</div>'
            layers.append(f'<div class="layer {b["css"]}"><h4>{html.escape(b["nom"])}<span class="brick-desc">{html.escape(b["desc"])}</span></h4><div class="cells">{cells}</div></div>')
        side_cells = "".join(cell(mat["id"], l) for l in mat["transverse"]["lecons"])
        rows = []
        for b in mat["briques"] + [dict(mat["transverse"], nom=mat["transverse"]["nom"])]:
            for l in b["lecons"]:
                lien = f'<a href="{mat["id"]}/{l["slug"]}.html">{html.escape(l["titre"])}</a>' if "slug" in l else html.escape(l["titre"])
                rows.append((l["chap"], f'<tr><td class="mono">{html.escape(l["chap"])}</td><td>{lien}</td><td>{html.escape(b["nom"])}</td><td>{state_badge(l)}</td></tr>'))
        rows.sort(key=lambda r: (r[0] == "Auto.", r[0]))
        nb = sum(1 for b in mat["briques"] for l in b["lecons"] if "slug" in l) + len(mat["transverse"]["lecons"])
        toc += [(mat["id"], mat["nom"]), (mat["id"] + "-etat", "Où on en est")]
        sections.append(f"""
<section id="{mat['id']}">
  <h2><span class="num">01</span>{html.escape(mat['nom'])}</h2>
  <p>{html.escape(mat['sous_titre'])}. Chaque grande case est une <strong>brique</strong> ; chaque petite case est une <strong>leçon</strong> du cahier. Les cases en pointillé gris arrivent au fil des cours.</p>
  <div class="arch">
    <div class="layers">{''.join(layers)}</div>
    <div class="side" style="background:var(--run-bg)"><strong>{html.escape(mat['transverse']['nom'])}</strong>{side_cells}</div>
  </div>
</section>
<section id="{mat['id']}-etat">
  <h2><span class="num">02</span>Où on en est</h2>
  <p>{nb} leçons ouvertes. Une leçon passe à « complet » quand tout le chapitre a été vu en classe.</p>
  <div class="tbl"><table class="small"><thead><tr><th>Chapitre</th><th>Leçon</th><th>Brique</th><th>État</th></tr></thead><tbody>{''.join(r[1] for r in rows)}</tbody></table></div>
</section>""")
    autres = "".join(f'<span class="chip soon">{html.escape(m)} — à venir</span>' for m in AUTRES_MATIERES)
    toc.append(("autres", "Autres matières"))
    body = f"""<header class="hero" id="accueil">
  <p class="eyebrow">Centre d'apprentissage · classe de première</p>
  <h1>Première Académie</h1>
  <p class="lead">Les cours du cahier, remis en ordre et expliqués simplement. Une brique par grand thème, une leçon par chapitre. Dans chaque leçon : l'idée, le vocabulaire, les règles à retenir, des exemples pas à pas, les pièges et des exercices avec leur correction cachée.</p>
  <div class="legend">
    <span class="chip"><i class="c-socle"></i>Algèbre &amp; calcul</span>
    <span class="chip"><i class="c-app"></i>Fonctions</span>
    <span class="chip"><i class="c-data"></i>Statistiques &amp; probabilités</span>
    <span class="chip"><i class="c-ident"></i>Géométrie</span>
    <span class="chip"><i class="c-run"></i>Automatismes</span>
  </div>
  <aside class="ops ana"><b class="t">Comment l'utiliser</b><p>Ouvre une leçon, lis l'idée et les exemples, essaie les exercices sur une feuille, puis clique sur « Voir la correction ». Coche « J'ai compris » en haut de la leçon : la case l'affichera ici.</p></aside>
</header>
{''.join(sections)}
<section id="autres">
  <h2><span class="num">03</span>Autres matières</h2>
  <p>Les prochaines briques, quand leurs cours arriveront.</p>
  <div class="legend">{autres}</div>
  <footer>Première Académie · mis à jour le {VERSION}. Les pages fonctionnent sans connexion (seules les polices viennent d'Internet).</footer>
</section>"""
    (ROOT / "index.html").write_text(page("Première Académie", toc, body), encoding="utf-8")


if __name__ == "__main__":
    n = sum(build_lessons(m) for m in MATIERES)
    build_index()
    print(f"index.html + {n} leçons générées")
