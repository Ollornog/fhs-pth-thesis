#!/usr/bin/env bash
# Checks the measurable requirements of the guideline (LF = Leitfaden
# Bachelorarbeit Physiotherapie, version 5.0) against the last build.
# Run `latexmk` first. Usage: scripts/check-thesis.sh [--empirical]
# Exit code 0 = all checks passed, 1 = at least one check failed.
# German quotation marks („…“) in the messages are intended text, not shell quotes.
# shellcheck disable=SC1111
set -euo pipefail

cd "$(dirname "$0")/.."
# Output directory: build/ in a clone of the repository, otherwise next to thesis.tex.
BUILD=.
[[ -f build/thesis.aux ]] && BUILD=build
TYPE=literature
if [[ "${1:-}" == "--empirical" ]] || grep -qE '^\\documentclass\[[^]]*empirical' thesis.tex; then
  TYPE=empirical
fi

fail=0
ok()  { printf '✅ %s\n' "$1"; }
bad() { printf '❌ %s\n' "$1"; fail=1; }

for f in "$BUILD/thesis.log" "$BUILD/thesis.bbl"; do
  [[ -f "$f" ]] || { echo "❌ $f missing, run latexmk first"; exit 1; }
done

# 1. Scope: 7,000-9,000 words of running text (LF 3.2.6). Counted by the
#    class while typesetting (like Word counts the finished text): main text
#    from introduction to conclusion including citations; without headings,
#    tables, figures, captions, table notes and landscape pages.
words=$(grep -oP '\\fhs@wordcount\{\K[0-9]+' "$BUILD/thesis.aux" | tail -n1)
if [[ -z "$words" ]]; then
  bad "Umfang: keine Wortzahl in $BUILD/thesis.aux (Klasse zu alt?)"
elif (( words >= 7000 && words <= 9000 )); then
  ok "Umfang: $words Wörter Fließtext inkl. Kurzbelegen (7.000–9.000)"
else
  bad "Umfang: $words Wörter Fließtext inkl. Kurzbelegen, gefordert 7.000–9.000 (sonst „Nicht genügend“, LF 3.2.6)"
fi

# 2. Number of sources in the bibliography (LF 4.3)
mapfile -t entries < <(grep -oE '^\s*\\entry\{[^}]+\}\{[^}]+\}' "$BUILD/thesis.bbl" \
  | sed -E 's/^\s*\\entry\{([^}]+)\}\{([^}]+)\}/\1 \2/' | sort -u)
