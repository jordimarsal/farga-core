"""Evidence strings: why a model serves a role.

Every routing line carries its evidence (the debrief contract: proposals are
text with `why bench:` citations). Sources, newest first:

  - fleet-eval 2026-11-23 (P2b reduida n=8, C2 n=33): TWO role signals were
    measured and BURIED. NULL_RESULTS below records both with citations so no
    proposal re-routes on them. The reviewer leaderboard also demonstrated the
    winner's curse live (minicpm 0.56 at n=9 -> 0.27 at n=33).
  - **REVISIO 2026-12-06**: el P2b del 23-11 va córrer amb sandboxes trencats
    (worktrees sense .git -> tots els tests en error de col·lecció) i el corpus
    era el vell. Reparats + corpus v2 (n=8, executor fix qwen38, denominador
    baseline): els numeros de planner-effect han canviat molt — pla huma 16/20
    a P01 (0.80), Huihui 17/20 (0.85), **qwen4 19/20 (0.95) i 107/130 a P17
    (0.82) — els dos registres de la bateria** — pero qwen4 es tot-o-res
    (P02/P06/P19 a zero; total 130/359 = 36.2%). El NULL del planner segueix
    POLITICA (no re-enrutem encara), pero el numer del 23-11 ja no es
    citable: vegeu NULL_RESULTS["planner"] i WHY_BENCH["local/qwen4"].
  - ASSIGNACIO.md S dispatch map (fleet-eval 2026-11-15): the IMPLEMENTER
    signal survived every gate (gemma4, only 10/10 + 10/10 of the fleet).
  - ggufbench v5 by_lang: worker-per-language selection — the only live
    best-of-breed channel.

No number invented here; every cited figure lives in the fleet-eval repo
(github.com/jordimarsal/fleet-eval) or ggufbench's report.
"""

from __future__ import annotations

from farga_core.schema import Models

S5_RULE = (
    "S5 llama-slots — un servidor carrega un sol model i els rols d'un run son "
    "sequencials al mateix proces; tots els rols al mateix servidor"
)

# Signals measured and buried on 2026-11-23. Routing on these roles is not
# evidence-based: any proposal that re-introduces them must first beat these
# nulls with a larger corpus (see fleet-eval docs/ARTICLE-NOTES.md).
NULL_RESULTS: dict[str, str] = {
    "planner": (
        "SENVAL DUBTE (reobert 2026-12-06): el NULL del 23-11 (pla huma 0.198 "
        "vs Huihui 0.204, P2b reduida n=8) es va mesurar amb sandboxes trencats "
        "i corpus vell — NO es citable. Amb sandboxes reparats + corpus v2 + "
        "executor fix qwen38 (fleet-eval 0feacc7): pla huma 16/20 a P01 (0.80), "
        "Huihui 17/20 (0.85), qwen4 19/20 (0.95, record). La variancia entre "
        "models ara existeix pero qwen4 es tot-o-res (4 tasques a zero, total "
        "130/359 = 36.2%). "
        "EXPERIMENT THINKING (2026-12-07): els plans de qwen4 regenerats amb "
        "thinking ON (effort default high; les runs anteriors el forçaven a "
        "off) mouen P06 de 0/6 a 6/6 (1.00, causal) pero P02/P19 segueixen a "
        "zero i P17 repeteix 107/130 exacte — total 136/359 (37.9%). El "
        "thinking canvia l'executabilitat PER TASCA, no es un unlock global. "
        "POLITICA vigent: el planning no s'enruta per model fins que un passeig "
        "de flota completa (tots els planners, mateix executor, mateix corpus "
        "reparat) ho justifiqui. El fa l'agent de la sessio. Desempat sota "
        "nul, si algú aïlla el rol per velocitat: qwen36 (207 t/s); MAI el "
        "qwen4b — ultim a P v2 i col·lapse 0/20 a P01."
    ),
    "reviewer": (
        "SENVAL PLA (C2 n=33, fleet-eval 775120f): banda 0.12-0.33, McNemar "
        "aparellat sense cap parell significatiu (p minima 0.18). Winner's "
        "curse demostrat: minicpm 0.56 (n=9) -> 0.27 (n=33). Strata es "
        "REFERENCIA per convencio (sintetica C 0.86), no per mesura. "
        "Matís 2026-12-06: qwen4 entra amb fleet B 10/10 (nomes gemma4 i els "
        "dos Inkling el tenien) i dispatch E 0.95 COMPLET — candidat fort a "
        "revisio, sense C2 propi encara."
    ),
}

