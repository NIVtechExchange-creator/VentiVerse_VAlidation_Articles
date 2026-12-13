#!/bin/sh
# chapterbib: one bibliography for Parts I-V (main.aux), one per Part VI+ chapter that cites
P="pdflatex -interaction=nonstopmode -halt-on-error main.tex"
$P >/dev/null || exit 1
bibtex main >/dev/null
for a in chapters/ch12 chapters/ch14 chapters/ch16 backmatter/appB backmatter/appClin; do bibtex $a >/dev/null; done
$P >/dev/null && $P >/dev/null || exit 1
grep -c "undefined" main.log
