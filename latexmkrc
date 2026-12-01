# Build with: latexmk            -> thesis.pdf and abstract.pdf
$pdf_mode = 4;                   # LuaLaTeX
@default_files = ('thesis.tex', 'abstract.tex');
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
# The template needs LuaLaTeX. If pdfLaTeX is selected (Overleaf's default compiler, "latexmk
# -pdf"), run LuaLaTeX anyway, so that a forgotten compiler setting does not break the build.
$pdflatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
# In a clone of the repository the output goes to build/. Elsewhere (the release ZIP, Overleaf)
# it stays next to thesis.tex: Overleaf's preview breaks with an output directory.
$out_dir = 'build' if -e '.git';
