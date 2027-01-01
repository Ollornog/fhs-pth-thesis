% fhs-pth-thesis.cls
% Bachelor thesis class for the Physiotherapy programme (Studiengang
% Physiotherapie) at Salzburg University of Applied Sciences (FH Salzburg).
%
% UNOFFICIAL. Rebuilds
%   - the official Word template of FH Salzburg ("Formatvorlage", LF 2.6):
%     page layout, paragraph and heading styles, captions, lists, title page;
%   - the "Leitfaden zur Erstellung von Bachelorarbeiten, Studiengang
%     Physiotherapie", version 5.0 of 31 August 2026 (cited as "LF"):
%     order of parts, page numbering, content requirements;
%   - the "Prüfungsordnung 6.4" of 1 July 2026 (cited as "PO"):
%     wording of the statutory declaration.
% Values marked "Word" are taken from the styles of the Word template.
%
% Engine: LuaLaTeX. Bibliography: biblatex-apa + biber.
% License: MIT, see LICENSE.

\NeedsTeXFormat{LaTeX2e}[2024/06/01]
\ProvidesClass{fhs-pth-thesis}[2026/12/08 v1.2.0 Bachelor thesis, Physiotherapy, FH Salzburg (unofficial)]

\RequirePackage{iftex}
% LuaLaTeX is required. A clear message instead of the bare "Emergency stop" of
% \RequireLuaTeX, because the usual cause is the compiler setting on Overleaf.
\ifluatex\else
  \ClassError{fhs-pth-thesis}{%
    Compiler must be LuaLaTeX. Overleaf: Menu > Compiler > LuaLaTeX.\MessageBreak
    Der Compiler muss LuaLaTeX sein. Overleaf: Menu > Compiler > LuaLaTeX}{%
    The template uses fontspec and LuaTeX features (word count, fonts).}%
  \expandafter\stop
\fi

% ---------------------------------------------------------------- options --
% literature (default, LF 3.2) or empirical (exception, LF 3.2); read by
% scripts/check-thesis.sh for the minimum number of sources.
\DeclareOption{literature}{}
\DeclareOption{empirical}{}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{scrreprt}}
\ProcessOptions\relax

\LoadClass[
  fontsize=11pt,
  oneside,                 % printed one-sided (LF 3.2.8)
  parskip=false,
  numbers=noendperiod,     % Word: "1", "3.1", "3.3.1"
  chapterprefix=false,
  headings=normal,
  listof=totoc,
  bibliography=totoc,
  toc=chapterentrywithdots,
]{scrreprt}

% --------------------------------------------------------------- packages --
\RequirePackage{fontspec}
\RequirePackage[english,main=naustrian]{babel}
\RequirePackage[autostyle=true]{csquotes}
\RequirePackage{geometry}
\RequirePackage{xcolor}
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage{longtable}
\RequirePackage{multirow}
\RequirePackage{afterpage}
\RequirePackage{tikz}  % PRISMA flow diagram (appendix/d-prisma-flow.tex)
\usetikzlibrary{positioning,fit,arrows.meta,calc}
\RequirePackage{float}
\RequirePackage{needspace}
\RequirePackage{enumitem}
\RequirePackage{caption}
\RequirePackage{microtype}
\RequirePackage[ngerman]{selnolig}
\RequirePackage{scrlayer-scrpage}
\RequirePackage{acro}
\RequirePackage[backend=biber,style=apa]{biblatex}
\RequirePackage{newunicodechar}
\RequirePackage{hyperref}

% ----------------------------------------------------------------- Layout --

% Font: Arial (Word: all styles). Arial is used if installed, otherwise the
% metrically identical Arimo shipped with TeX Live (same line breaks).
\IfFontExistsTF{Arial}{%
  \setmainfont{Arial}%
  \setsansfont{Arial}%
}{%
  \setmainfont{Arimo}[Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold,
    ItalicFont=*-Italic, BoldItalicFont=*-BoldItalic]%
  \setsansfont{Arimo}[Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold,
    ItalicFont=*-Italic, BoldItalicFont=*-BoldItalic]%
}
% Characters missing in Arial/Arimo that reference managers such as Zotero
% often export: map them to available glyphs. Any other missing glyph is
% reported as "Missing character" (checked by scripts/check-thesis.sh).
\newunicodechar{^^^^2010}{-}% hyphen
\newunicodechar{^^^^2011}{\mbox{-}}% non-breaking hyphen
\newunicodechar{^^^^2009}{\,}% thin space
\newunicodechar{^^^^202f}{\,}% narrow no-break space
\tracinglostchars=2