total=${#entries[@]}
articles=$(printf '%s\n' "${entries[@]}" | awk '$2 == "article"' | wc -l)
min=30; [[ $TYPE == empirical ]] && min=20
if (( total >= min )); then
  ok "Quellen: $total (mindestens $min)"
else
  bad "Quellen: $total, gefordert mindestens $min (sonst „Nicht genügend“, LF 4.3)"
fi

if [[ $TYPE == literature ]]; then
  # 3. More than half from international peer-reviewed journals (LF 4.3).
  #    Approximation: entries of type @article; peer review is not checked.
  if (( total > 0 && articles * 2 > total )); then
    ok "Zeitschriftenartikel: $articles von $total (mehr als die Hälfte; Peer-Review selbst prüfen)"
  else
    bad "Zeitschriftenartikel: $articles von $total, gefordert mehr als die Hälfte (LF 4.3)"
  fi

  # 4. At least 10 sources cited directly in the results chapter (LF 4.3)
  results=$(grep -v '^\s*%' chapters/04-results.tex \
    | grep -oP '\\[A-Za-z]*cite[s]?\*?(\[[^]]*\]){0,2}\{\K[^}]+' \
    | tr ',' '\n' | sed 's/^ *//; s/ *$//' | sort -u | grep -c . || true)
  if (( results >= 10 )); then
    ok "Quellen im Ergebnisteil: $results (mindestens 10)"
  else
    bad "Quellen im Ergebnisteil: $results, gefordert mindestens 10 (LF 4.3)"
  fi
fi

# 5. Abstracts max. one page each (LF 5.1)
if grep -q 'longer than one page' "$BUILD/thesis.log"; then
  bad "Zusammenfassung/Abstract länger als eine Seite (LF 5.1)"
else
  ok "Zusammenfassung und Abstract je höchstens eine Seite"
fi

# 6. No glyphs missing from the font (would print as empty boxes)
missing=$(grep -c 'Missing character' "$BUILD/thesis.log" || true)
if (( missing == 0 )); then
  ok "Schrift: alle Zeichen vorhanden"
else
  bad "Schrift: $missing fehlende Zeichen, siehe 'Missing character' in $BUILD/thesis.log"
fi

# 7. Undefined references or citations
if grep -qE 'There were undefined (references|citations)|Citation .* undefined' "$BUILD/thesis.log"; then
  bad "Undefinierte Verweise oder Zitate im Log"
else
  ok "Alle Verweise und Zitate aufgelöst"
fi

# 8. Gender-inclusive language is mandatory (LF 2.4, PO § 30 (8)); missing
#    gendering means "Nicht genügend". Finds common ungendered forms in
#    the text (not in comments); every hit has to be checked by hand.
gender_re='\b((Patient|Proband|Athlet|Autor|Therapeut|Physiotherapeut|Student|Klient)(en)?|(Teilnehmer|Sportler|Radsportler|Läufer|Spieler|Trainer|Leser|Betreuer|Mitarbeiter)(n|s)?|Arzt|Ärzte|Ärzten)\b(?![*:_])'
gender_hits=$(grep -nP "$gender_re" chapters/*.tex frontmatter/abstract-de.tex appendix/*.tex 2>/dev/null \
  | grep -vP '^[^:]+:[0-9]+:\s*%' || true)
if [[ -z "$gender_hits" ]]; then
  ok "Gendern: keine häufigen ungegenderten Formen gefunden"
else
  bad "Gendern: $(grep -c . <<<"$gender_hits") Zeile(n) mit möglicherweise ungegenderten Formen (LF 2.4, sonst „Nicht genügend“):"
  head -n 15 <<<"$gender_hits" | sed 's/^/     /'
fi

# 9. Every table and figure is referred to in the text (Word template comments:
#    "Im Fließtext muss ein Bezug zur Tabelle/Abbildung hergestellt werden").
#    Labels of tables and figures start with tab: or fig:.
src=$(cat chapters/*.tex appendix/*.tex | grep -v '^\s*%' || true)
unref=()
while IFS= read -r label; do
  [[ -z "$label" ]] && continue
  grep -qP "\\\\(?:[a-zA-Z]*ref)\\{$label\\}" <<<"$src" || unref+=("$label")
done < <(grep -oP '\\label\{\K(?:tab|fig):[^}]+' <<<"$src" | sort -u)
if (( ${#unref[@]} == 0 )); then
  ok "Jede Tabelle und Abbildung wird im Text erwähnt"
else
  bad "Ohne Bezug im Text (Formatvorlage): ${unref[*]}"
fi

# 9b. A heading is followed by text before the next lower heading (PO 2026-12-01):
#     "3 Theoretischer Hintergrund" directly followed by "3.1 ..." is a fault.
headings_bad=$(awk '
  FNR == 1 { last = -1 }
  /^[[:space:]]*%/ || /^[[:space:]]*$/ { next }
  { line = $0; sub(/%.*/, "", line) }
  match(line, /^[[:space:]]*\\(chapter|section|subsection|subsubsection)\*?[\[{]/) {
    cmd = substr(line, RSTART, RLENGTH); gsub(/[^a-z]/, "", cmd)
    lvl = (cmd == "chapter") ? 0 : (cmd == "section") ? 1 : (cmd == "subsection") ? 2 : 3
    if (last >= 0 && lvl > last) print FILENAME ":" FNR
    last = lvl; next
  }
  line ~ /^[[:space:]]*\\label\{[^}]*\}[[:space:]]*$/ { next }
  { last = -1 }
' chapters/*.tex)
if [[ -z "$headings_bad" ]]; then
  ok "Nach jeder Überschrift folgt Text vor der nächsten Unterüberschrift"
else
  bad "Überschrift direkt gefolgt von einer Unterüberschrift (einleitenden Absatz schreiben): $(paste -sd' ' <<<"$headings_bad")"
fi

# 10. Font size in tables: 10 pt (Word template comment); a smaller \tablefont is a
#     deviation: information only.
small=$(cat chapters/*.tex appendix/*.tex | grep -v '^\s*%' | grep -oP '\\tablefont\[\K[0-9.]+(?=\])' \
  | awk '$1 < 10' | sort -u | paste -sd' ' || true)
if [[ -n "$small" ]]; then
  echo "ℹ️  Tabellenschrift kleiner als 10 pt ($small pt): weicht von der Formatvorlage ab (10 pt)"
fi

# 11. Locators in citations (LF 5.4.1: precise statements need the page also for
#     indirect quotations; without printed page numbers a section such as
#     [Abschnitt „Results“]): information only.
cites=$(grep -vh '^\s*%' chapters/*.tex | grep -oP '\\[A-Za-z]*cite[s]?\*?(\[[^]]*\]){0,2}\{' || true)
cites_total=$(grep -c . <<<"$cites" || true)
cites_page=$(grep -cP '\]\{$|\]\[[^]]*\]\{$' <<<"$cites" || true)
echo "ℹ️  Zitate mit Fundstelle (Seite oder Abschnitt): $cites_page von $cites_total (bei genauen Aussagen angeben, LF 5.4.1; nur gedruckte Seitenzahlen)"

# 12. AI documentation in the appendix (LF 2.2): information only
prompts=$(cat appendix/*.tex | grep -c '^\s*\\aiprompt' || true)
echo "ℹ️  KI-Dokumentation: $prompts Beispielprompt(s) im Anhang; je eingesetztem KI-Werkzeug einer (LF 2.2)"

exit $fail