# S5-collapsed default: the fleet's only surviving implementer signal.
DEFAULT_MODEL = "local/gemma4"

WHY_BENCH: dict[str, str] = {
    DEFAULT_MODEL: (
        "fleet-eval dispatch 2026-11-15: unic 10/10 (implementar) + 10/10 "
        "(reproduir) — l'unic senyal de rol que va sobreviure les portes del "
        "23-11. Com a ressenyador de defectes reals NO: C2 6/33 (0.18). "
        "ASSIGNACIO S dispatch"
    ),
    "local/qwen36": (
        "v5 OFF 0.88 global (tools 0.94, agent 0.92), el mes rapid (207 t/s); "
        "alternativa fast_tools NOMES — com a ressenyor el mes sorollos de la "
        "flota (C2: 0.18 recall, 239 FP). ASSIGNACIO S dispatch"
    ),
    "local/strata": (
        "REFERENCIA per convencio (NULL_RESULTS['reviewer']): sintetica C 0.86, "
        "B 10/10, D 7/7; defectes reals C2 9/33 (0.27), banda alta sense "
        "significancia. lent (74 t/s), viu a 8080. ASSIGNACIO S dispatch"
    ),
    "local/qwen38": (
        "model diari (13 GB, mes VRAM lliure); codi NOMES amb thinking ON i "
        "sostre >=16k. ASSIGNACIO S dispatch"
    ),
    "local/minicpm": (
        "C2 9/33 (0.27): el guanyador de la primera onada (0.56 a n=9) era "
        "winner's curse. v5 global 0.85; visio via mmproj. model diari "
        "alternatiu, mai ressenyor per ranking"
    ),
    "local/inkling2": (
        "C2 11/33 (0.33) capdavanter NOMINAL sense cap parell significatiu "
        "(McNemar p>=0.18); dispatch E 5/5. Inkling 2 Mini (26.2B MoE looped, "
        "layout Mainline_Support). També inestable en servei el seu germà "
        "uncensored (2 crashes documentats)."
    ),
    "local/qwen4": (
        "NOU 2026-12-06 (fleet-eval 0feacc7 + banc v5 net): context "
        "1.048.576 mesurat en viu (el maxim de l'estol, experts a RAM via -ot). "
        "v5 OFF 0.80 global (tools 0.94, code 0.85, agent 0.96 - el millor del "
        "pool actiu) a 34 t/s banc / 112 t/s prompt curt. fleet: A 7/10, "
        "B 10/10 (nomes gemma4 i els Inkling), C 0.71, D 6/7, E 0.95 COMPLET. "
        "Planner: P 0.55 (12/23, f1 0.475) RECORD en paper; P2b 36.2% TOT-O-RES "
        "(P01 0.95 i P17 0.82 son records, pero P02/P06/P19 a zero) - per a "
        "planificar amb ell, mira NULL_RESULTS['planner']. Experiment thinking "
        "(2026-12-07): amb effort high el pla de P06 pasa de 0/6 a 6/6 (causal) "
        "i el total puja a 37.9% - els plans febles de P02/P19 no milloren. "
        "També a Strata (local/strata-qwen4, UD-Q4_K_M): 189 t/s, MTP + visio."
    ),
}

# The dispatch map, per role — collapsed to one server by S5 before it reaches
# a manifest (see default_models). No "planner" entry: planning is not routed
# per model (NULL_RESULTS["planner"]).
DISPATCH_MAP: dict[str, str] = {
    "worker": DEFAULT_MODEL,
    "reviewer": "local/strata",
}


def why_for(model: str, all_same_server: bool) -> str:
    base = WHY_BENCH.get(model, "registry local; sense mesura dedicada al mapa")
    return f"{S5_RULE}. {base}" if all_same_server else base


def default_models(preferred: str = DEFAULT_MODEL) -> Models:
    """S5-collapsed defaults: every role on `preferred`, dispatch map as alternatives.

    The planner field stays for BW_ROLE_* compatibility (buildwright expects the
    three roles) but carries no routing claim: it rides `preferred` like the
    rest, and NULL_RESULTS["planner"] documents why no map entry exists.
    """
    return Models(
        planner=preferred,
        worker=preferred,
        reviewer=preferred,
        alternatives={
            "review_heavy": DISPATCH_MAP["reviewer"],
            "fast_tools": "local/qwen36",
        },
    )
