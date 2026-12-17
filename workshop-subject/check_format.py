#!/usr/bin/env python3
"""Check a subject against the step format of the kit (README « La forme d'une étape »).

    python3 workshop-subject/check_format.py <subject_dir> [--max 50] [--intro-max 120]
                                             [--no-visual id1,id2] [--tools <workshop-content-tools>]

Errors (exit 1):
  - a step shows more than --max words before anything is unfolded;
  - the entrypoint shows more than --intro-max words;
  - a part opening (text between a part's title and its first step) shows more than --max words;
  - a step has a hint: the format has none, the toolbox replaces them;
  - a step to do has no `<!-- ws:doit -->` section, or no `- [ ]` line in it;
  - a list of the do-it section mixes `- [ ]` lines and ordinary ones: the platform only turns a
    list into boxes when every line of it is one, so the student would read `[ ]` as text;
  - a step has no visual (except the ids given with --no-visual: paper work, pair work, a stage);
  - with checkpoint_codes.yaml (decrypted): a code that is not a word of 1 to 5 letters a-z, a code
    used twice, or a `checkpoint` step with no code.
Warnings:
  - a step to do has no toolbox;
  - a code that starts a word of its own step (a student reading the step would guess it);
  - no checkpoint_codes.yaml (the platform will generate hexadecimal codes), or only its .gpg;
  - a step that looks like a feedback question (« Donne ton avis »…): feedback goes through the
    platform or Jump, never through a step.

A step validated by its quiz only (`validation: quiz` and no `ws:doit`) is a reading step: it needs
no do-it section and no toolbox.

"Visible" = what the step shows before anything is unfolded: the statement, the do-it panel and
the captions of animations. Not counted: the toolbox (the platform moves it to /toolbox), quizzes
(a separate panel), code blocks and inline code (read, not prose), the caption of a still image
(shown only when zoomed), titles, HTML comments.

Needs ws_parser.py from workshop-content-tools: --tools, or WS_TOOLS, or a clone next to the
current folder or next to this kit.
"""
import argparse
import os
import re
import sys
from pathlib import Path

WORD = re.compile(r"[0-9A-Za-zÀ-ÿœŒ'’-]+")
DOIT = "<!-- ws:doit -->"
CODE = re.compile(r"^[a-z]{1,5}$")
FEEDBACK = re.compile(r"\b(ton avis|votre avis|feedback|ressenti|satisfaction|note (l'|l’|cet )atelier|"
                      r"qu['’]as-tu pensé|as-tu aimé|avez-vous aimé)", re.I)


def load_parser(tools):
    here = Path(__file__).resolve().parent
    candidates = [tools, os.environ.get("WS_TOOLS"), "workshop-content-tools",
                  str(here.parent.parent / "workshop-content-tools")]
    for c in candidates:
        if c and (Path(c) / "ws_parser.py").exists():
            sys.path.insert(0, str(Path(c).resolve()))
            import ws_parser  # noqa: E402
            return ws_parser
    sys.exit("ws_parser.py introuvable : clone https://github.com/EpitechAcademy/workshop-content-tools "
             "et donne son chemin avec --tools ou WS_TOOLS")


def strip_hidden(md):
    md = re.sub(r"<!-- ws:toolbox -->.*?<!-- /ws:toolbox -->", "", md, flags=re.S)
    md = re.sub(r"<!-- ws:glossary -->.*?<!-- /ws:glossary -->", "", md, flags=re.S)
    md = re.sub(r"<details>.*?</details>", "", md, flags=re.S)
    md = re.sub(r"```.*?```", "", md, flags=re.S)
    # The caption of an animation is shown under its player; a still image's alt only when zoomed.
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)(?!\s*\n<!-- ws:anim)", "", md)
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"`[^`]*`", "", md)
    md = re.sub(r"\[CAPTURE À FAIRE[^\]]*\]", "", md)
    md = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"^#+ .*$", "", md, flags=re.M)
    md = re.sub(r"<[^>]+>", "", md)
    md = re.sub(r"^\s*- \[[ xX]\]", "", md, flags=re.M)
    return md


def strip_quizzes(md):
    return re.sub(r"<!-- ws: \{type: quiz.*?(?=\n<!-- ws|\n## |\Z)", "", md, flags=re.S)


def words(text):
    return [w for w in WORD.findall(text) if not re.fullmatch(r"[-'’]+", w)]


def has_visual(md):
    return bool(re.search(r"!\[[^\]]*\]\([^)]+\)", md))


def doit_section(md):
    """The do-it section: from the marker to the next heading of the same or a higher level, or the toolbox."""
    i = md.find(DOIT)
    if i < 0:
        return None
    rest = md[i + len(DOIT):]
    end = re.search(r"\n#{1,3} |\n<!-- ws:toolbox -->|\n<!-- ws: \{type: (quiz|hint)", rest)
    return rest[:end.start()] if end else rest


