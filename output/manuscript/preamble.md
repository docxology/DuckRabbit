# LaTeX Preamble

This file contains LaTeX packages and commands that are automatically injected into the document compilation process.

The [publication guide](https://github.com/docxology/DuckRabbit/blob/main/docs/publication.md#render-with-the-pinned-template)
records the render command used with this preamble.

```latex
% Core mathematics
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{amsthm}
\newtheorem{remark}{Remark}
\newtheorem{example}{Example}
\newtheorem{theorem}{Theorem}

% Document layout
\usepackage{geometry}
\geometry{margin=0.6in}
\usepackage{float}
\usepackage{graphicx}

% Tables
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}

% Give long machine identifiers break points without changing their characters.
% Template also copies these single-line macros to the archive slide header.
\newcommand{\DuckRange}[3]{\DuckChar=#1\relax\loop\XeTeXcharclass\DuckChar=#3\relax\ifnum\DuckChar<#2\relax\advance\DuckChar by 1\relax\repeat}
\newcommand{\DuckClasses}{\DuckRange{65}{90}{\DuckLetter}\DuckRange{97}{122}{\DuckLetter}\DuckRange{48}{57}{\DuckDigit}\XeTeXcharclass46=\DuckDot}
\newcommand{\DuckBetween}[2]{\XeTeXinterchartoks #1 #2={\allowbreak}}
\newcommand{\DuckBoundaries}{\DuckBetween{\DuckDot}{\DuckLetter}\DuckBetween{\DuckDigit}{\DuckLetter}\DuckBetween{\DuckLetter}{\DuckDigit}\XeTeXinterchartokenstate=1\relax}
\newcommand{\DuckTableText}{\DuckClasses\DuckBoundaries\let\DuckUnderscore\_\renewcommand{\_}{\DuckUnderscore\ifmmode\else\allowbreak\fi}}
\newcommand{\DuckRabbitTables}{\ifdefined\XeTeXinterchartoks\ifdefined\DuckLetter\else\newXeTeXintercharclass\DuckLetter\newXeTeXintercharclass\DuckDigit\newXeTeXintercharclass\DuckDot\newcount\DuckChar\AddToHook{env/longtable/begin}{\DuckTableText}\fi\fi}
\AtBeginDocument{\DuckRabbitTables\setlength{\emergencystretch}{12em}}

% Code listings
\usepackage{listings}

% Typography and formatting
\usepackage{microtype}
\usepackage{xcolor}

% Cross-references and citations
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=[rgb]{0.10,0.25,0.55},
    citecolor=[rgb]{0.10,0.25,0.55},
    urlcolor=[rgb]{0.10,0.35,0.65}
}
\usepackage[capitalise,noabbrev]{cleveref}
\usepackage{natbib}

% Prefer the intended typeface when installed. Use a Unicode fallback otherwise.
\IfFontExistsTF{JuliaMono}{%
  \setmonofont{JuliaMono}[Scale=MatchLowercase]%
}{%
  \IfFontExistsTF{DejaVu Sans Mono}{%
    \setmonofont{DejaVu Sans Mono}[Scale=MatchLowercase]%
  }{}%
}

% Math font for unicode-math: Latin Modern Math (TeX Live) has full BMP
% coverage including U+2223 (\mid), U+226A/226B (\ll/\gg), and the Greek/
% blackboard letters used in equations. Without an explicit \setmathfont,
% unicode-math falls back to lmroman text font which lacks several glyphs
% and emits "Missing character" warnings on every \mid in math mode.
\setmathfont{latinmodern-math.otf}
```
