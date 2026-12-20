#!/bin/sh
# Compile one chapter on its own and report what the log says.
#   usage: build/try_chapter.sh NN
set -u
N="$1"
PREV=$(expr "$N" - 1)
cd "$(dirname "$0")/../source" || exit 1
cat > "_try_$N.tex" <<EOF
\documentclass[10pt,twoside,openany]{book}
\input{preamble.tex}
\begin{document}
\mainmatter
\setcounter{chapter}{$PREV}
\input{chapters/ch$N}
\backmatter
\input{solutions/ch$N}
\end{document}
EOF
for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error "_try_$N.tex" > "_try_$N.stdout" 2>&1
done
echo "xelatex exit: $?"
echo "--- error lines ---"
grep -n '^!' "_try_$N.log" | head -20
echo "--- overfull ---"
grep -n 'Overfull' "_try_$N.log" | head -20
echo "--- undefined / warnings ---"
grep -n 'Undefined control\|LaTeX Warning\|Missing character' "_try_$N.log" | head -20
echo "--- warning count ---"
grep -c 'Warning' "_try_$N.log"
echo "--- output ---"
ls -l "_try_$N.pdf" 2>/dev/null
