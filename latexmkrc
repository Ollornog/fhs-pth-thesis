# Build with: latexmk            -> build/thesis.pdf and build/abstract.pdf
$pdf_mode = 4;                   # LuaLaTeX
$out_dir = 'build';
@default_files = ('thesis.tex', 'abstract.tex');
$lualatex = 'lualatex -interaction=nonstopmode -halt-on-error -file-line-error %O %S';