def check_codes(ws_parser, subject, root, errors, warnings):
    """The validation codes an author chose (checkpoint_codes.yaml): words, short, one per step."""
    checkpoints = [ex for doc in subject.documents for ex in doc.exercises if ex.validation == "checkpoint"]
    if not checkpoints:
        return
    if not (root / "checkpoint_codes.yaml").exists():
        sealed = (root / "checkpoint_codes.yaml.gpg").exists()
        warnings.append("codes chiffrés seulement : déchiffre-les (decrypt.sh) pour les contrôler" if sealed
                        else "pas de checkpoint_codes.yaml : la plateforme générera des codes hexadécimaux")
        return
    codes = {k: str(v).strip() for k, v in (ws_parser.load_checkpoint_codes(str(root)) or {}).items()}
    seen = {}
    for ex in checkpoints:
        code = codes.get(ex.slug)
        if not code:
            errors.append(f"{ex.slug} : pas de code dans checkpoint_codes.yaml")
            continue
        word = code.lower()
        if not CODE.match(word):
            errors.append(f"{ex.slug} : le code « {code} » doit être un mot de 5 lettres au plus, sans accent ni chiffre")
        seen.setdefault(word, []).append(ex.slug)
        text = (ex.title or "") + " " + strip_hidden(ex.body_md or "")
        if re.search(r"\b" + re.escape(word) + r"\w*", text, re.I):
            warnings.append(f"{ex.slug} : le code « {code} » commence un mot de l'étape, un élève peut le deviner")
    for word, slugs in seen.items():
        if len(slugs) > 1:
            errors.append(f"le code « {word} » sert à plusieurs étapes : {', '.join(slugs)}")


def mixed_lists(section):
    """How many lists of the section hold both `- [ ]` lines and ordinary ones.

    The platform (checklist.py) turns a list into boxes only when all its lines are tasks. Only the
    lines at the left margin are looked at: what is indented under a line belongs to that line.
    """
    count, tasks, plain = 0, 0, 0
    for line in section.split("\n") + ["."]:
        item = re.match(r"[-*+] (\[[ xX]\] )?", line)
        if item:
            tasks, plain = tasks + bool(item.group(1)), plain + (not item.group(1))
        elif line.strip() and not line[0].isspace():  # a paragraph, a heading: the list is over
            count += bool(tasks and plain)
            tasks, plain = 0, 0
    return count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("subject_dir")
    ap.add_argument("--max", type=int, default=50)
    ap.add_argument("--intro-max", type=int, default=120)
    ap.add_argument("--no-visual", default="", help="ids of steps allowed without a visual, comma-separated")
    ap.add_argument("--tools", default=None)
    args = ap.parse_args()

    ws_parser = load_parser(args.tools)
    subject = ws_parser.parse_subject(args.subject_dir)
    no_visual = {s for s in args.no_visual.split(",") if s}
    errors, warnings, rows = [], [], []

    for doc in subject.documents:
        for ex in doc.exercises:
            if (ex.context_md or "").strip():
                n = len(words(strip_hidden(ex.context_md)))
                rows.append((f"(ouverture) {ex.category[:30]}", n, None))
                if n > args.max:
                    errors.append(f"ouverture « {ex.category} » : {n} mots (max {args.max})")
            md = ex.body_md or ""
            n = len(words(strip_hidden(strip_quizzes(md))))
            visual = has_visual(md)
            rows.append((ex.slug, n, visual))
            if n > args.max:
                errors.append(f"{ex.slug} : {n} mots (max {args.max})")
            if not visual and ex.slug not in no_visual:
                errors.append(f"{ex.slug} : pas de visuel (ou --no-visual {ex.slug} si c'est voulu)")
            if FEEDBACK.search((ex.title or "") + " " + strip_hidden(strip_quizzes(md)) + " " + md):
                warnings.append(f"{ex.slug} : ressemble à une demande d'avis ; le feedback passe par la plateforme ou Jump, pas par une étape")
            if ex.hints or "{type: hint}" in md:
                errors.append(f"{ex.slug} : {len(ex.hints) or 'des'} indice(s) ; mets ce qu'ils apportent dans la boîte à outils")
            reading = ex.validation == "quiz" and DOIT not in md
            if not reading:
                section = doit_section(md)
                if section is None:
                    errors.append(f"{ex.slug} : pas de section « À toi de jouer » ({DOIT})")
                elif not re.search(r"^\s*- \[ \]", section, re.M):
                    errors.append(f"{ex.slug} : la section « À toi de jouer » n'a aucune case « - [ ] »")
                elif mixed_lists(section):
                    errors.append(f"{ex.slug} : une liste mélange des cases « - [ ] » et des lignes ordinaires ; "
                                  "la plateforme n'affiche des cases que si toutes les lignes en sont")
                if "<!-- ws:toolbox -->" not in md:
                    warnings.append(f"{ex.slug} : pas de boîte à outils")

    check_codes(ws_parser, subject, Path(args.subject_dir), errors, warnings)

    entry = Path(args.subject_dir) / subject.manifest["project"]["entrypoint"]
    intro_words = len(words(strip_hidden(entry.read_text(encoding="utf-8"))))
    if intro_words > args.intro_max:
        errors.append(f"intro : {intro_words} mots (max {args.intro_max})")

    width = max(len(r[0]) for r in rows) if rows else 10
    for slug, n, visual in rows:
        mark = "" if visual is None else ("visuel" if visual else "      ")
        flag = "  trop long" if n > args.max else ""
        print(f"{slug:<{width}}  {n:>4} mots  {mark}{flag}")
    counts = sorted(r[1] for r in rows if r[2] is not None)
    if counts:
        print(f"\nintro : {intro_words} mots (max {args.intro_max})")
        print(f"étapes : {len(counts)}, médiane {counts[len(counts) // 2]} mots, max {counts[-1]} (max permis {args.max})")
    for w in warnings:
        print(f"attention : {w}")
    for e in errors:
        print(f"erreur : {e}")
    print("ok : le sujet suit la forme d'une étape" if not errors else f"{len(errors)} erreur(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