% Font size with an exact line pitch, independent of \linespread.
% Word "single" = 1.15 x size (Arial), "1.5 lines" = 1.725 x size.
\newcommand*\fhs@font[2]{\linespread{1}\fontsize{#1}{#2}\selectfont}

% Body text (Word "Fließtext"): 11 pt, 1.5 lines (18.95 pt), justified,
% no space between paragraphs, no first-line indent.
\linespread{1.3934}% 13.6 pt x 1.3934 = 18.95 pt
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt plus 1pt}
% No single first or last line of a paragraph at a page break (PO 2026-11-30).
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000

% Page (Word): A4, left 3 cm, right/top/bottom 2.5 cm, footer 1.25 cm.
\geometry{
  a4paper,
  left=3cm, right=2.5cm, top=2.5cm, bottom=2.5cm,
  headheight=19pt, headsep=0.4cm, footskip=30pt,
}
\setlength{\footheight}{19pt}

% Page styles (Word): no header; page number 10 pt right in the footer;
% front matter without visible page number (counted Roman from I, LF 5.1);
% appendix: bold "A" left, page number right.
\pagestyle{scrheadings}
\clearpairofpagestyles
\rofoot*{\pagemark}
\setkomafont{pageheadfoot}{\fhs@nocounthere\fhs@font{10}{11.5}}
\setkomafont{pagenumber}{}
\newpairofpagestyles{fhsappendix}{%
  \clearpairofpagestyles
  \lofoot*{\textbf{A}}%
  \rofoot*{\pagemark}%
}

% Headings (Word "Überschrift 1-4"): single line spacing, 12 pt after;
% level 1: 14 pt bold; level 2: 14 pt; levels 3 and 4: 10 pt.
% Number in a fixed box with hanging indent (Word: 0.76/1.02/1.27/1.52 cm).
% Chapters do not start a new page (Word: no page break).
\setkomafont{disposition}{\normalfont}
\renewcommand*{\chapterformat}{\makebox[0.76cm][l]{\thechapter}}
\renewcommand*{\sectionformat}{\makebox[1.02cm][l]{\thesection}}
\renewcommand*{\subsectionformat}{\makebox[1.27cm][l]{\thesubsection}}
\renewcommand*{\subsubsectionformat}{\makebox[1.52cm][l]{\thesubsubsection}}
\RedeclareSectionCommand[
  style=section, level=0, indent=0pt,
  beforeskip=19pt, afterskip=6.3pt,
  font=\fhs@nocounthere\fhs@font{14}{16.1}\bfseries,
  tocindent=0pt, tocnumwidth=0.71cm,
]{chapter}
\RedeclareSectionCommand[
  beforeskip=19pt, afterskip=6.3pt,
  font=\fhs@nocounthere\fhs@font{14}{16.1},
  tocindent=0.35cm, tocnumwidth=1.06cm,
]{section}
\RedeclareSectionCommand[
  beforeskip=19pt, afterskip=6.3pt,
  font=\fhs@nocounthere\fhs@font{10}{11.5},
  tocindent=0.71cm, tocnumwidth=1.41cm,
]{subsection}
\RedeclareSectionCommand[
  beforeskip=19pt, afterskip=6.3pt,
  font=\fhs@nocounthere\fhs@font{10}{11.5},
]{subsubsection}
% Table of contents max. 3 levels (LF 5.1); text max. 4 levels (LF 5.3.1)
\setcounter{tocdepth}{\subsectiontocdepth}
\setcounter{secnumdepth}{\subsubsectionnumdepth}

% Table of contents (Word "Verzeichnis 1-3"): 10 pt, single, 6 pt between
% entries, dot leaders on all levels, no bold.
\DeclareTOCStyleEntries[
  beforeskip=6pt,
  entryformat=\normalfont,
  pagenumberformat=\normalfont,
  linefill=\TOCLineLeaderFill,
]{tocline}{chapter,section,subsection}
\AfterTOCHead[toc]{\fhs@font{10}{11.5}}

% Lists of figures and tables (Word "Abbildungsverzeichnis"): 10 pt,
% 1.5 lines, 6 pt between entries, "Abbildung 1: Title ........ 4".
% The list entry number is "Abbildung 1:" (caption listformat); its box is
% as wide as "Abbildung <highest number>: ".
\DeclareCaptionListFormat{fhsfigure}{\figurename~#2:}
\DeclareCaptionListFormat{fhstable}{\tablename~#2:}
\captionsetup[figure]{listformat=fhsfigure}
\captionsetup[table]{listformat=fhstable}
% Word dot leaders: dots without gaps
\renewcommand*\@dotsep{0.3}
\AtBeginDocument{%
  \sbox\z@{\fhs@font{10}{17.25}\figurename~\fhs@totalfigures:\ }%
  \DeclareTOCStyleEntry[beforeskip=6pt, indent=0pt, numwidth=\the\wd\z@,
    linefill=\TOCLineLeaderFill]{tocline}{figure}%
  \sbox\z@{\fhs@font{10}{17.25}\tablename~\fhs@totaltables:\ }%
  \DeclareTOCStyleEntry[beforeskip=6pt, indent=0pt, numwidth=\the\wd\z@,
    linefill=\TOCLineLeaderFill]{tocline}{table}%
}
% Entries of several lines are never split across pages (PO 2026-11-30).
\AfterTOCHead[lof]{\fhs@font{10}{17.25}\interlinepenalty=10000\relax\let\ac\acs\let\acp\acsp}
\AfterTOCHead[lot]{\fhs@font{10}{17.25}\interlinepenalty=10000\relax\let\ac\acs\let\acp\acsp}

% Lists
\setlist{itemsep=0pt, parsep=0pt, topsep=0pt, partopsep=0pt}
\setlist[itemize]{label=\textbullet, leftmargin=0.63cm}
\setlist[enumerate]{leftmargin=0.63cm}

% Figures and tables: numbered through the whole thesis (LF 5.2.3).
% Word "Beschriftung": 10 pt, single, left, "Abbildung 1: Text";
% table caption above the table, figure caption below the figure.
% Table contents: 10 pt, 1.5 lines.
% Placement: exactly here, between two paragraphs (Word template comments:
% "Bevor Tabellen/Abbildungen eingefügt werden, einen Absatz im Fließtext
% setzen ... Nach Tabellen/Abbildungen einen Absatz setzen"). A float with
% [htbp] can end up at the top of the page above the end of a paragraph.
% Price: a tall figure may leave space at the bottom of the page. An explicit
% placement such as [htbp] still lets a float move.
\floatplacement{figure}{H}
\floatplacement{table}{H}
\counterwithout{figure}{chapter}
\counterwithout{table}{chapter}
\DeclareCaptionFont{fhs}{\fhs@nocounthere\fhs@font{10}{11.5}}
\captionsetup{font=fhs, labelsep=colon, justification=raggedright,
  singlelinecheck=false, skip=6pt}
\captionsetup[figure]{position=below}
\captionsetup[table]{position=above}
\newif\iffhs@tablefont
% In tables and figures \ac prints the short form; explain it in \tablenote
% (acro switches off the first-use logic inside floats anyway).
\AddToHook{begindocument}{\g@addto@macro\@floatboxreset{\let\ac\acs\let\acp\acsp}}

% Word template comments: tables and figures centred on the page, font in
% tables 10 pt. LaTeX resets the font at the start of every float
% (\@floatboxreset), so the table font is set there, after the reset.
\def\fhs@tabletype{table}
\g@addto@macro\@floatboxreset{%
  \centering
  \ifx\@captype\fhs@tabletype\fhs@font{10}{17.25}\fi}
\AddToHook{env/longtable/begin}{\iffhs@tablefont\else\fhs@font{10}{17.25}\fi}

% Column type L{<width>}: fixed width, left-aligned, line breaks without
% stretched spaces (narrow table cells look odd when justified).
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}

% Compact tables: \tablefont[<size>] sets single line spacing and a column gap
% of 3 pt; default 10 pt as required by the Word template ("Schriftgröße in
% Tabellen: 10 Punkte"). A smaller size deviates from the template and is
% reported by scripts/check-thesis.sh.
\NewDocumentCommand\tablefont{O{10}}{%
  \fhs@font{#1}{\fpeval{1.15*#1}pt}\setlength{\tabcolsep}{3pt}%
  \fhs@tablefonttrue}

% Research question in the introduction: indented, upright, in quotation
% marks, body text size (Word thesis practice).
\NewDocumentCommand\researchquestion{m}{%
  \par\addvspace{12pt}%
  \noindent\hspace*{1.27cm}%
  \parbox{\dimexpr\linewidth-2.54cm\relax}{\enquote{#1}}\par
  \addvspace{12pt}}

% Space between table rows, so that rows with several lines stay apart:
% \tablerowsep after a row (booktabs \addlinespace, 3 pt). Neither the guideline
% nor the Word template regulate this; it is a readability aid.
\newcommand*\tablerowsep{\addlinespace[3pt]}

% Table split across pages at a boundary in the content: the second part is a
% new table float with \continuedcaption{<same title>}: same number, title with
% "(Fortsetzung)", no second entry in the list of tables. Put \tablenote only
% below the last part.
\NewDocumentCommand\continuedcaption{m}{\ContinuedFloat\caption[]{#1 (Fortsetzung)}}

% Before-after values that line up in a table column (at least 4.1 cm at 10 pt):
% \prepost{412}{516}{s}[+25] gives "412 → 516 s (+25 %)", numbers right-aligned.
\NewDocumentCommand\prepost{m m m o}{%
  \makebox[0.78cm][r]{#1}\,\textrightarrow\,\makebox[0.78cm][r]{#2}\,%
  \makebox[0.42cm][l]{#3}\IfValueT{#4}{\makebox[1.55cm][r]{(#4\,\%)}}}

% Note below a table, 9 pt: \tablenote{Text} prints "Anmerkung. Text".
\NewDocumentCommand\tablenote{+m}{%
  \par\vspace{4pt}%
  {\fhs@nocounthere\fhs@font{9}{10.35}\raggedright\textit{Anmerkung.}\ #1\par}}

% Footer on landscape pages: classic page style, because the scrlayer
% footer keeps the portrait position.
\newif\iffhs@inappendix
\def\ps@fhslandscape{%
  \let\@oddhead\@empty\let\@evenhead\@empty
  \def\@oddfoot{\fhs@nocounthere\fhs@font{10}{11.5}%
    \iffhs@inappendix\textbf{A}\fi\hfill\thepage}%
  \let\@evenfoot\@oddfoot}
% longtable: centred on the page (Word comment), caption as wide as the text
\AddToHook{env/longtable/begin}{%
  \setlength{\LTcapwidth}{\linewidth}\setlength{\LTleft}{\fill}%
  \setlength{\LTright}{\fill}}

% Landscape pages for wide tables (Word: landscape section, margins
% 2.5 cm, bottom 3 cm, page number at the bottom of the landscape page).
% Usage: \begin{landscapepage} ... \end{landscapepage}; the content may
% span several pages (e.g. a longtable).
\NewDocumentEnvironment{landscapepage}{}{%
  \clearpage
  \begingroup
  \fhs@nocounthere
  \setlength{\paperwidth}{297mm}\setlength{\paperheight}{210mm}%
  \pagewidth=\paperwidth \pageheight=\paperheight
  % geometry cannot change the paper size, so the text area is set here
  \setlength{\textwidth}{\dimexpr\paperwidth-5cm\relax}%
  \setlength{\textheight}{\dimexpr\paperheight-5.5cm\relax}%
  \setlength{\oddsidemargin}{\dimexpr2.5cm-1in\relax}%
  \setlength{\evensidemargin}{\oddsidemargin}%
  \setlength{\topmargin}{\dimexpr2.5cm-1in-\headheight-\headsep\relax}%
  \hsize=\textwidth \linewidth=\textwidth \columnwidth=\textwidth
  \global\@colht=\textheight \global\@colroom=\textheight
  \global\vsize=\textheight
  \pagestyle{fhslandscape}%
}{%
  \clearpage
  \endgroup
  \restoregeometry
  \global\@colht=\textheight \global\@colroom=\textheight
  \global\vsize=\textheight
  \iffhs@inappendix\pagestyle{fhsappendix}\else\pagestyle{scrheadings}\fi
}

% landscapepage*: the same, but deferred with \afterpage: the running text
% fills the current page first and the landscape pages follow it. Without
% the star the text stops at the environment (\clearpage), which can leave
% an almost empty portrait page before the landscape pages.
\NewDocumentEnvironment{landscapepage*}{+b}{%
  \afterpage{\begin{landscapepage}#1\end{landscapepage}}}{}

% Quotations (Word "Direkte Zitate"):
%   short (< 40 words): \shortquote{Text} -> „Text“ in italics;
%   long (> 40 words): \begin{longquote}[Kurzbeleg] ... \end{longquote}
%   10 pt italic, single, indented 1.5 cm, 12 pt before and after,
%   citation upright.
\NewDocumentCommand\shortquote{m}{\enquote{\textit{#1}}}
\NewDocumentEnvironment{longquote}{o}{%
  \par\addvspace{12pt}%
  \begingroup
  \leftskip=1.5cm\relax
  \fhs@font{10}{11.5}\itshape\noindent\ignorespaces
}{%
  \IfValueT{#1}{\ {\upshape #1}}\par
  \endgroup
  \addvspace{12pt}%
}

% Footnotes: 10 pt (Word "Fußnotentext")
\setkomafont{footnote}{\fhs@font{10}{11.5}}

% Citation style: APA, current version (LF 5.4.1), Austrian German.
% Disambiguation such as "Racinais, Alonso, et al., 2015" is automatic.
\DeclareLanguageMapping{naustrian}{naustrian-apa}
% Bibliography (Word "Literaturverzeichnis"): 10 pt, single, ragged right,
% one blank line between entries; hanging indent 0.5 cm (comment in the
% Word template: "Absatz hängend mit einem Einzug von 0,5 cm").
% An entry is never split across pages (PO 2026-11-30).
\AtBeginBibliography{\fhs@font{10}{11.5}\raggedright\interlinepenalty=10000\relax}
\setlength{\bibitemsep}{11.5pt}
\setlength{\bibhang}{0.5cm}
\setcounter{biburlnumpenalty}{9000}
\setcounter{biburlucpenalty}{9000}
\setcounter{biburllcpenalty}{9000}

% List of abbreviations (Word: "BA: Bachelor", body text style)
\ExplSyntaxOn
\NewAcroTemplate[list]{fhscolon}
  {
    \acroheading
    \acropreamble
    \par
    \interlinepenalty = 10000 \relax
    \acronymsmapF
      {
        \noindent \acrowrite{short} : \nobreakspace \acrowrite{list} \par
      }
      { \AcroRerun }
  }
\ExplSyntaxOff
\acsetup{
  make-links=true,
  list/template=fhscolon,
  list/heading=addchap,
  list/name=Abkürzungsverzeichnis,
  % The list shows every abbreviation declared in abbreviations.tex: acro does not
  % record uses inside tables and figures (floats may move), so "used only" would
  % drop abbreviations that occur only in tables.
  list/display=all,
  list/sort=true,          % alphabetical (Word template comment)
}

\hypersetup{hidelinks, pdfdisplaydoctitle=true, hypertexnames=false}

% --------------------------------------------------------------- metadata --
\newcommand*\fhs@title{Titel der Arbeit}
\newcommand*\fhs@kind{Bachelorarbeit}
\newcommand*\fhs@author{Vorname Nachname}
\newcommand*\fhs@studentid{}
\newcommand*\fhs@supervisor{}
\newcommand*\fhs@programme{Studiengang Physiotherapie}
\newcommand*\fhs@place{Salzburg}
\newcommand*\fhs@date{\two@digits{\day}.\two@digits{\month}.\the\year}
\newcommand*\fhs@signature{}
\newcommand*\fhs@titleheader{}
\newcommand*\fhs@titlefooter{}

\renewcommand*\title[1]{\renewcommand*\fhs@title{#1}}
\renewcommand*\author[1]{\renewcommand*\fhs@author{#1}}
\newcommand*\thesiskind[1]{\renewcommand*\fhs@kind{#1}}
\newcommand*\studentid[1]{\renewcommand*\fhs@studentid{#1}}
\newcommand*\supervisor[1]{\renewcommand*\fhs@supervisor{#1}}
\newcommand*\programme[1]{\renewcommand*\fhs@programme{#1}}
\newcommand*\place[1]{\renewcommand*\fhs@place{#1}}
\renewcommand*\date[1]{\renewcommand*\fhs@date{#1}}
% Title page graphics of the Word template (FH logo banner at the top,
% claim at the bottom). Not distributed with this template; extract them
% from the Word template and set the paths here.
% Optional image of the signature on the statutory declaration (for the PDF
% upload); the printed copies are signed by hand (PO § 24 (8)).
\newcommand*\signature[1]{\renewcommand*\fhs@signature{#1}}
\newcommand*\titleheader[1]{\renewcommand*\fhs@titleheader{#1}}
\newcommand*\titlefooter[1]{\renewcommand*\fhs@titlefooter{#1}}

\AtBeginDocument{%
  \hypersetup{pdftitle={\fhs@title}, pdfauthor={\fhs@author}}%
}

% ------------------------------------------------------------ title page --
% Positions measured from the Word template (distance from the top edge to
% the first baseline). Title: 16 pt bold italic, centred, 1.5 lines.
% Kind of thesis: 14 pt bold, capitals, letter-spaced, centred.
% Details: 10 pt, 1.5 lines, left. Page counted as I (LF 5.1).
\AtBeginDocument{\pagenumbering{Roman}\pagestyle{empty}}

\newcommand\maketitlepage{%
  \clearpage
  \thispagestyle{empty}%
  \AddToHookNext{shipout/background}{%
    \setlength{\unitlength}{1pt}%
    \ifx\fhs@titleheader\@empty\else
      \put(2.98,0){\raisebox{-\height}{%
        \includegraphics[width=20.79cm]{\fhs@titleheader}}}%
    \fi
    \ifx\fhs@titlefooter\@empty\else
      \put(0.99,-751.0){\raisebox{-\height}{%
        \includegraphics[width=20.98cm]{\fhs@titlefooter}}}%
    \fi
    \put(85.04,-279.5){\parbox[t]{\textwidth}{%
      \fhs@font{16}{27.6}\bfseries\itshape\centering
      \addfontfeature{LetterSpace=1.6}\fhs@title\par}}%
    \put(85.04,-432.5){\parbox[t]{\textwidth}{%
      \fhs@font{14}{16.1}\bfseries\centering
      \addfontfeature{LetterSpace=7}\MakeUppercase{\fhs@kind}\par}}%
    \put(85.04,-642.4){\parbox[t]{\textwidth}{%
      \fhs@font{10}{17.25}\raggedright
      Studierende*r: \fhs@author
        \ifx\fhs@studentid\@empty\else, \fhs@studentid\fi\par
      \ifx\fhs@supervisor\@empty\else Betreuer*in: \fhs@supervisor\par\fi
      \fhs@programme\par
      \vspace{17.25pt}%
      \fhs@place, am \fhs@date\par}}%
  }%
  \null
  \clearpage
}

% Headings of the front matter (Word "Überschrift - nicht im
% Inhaltsverzeichnis"): like level 1, unnumbered, each on a new page.
\newcommand\fhs@frontheading[1]{%
  \clearpage
  \addchap*{#1}%
}

% ------------------------------------------------- statutory declaration --
% Wording: PO 6.4, glossary "Eidesstattliche Erklärung"; handwritten
% signature required (PO § 24 (8)). Layout: "Datum" and "Unterschrift" (at
% 9.84 cm) as in the Word template, without dotted lines (PO 2026-11-30);
% dated with the title page date.
\newcommand\makedeclaration{%
  \fhs@frontheading{Eidesstattliche Erklärung}%
  Hiermit erkläre ich an Eides statt, dass ich die vorliegende Bachelorarbeit
  selbstständig und unter Einhaltung der Grundsätze wissenschaftlichen Arbeitens
  nach bestem Wissen und Gewissen verfasst habe.\par
  Alle Stellen, die wörtlich oder sinngemäß aus veröffentlichten oder
  unveröffentlichten Quellen sowie aus durch künstliche Intelligenz generierten
  Inhalten übernommen wurden, sind als solche ordnungsgemäß gekennzeichnet,
  zitiert und vollständig nachgewiesen. Es wurden keine anderen als die
  angegebenen Quellen und Hilfsmittel verwendet.\par
  \vspace{\baselineskip}%
  Ich versichere ferner, dass diese Arbeit weder im In- noch im Ausland in
  gleicher oder ähnlicher Form als Prüfungsarbeit oder zur Veröffentlichung
  eingereicht wurde und dass die vorliegende Fassung mit der den
  Gutachter*innen übermittelten Version übereinstimmt.\par
  \vspace{2\baselineskip}\vspace{6pt}%
  % The declaration is dated with the date of the title page (same source).
  {\fhs@font{11}{12.65}\noindent
    \makebox[9.84cm][l]{\fhs@date}%
    \ifx\fhs@signature\@empty\else
      \includegraphics[height=1.5cm, width=5cm, keepaspectratio]{\fhs@signature}%
    \fi\par
    \vspace{6pt}\noindent
    \makebox[9.84cm][l]{Datum}Unterschrift\par}%
}

% ---------------------------------------------------------- abstract pages --
% Zusammenfassung and Abstract, one page each (LF 5.1): research question,
% motivation/aim, method, results, conclusion, keywords. A warning is issued
% if one does not fit on one page.
\newsavebox\fhs@abstractbox
\NewDocumentEnvironment{abstractpage}{m m +b}{%
  \begingroup
  \Ifstr{#1}{english}{%
    \def\fhs@abstractname{Abstract}\def\fhs@keywordsname{Keywords}%
    \selectlanguage{english}%
  }{%
    \def\fhs@abstractname{Zusammenfassung}\def\fhs@keywordsname{Schlüsselwörter}%
  }%
  \fhs@frontheading{\fhs@abstractname}%
  \sbox\fhs@abstractbox{\parbox[t]{\textwidth}{#3\par
    \vspace{\baselineskip}\fhs@keywordsname: #2\par}}%
  \ifdim\dimexpr\ht\fhs@abstractbox+\dp\fhs@abstractbox\relax
      >\dimexpr\textheight-2cm\relax
    \ClassWarningNoLine{fhs-pth-thesis}{%
      The \fhs@abstractname\space is longer than one page (LF 5.1)}%
  \fi
  #3\par
  \vspace{\baselineskip}%
  \fhs@keywordsname: #2\par
  \endgroup
}{}

% Optional acknowledgements page (Word template: "Danksagung")
\NewDocumentEnvironment{acknowledgements}{}{\fhs@frontheading{Danksagung}}{}

% The table of contents starts on a new page.
\AddToHook{cmd/tableofcontents/before}{\clearpage}

% Word count of the running text (LF 3.2.6: 7,000-9,000 words), counted
% while typesetting, like Word counts the finished text: every paragraph of
% the main text (introduction to conclusion) including citations and
% abbreviations; not counted: headings, tables, figures, captions, table
% notes, landscape pages, page header and footer. Result in the .aux file (\fhs@wordcount) and the
% log, read by scripts/check-thesis.sh.
\newattribute\fhs@nocount
\newcommand*\fhs@nocounthere{\setattribute\fhs@nocount{1}}
\newcommand*\fhs@wordcount[1]{}
\directlua{
  fhs = fhs or {}
  fhs.counting = false
  fhs.words = 0
  local attr = luatexbase.attributes['fhs@nocount']
  local GLYPH = node.id('glyph')
  local GLUE = node.id('glue')
  luatexbase.add_to_callback('pre_linebreak_filter', function(head)
    if not fhs.counting then return true end
    local inword = false
    for n in node.traverse(head) do
      if n.id == GLYPH then
        if not inword and node.has_attribute(n, attr) == nil then
          fhs.words = fhs.words + 1
          inword = true
        end
      elseif n.id == GLUE then
        inword = false
      end
    end
    return true
  end, 'fhs.wordcount')
}
\AtEndDocument{%
  \immediate\write\@auxout{\string\fhs@wordcount{\directlua{tex.sprint(fhs.words)}}}%
  \typeout{fhs-pth-thesis: \directlua{tex.sprint(fhs.words)} words of running text}}
\AddToHook{env/table/begin}{\fhs@nocounthere}
\AddToHook{env/figure/begin}{\fhs@nocounthere}
\AddToHook{env/longtable/begin}{\fhs@nocounthere}

% ------------------------------------------------------------ main matter --
% Introduction starts with Arabic page 1 (LF 5.1); page numbers visible.
\providecommand\mainmatter{}
\renewcommand\mainmatter{%
  \clearpage
  \pagestyle{scrheadings}%
  \pagenumbering{arabic}%
  \directlua{fhs.counting = true}%
}

% -------------------------------------------------------------- back matter --
% Lists of figures and tables only if present, kept together; list of
% abbreviations and bibliography each on a new page; Arabic numbering
% continues (LF 5.1, Word template, PO 2026-11-30).
\newcommand*\fhs@totalfigures{0}
\newcommand*\fhs@totaltables{0}
\AtEndDocument{%
  \immediate\write\@auxout{%
    \string\gdef\string\fhs@totalfigures{\the\value{figure}}^^J%
    \string\gdef\string\fhs@totaltables{\the\value{table}}}%
}
% A list that fits on one page is never split: if it does not fit on the rest
% of the page, it moves to the next page as a whole (PO 2026-11-30). A longer
% list starts on a new page.
\newsavebox\fhs@listbox
\newcommand\fhs@keeptogether[1]{%
  \par
  \setbox\fhs@listbox\vbox{#1}%
  \ifdim\dimexpr\ht\fhs@listbox+\dp\fhs@listbox\relax<\textheight
    \Needspace*{\dimexpr\ht\fhs@listbox+\dp\fhs@listbox\relax}%
  \else
    \clearpage
  \fi
  \unvbox\fhs@listbox\par}
\providecommand\backmatter{}
\renewcommand\backmatter{%
  \clearpage
  \directlua{fhs.counting = false}%
  \ifnum\fhs@totalfigures>0 \fhs@keeptogether{\listoffigures}\fi
  \ifnum\fhs@totaltables>0 \fhs@keeptogether{\listoftables}\fi
  % The list of abbreviations always starts on a new page (PO 2026-11-30).
  \clearpage
  \printacronyms
  \clearpage
  \printbibliography[heading=bibintoc, title={Literaturverzeichnis}]%
}

% ----------------------------------------------------------------- appendix --
% Own page numbering starting at 1 (LF 4.2.7, 5.1); footer "A" and page
% number (Word template). Sections in the appendix are unnumbered but
% listed in the table of contents; refer to them with \nameref.
\let\fhs@appendix\appendix
\renewcommand\appendix{%
  \clearpage
  \pagestyle{fhsappendix}\fhs@inappendixtrue
  \pagenumbering{arabic}%
  \fhs@appendix
  \addchap{Anhang}%
  \setcounter{secnumdepth}{\chapternumdepth}%
}

% AI documentation (LF 2.2): one example prompt per AI tool with date,
% name of the AI, web link, prompt and result.
\NewDocumentCommand\aiprompt{m m m +m +m}{%
  \par\addvspace{6pt}%
  \begin{description}[style=nextline, leftmargin=2.5cm, labelwidth=2.3cm,
      font=\normalfont\bfseries, itemsep=2pt]
    \item[Datum] #1
    \item[Name der KI] #2
    \item[Weblink] \url{#3}
    \item[Prompt] #4
    \item[Ergebnis] #5
  \end{description}%
  \par\addvspace{6pt}%
}

\endinput
