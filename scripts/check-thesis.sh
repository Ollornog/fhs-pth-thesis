#!/usr/bin/env bash
# Checks the measurable requirements of the guideline (LF = Leitfaden
# Bachelorarbeit Physiotherapie, version 5.0) against the last build.
# Run `latexmk` first. Usage: scripts/check-thesis.sh [--empirical]
# Exit code 0 = all checks passed, 1 = at least one check failed.
# Portable (macOS: bash 3.2, BSD grep/sed/paste): POSIX grep -E and sed only, no grep -P,
# no mapfile, no \s or \K; a test runs it with BusyBox tools (tests/test_check_thesis.py).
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
words=$(grep -oE '\\fhs@wordcount\{[0-9]+' "$BUILD/thesis.aux" | sed 's/.*{//' | tail -n1)
if [[ -z "$words" ]]; then
  bad "Umfang: keine Wortzahl in $BUILD/thesis.aux (Klasse zu alt?)"
elif (( words >= 7000 && words <= 9000 )); then
  ok "Umfang: $words Wörter Fließtext inkl. Kurzbelegen (7.000–9.000)"
else
  bad "Umfang: $words Wörter Fließtext inkl. Kurzbelegen, gefordert 7.000–9.000 (sonst „Nicht genügend“, LF 3.2.6)"
fi

# 2. Number of sources in the bibliography (LF 4.3)
entries=$(grep -oE '^[[:space:]]*\\entry\{[^}]+\}\{[^}]+\}' "$BUILD/thesis.bbl" \
  | sed -E 's/^[[:space:]]*\\entry\{([^}]+)\}\{([^}]+)\}/\1 \2/' | sort -u || true)
total=$(grep -c . <<<"$entries" || true)
articles=$(awk '$2 == "article"' <<<"$entries" | grep -c . || true)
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
  results=$(grep -v '^[[:space:]]*%' chapters/04-results.tex \
    | grep -oE '\\[A-Za-z]*cites?\*?(\[[^]]*\]){0,2}\{[^}]+' \
    | sed -E 's/^\\[A-Za-z]*cites?\*?(\[[^]]*\]){0,2}\{//' \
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
#    ERE has neither \b nor a lookahead: the word must stand between non-word characters
#    and must not be followed by * : _ (gender star, colon, underscore).
gender_re='(^|[^A-Za-z0-9_])((Patient|Proband|Athlet|Autor|Therapeut|Physiotherapeut|Student|Klient)(en)?|(Teilnehmer|Sportler|Radsportler|Läufer|Spieler|Trainer|Leser|Betreuer|Mitarbeiter)(n|s)?|Arzt|Ärzte|Ärzten)([^A-Za-z0-9_*:]|$)'
gender_hits=$(grep -nE "$gender_re" chapters/*.tex frontmatter/abstract-de.tex appendix/*.tex 2>/dev/null \
  | grep -vE '^[^:]+:[0-9]+:[[:space:]]*%' || true)
if [[ -z "$gender_hits" ]]; then
  ok "Gendern: keine häufigen ungegenderten Formen gefunden"
else
  bad "Gendern: $(grep -c . <<<"$gender_hits") Zeile(n) mit möglicherweise ungegenderten Formen (LF 2.4, sonst „Nicht genügend“):"
  head -n 15 <<<"$gender_hits" | sed 's/^/     /'
fi

# 9. Every table and figure is referred to in the text (Word template comments:
#    "Im Fließtext muss ein Bezug zur Tabelle/Abbildung hergestellt werden").
#    Labels of tables and figures start with tab: or fig:.
src=$(cat chapters/*.tex appendix/*.tex | grep -v '^[[:space:]]*%' || true)
unref=()
while IFS= read -r label; do
  [[ -z "$label" ]] && continue
  grep -qE "\\\\[a-zA-Z]*ref\\{$label\\}" <<<"$src" || unref+=("$label")
done < <(grep -oE '\\label\{(tab|fig):[^}]+' <<<"$src" | sed 's/^\\label{//' | sort -u)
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
  bad "Überschrift direkt gefolgt von einer Unterüberschrift (einleitenden Absatz schreiben): $(paste -sd' ' - <<<"$headings_bad")"
fi

# 10. Font size in tables: 10 pt (Word template comment); a smaller \tablefont is a
#     deviation: information only. LC_ALL=C: awk in a German locale reads 7.5 as text.
small=$(cat chapters/*.tex appendix/*.tex | grep -v '^[[:space:]]*%' | grep -oE '\\tablefont\[[0-9.]+\]' \
  | sed 's/^[^[]*\[//; s/\]$//' | LC_ALL=C awk '$1 < 10' | sort -u | paste -sd' ' - || true)
if [[ -n "$small" ]]; then
  echo "ℹ️  Tabellenschrift kleiner als 10 pt ($small pt): weicht von der Formatvorlage ab (10 pt)"
fi

# 11. Locators in citations (LF 5.4.1: precise statements need the page also for
#     indirect quotations; without printed page numbers a section such as
#     [Abschnitt „Results“]): information only.
cites=$(grep -vh '^[[:space:]]*%' chapters/*.tex | grep -oE '\\[A-Za-z]*cites?\*?(\[[^]]*\]){0,2}\{' || true)
cites_total=$(grep -c . <<<"$cites" || true)
cites_page=$(grep -cE '[]][{]$|[]][[][^]]*[]][{]$' <<<"$cites" || true)
echo "ℹ️  Zitate mit Fundstelle (Seite oder Abschnitt): $cites_page von $cites_total (bei genauen Aussagen angeben, LF 5.4.1; nur gedruckte Seitenzahlen)"

# 12. AI documentation in the appendix (LF 2.2): information only
prompts=$(cat appendix/*.tex | grep -c '^[[:space:]]*\\aiprompt' || true)
echo "ℹ️  KI-Dokumentation: $prompts Beispielprompt(s) im Anhang; je eingesetztem KI-Werkzeug einer (LF 2.2)"

exit $fail
