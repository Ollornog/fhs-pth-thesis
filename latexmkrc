# Build with: latexmk            -> thesis.pdf and abstract.pdf
$pdf_mode = 4;                   # LuaLaTeX
@default_files = ('thesis.tex', 'abstract.tex');
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
# In a clone of the repository the output goes to build/. Elsewhere (the release ZIP, Overleaf)
# it stays next to thesis.tex: Overleaf's preview breaks with an output directory.
$out_dir = 'build' if -e '.git';
