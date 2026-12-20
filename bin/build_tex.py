#!/usr/bin/env python3
"""build_tex.py -- generate a TeX source from RH_UNIFIED_MANUSCRIPT.md.

The manuscript is read, never written.  Standard library only.

    python3 bin/build_tex.py            # writes build/RH_UNIFIED_MANUSCRIPT.tex
    python3 bin/build_tex.py --check    # compare counts and check any existing TeX
    tectonic build/RH_UNIFIED_MANUSCRIPT.tex

Design rules
  * math ($...$, $$...$$) is passed through byte-for-byte;
  * everything outside math is escaped for TeX;
  * any construct the converter does not handle is a fatal error with the
    manuscript line number (exit status 2) -- nothing is silently dropped;
  * output depends only on the input bytes (no dates, no hashes, no ordering
    by dict/set iteration).
"""
import argparse
import os
import re
import sys
import tempfile
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_SRC = os.path.join(ROOT, "RH_UNIFIED_MANUSCRIPT.md")
DEFAULT_OUT = os.path.join(ROOT, "build", "RH_UNIFIED_MANUSCRIPT.tex")

# --------------------------------------------------------------------------
# diagnostics
# --------------------------------------------------------------------------
ERRORS = []      # fatal: (lineno, message)
WARNINGS = []    # non-fatal: (lineno, message)
MATH_NONASCII = {}   # char -> first line seen (non-ASCII characters inside math)


def err(lineno, msg):
    ERRORS.append((lineno, msg))


def warn(lineno, msg):
    WARNINGS.append((lineno, msg))


# --------------------------------------------------------------------------
# character tables
# --------------------------------------------------------------------------
# Non-ASCII symbols that the text fonts do not carry: mapped to math mode.
SYM = {
    "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "≈": r"\approx", "≡": r"\equiv",
    "≅": r"\cong", "∼": r"\sim", "≃": r"\simeq", "≪": r"\ll", "≫": r"\gg",
    "≲": r"\lesssim", "≳": r"\gtrsim", "≺": r"\prec", "≻": r"\succ",
    "≼": r"\preccurlyeq", "≽": r"\succcurlyeq", "⩽": r"\leqslant",
    "⩾": r"\geqslant", "≜": r"\triangleq", "≔": r"\mathrel{:=}",
    "≢": r"\not\equiv", "≇": r"\ncong", "≮": r"\nless", "≯": r"\ngtr",
    "⇒": r"\Rightarrow", "⇐": r"\Leftarrow", "⇔": r"\Leftrightarrow",
    "→": r"\to", "←": r"\leftarrow", "↔": r"\leftrightarrow",
    "↦": r"\mapsto", "↠": r"\twoheadrightarrow", "↪": r"\hookrightarrow",
    "↑": r"\uparrow", "↓": r"\downarrow", "↕": r"\updownarrow",
    "⟶": r"\longrightarrow", "⟵": r"\longleftarrow",
    "⟷": r"\longleftrightarrow", "⟹": r"\Longrightarrow",
    "⟸": r"\Longleftarrow", "⟺": r"\Longleftrightarrow",
    "⟼": r"\longmapsto", "↛": r"\nrightarrow", "⇏": r"\nRightarrow",
    "⇝": r"\leadsto", "↝": r"\leadsto", "↻": r"\circlearrowright",
    "↺": r"\circlearrowleft", "⇄": r"\rightleftarrows",
    "⇆": r"\leftrightarrows", "⇌": r"\rightleftharpoons",
    "↗": r"\nearrow", "↘": r"\searrow", "↙": r"\swarrow", "↖": r"\nwarrow",
    "⇑": r"\Uparrow", "⇓": r"\Downarrow", "↾": r"\upharpoonright",
    "⊔": r"\sqcup", "⊓": r"\sqcap", "∖": r"\setminus", "∅": r"\varnothing",
    "⌀": r"\varnothing", "∈": r"\in", "∉": r"\notin", "∋": r"\ni",
    "⊂": r"\subset", "⊆": r"\subseteq", "⊃": r"\supset", "⊇": r"\supseteq",
    "⊄": r"\not\subset", "⊊": r"\subsetneq", "⊋": r"\supsetneq",
    "⊈": r"\nsubseteq", "∪": r"\cup", "∩": r"\cap", "⋃": r"\bigcup",
    "⋂": r"\bigcap", "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg",
    "∀": r"\forall", "∃": r"\exists", "∄": r"\nexists", "∞": r"\infty",
    "∑": r"\sum", "∏": r"\prod", "∫": r"\int", "∮": r"\oint",
    "√": r"\surd", "∂": r"\partial", "∇": r"\nabla", "∘": r"\circ",
    "◦": r"\circ", "∙": r"\bullet", "⋅": r"\cdot", "⋆": r"\star",
    "∗": r"\ast", "×": r"\times", "÷": r"\div", "±": r"\pm", "∓": r"\mp",
    "−": r"-", "⊕": r"\oplus", "⊗": r"\otimes", "⊖": r"\ominus",
    "⊙": r"\odot", "⊘": r"\oslash", "⊛": r"\circledast",
    "⊞": r"\boxplus", "⊠": r"\boxtimes", "⊡": r"\boxdot",
    "⊥": r"\perp", "⟂": r"\perp", "⊤": r"\top", "⊢": r"\vdash",
    "⊣": r"\dashv", "⊨": r"\models", "⊬": r"\nvdash", "⊭": r"\nvDash",
    "∥": r"\parallel", "∦": r"\nparallel", "∣": r"\mid", "∤": r"\nmid",
    "∝": r"\propto", "∴": r"\therefore", "∵": r"\because",
    "∎": r"\blacksquare", "□": r"\square", "■": r"\blacksquare",
    "◻": r"\square", "◼": r"\blacksquare", "▢": r"\square",
    "✓": r"\checkmark", "✔": r"\checkmark", "✗": r"\times", "✘": r"\times",
    "★": r"\bigstar", "☆": r"\star", "⌊": r"\lfloor", "⌋": r"\rfloor",
    "⌈": r"\lceil", "⌉": r"\rceil", "⟨": r"\langle", "⟩": r"\rangle",
    "〈": r"\langle", "〉": r"\rangle", "‖": r"\Vert", "ℓ": r"\ell",
    "ℂ": r"\mathbb{C}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}",
    "ℤ": r"\mathbb{Z}", "ℕ": r"\mathbb{N}", "ℙ": r"\mathbb{P}",
    "𝔽": r"\mathbb{F}", "𝔸": r"\mathbb{A}", "ℍ": r"\mathbb{H}",
    "ℵ": r"\aleph", "ℏ": r"\hbar", "ℜ": r"\Re", "ℑ": r"\Im",
    "℘": r"\wp", "∠": r"\angle", "△": r"\triangle", "▽": r"\triangledown",
    "▸": r"\blacktriangleright", "▶": r"\blacktriangleright",
    "▹": r"\triangleright", "▷": r"\triangleright",
    "◂": r"\blacktriangleleft", "◀": r"\blacktriangleleft",
    "◁": r"\triangleleft", "⊲": r"\vartriangleleft",
    "⊳": r"\vartriangleright", "⋯": r"\cdots", "⋮": r"\vdots",
    "⋱": r"\ddots", "♯": r"\sharp", "♭": r"\flat", "♮": r"\natural",
    "′": r"{}^{\prime}", "″": r"{}^{\prime\prime}", "‴": r"{}^{\prime\prime\prime}",
    "½": r"\tfrac{1}{2}", "⅓": r"\tfrac{1}{3}", "⅔": r"\tfrac{2}{3}",
    "¼": r"\tfrac{1}{4}", "¾": r"\tfrac{3}{4}", "⅛": r"\tfrac{1}{8}",
    "∔": r"\dotplus", "≐": r"\doteq", "≍": r"\asymp", "⋈": r"\bowtie",
    "⊎": r"\uplus", "⨁": r"\bigoplus", "⨂": r"\bigotimes",
    "⨆": r"\bigsqcup", "∐": r"\coprod", "⋀": r"\bigwedge", "⋁": r"\bigvee",
    "∡": r"\measuredangle", "⌣": r"\smile", "⌢": r"\frown",
    "◯": r"\bigcirc", "○": r"\circ", "●": r"\bullet", "◇": r"\diamond",
    "◆": r"\blacklozenge", "◊": r"\lozenge", "†": r"\dagger",
    "‡": r"\ddagger", "µ": r"\mu", "∆": r"\Delta", "∊": r"\in",
    "≦": r"\leqq", "≧": r"\geqq", "⊏": r"\sqsubset", "⊐": r"\sqsupset",
    "⊑": r"\sqsubseteq", "⊒": r"\sqsupseteq", "⇀": r"\rightharpoonup",
    "↼": r"\leftharpoonup", "⇁": r"\rightharpoondown",
    "↽": r"\leftharpoondown", "⇢": r"\dashrightarrow",
    "⇠": r"\dashleftarrow", "⤳": r"\leadsto", "↣": r"\rightarrowtail",
    "⇉": r"\rightrightarrows", "⇛": r"\Rrightarrow", "↞": r"\twoheadleftarrow",
    "↩": r"\hookleftarrow", "↤": r"\mathrel{\reflectbox{$\mapsto$}}",
}
_GREEK = {
    "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "varepsilon",
    "ϵ": "epsilon", "ζ": "zeta", "η": "eta", "θ": "theta", "ϑ": "vartheta",
    "ι": "iota", "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu",
    "ξ": "xi", "π": "pi", "ϖ": "varpi", "ρ": "rho", "ϱ": "varrho",
    "σ": "sigma", "ς": "varsigma", "τ": "tau", "υ": "upsilon", "φ": "varphi",
    "ϕ": "phi", "χ": "chi", "ψ": "psi", "ω": "omega", "Γ": "Gamma",
    "Δ": "Delta", "Θ": "Theta", "Λ": "Lambda", "Ξ": "Xi", "Π": "Pi",
    "Σ": "Sigma", "Υ": "Upsilon", "Φ": "Phi", "Ψ": "Psi", "Ω": "Omega",
}
for _k, _v in _GREEK.items():
    SYM[_k] = "\\" + _v
SYM["ο"] = "o"
for _k, _v in {"Α": "A", "Β": "B", "Ε": "E", "Ζ": "Z", "Η": "H", "Ι": "I",
               "Κ": "K", "Μ": "M", "Ν": "N", "Ο": "O", "Ρ": "P", "Τ": "T",
               "Χ": "X"}.items():
    SYM[_k] = r"\mathrm{%s}" % _v
_SUB = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6",
        "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "-", "₌": "=", "₍": "(",
        "₎": ")", "ₐ": "a", "ₑ": "e", "ₕ": "h", "ᵢ": "i", "ⱼ": "j", "ₖ": "k",
        "ₗ": "l", "ₘ": "m", "ₙ": "n", "ₒ": "o", "ₚ": "p", "ᵣ": "r", "ₛ": "s",
        "ₜ": "t", "ᵤ": "u", "ᵥ": "v", "ₓ": "x"}
_SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6",
        "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "-", "⁼": "=", "⁽": "(",
        "⁾": ")", "ⁿ": "n", "ⁱ": "i", "ᵃ": "a", "ᵇ": "b", "ᶜ": "c", "ᵈ": "d",
        "ᵉ": "e", "ᵏ": "k", "ᵐ": "m", "ᵒ": "o", "ᵖ": "p", "ʳ": "r", "ˢ": "s",
        "ᵗ": "t", "ˣ": "x", "ʸ": "y", "ᵀ": "T"}
for _k, _v in _SUB.items():
    SYM[_k] = r"{}_{\mathrm{%s}}" % _v
for _k, _v in _SUP.items():
    SYM[_k] = r"{}^{\mathrm{%s}}" % _v

# Non-ASCII characters emitted as themselves in text (Latin Modern has them).
TEXT_OK = set("—–‘’“”…§¶•·«»¡¿©®™°£€‚„‹›")
# Characters with a dedicated text replacement.
TEXT_REPL = {
    "\u00a0": "~", "\u2009": r"\,", "\u202f": r"\,", "\u2002": r"\enspace{}",
    "\u2003": r"\quad{}", "\u2011": r"\mbox{-}", "\u2010": "-",
    "\u2212": r"\ensuremath{-}", "\u200a": r"\,", "\u2008": r"\,",
}


def _font_letter(ch):
    o = ord(ch)
    return (0x00C0 <= o <= 0x017F and ch not in "×÷") or o in (0x0218, 0x0219, 0x021A, 0x021B)


ASCII_TEXT = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$",
    "&": r"\&", "#": r"\#", "%": r"\%", "_": r"\_",
    "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
    "<": r"\textless{}", ">": r"\textgreater{}", "|": r"\textbar{}",
    '"': r"\textquotedbl{}", "'": r"\textquotesingle{}",
    "`": r"\textasciigrave{}",
}


def esc_text(s, lineno):
    out = []
    n = len(s)
    for i, ch in enumerate(s):
        if ch in ASCII_TEXT:
            if ch == "'":
                out.append("'")          # typographic apostrophe via TeX ligature
            else:
                out.append(ASCII_TEXT[ch])
        elif ch == "-":
            # keep "--" two hyphens (Markdown does not ligate them)
            if i + 1 < n and s[i + 1] == "-":
                out.append("-{}")
            else:
                out.append("-")
        elif ch == "\n":
            out.append("\n")
        elif ch == "\x01":
            out.append("\\newline{}\n")
        elif ord(ch) < 128:
            if ord(ch) < 32 and ch != "\t":
                err(lineno, "control character U+%04X in text" % ord(ch))
            out.append(ch)
        elif ch in TEXT_REPL:
            out.append(TEXT_REPL[ch])
        elif ch in TEXT_OK or _font_letter(ch):
            out.append(ch)
        elif ch in SYM:
            out.append(r"\ensuremath{%s}" % SYM[ch])
        else:
            err(lineno, "unmapped non-ASCII character %r U+%04X (%s) in text"
                % (ch, ord(ch), unicodedata.name(ch, "?")))
            out.append("?")
    return "".join(out)


TT_BREAK_AFTER = set("/_,=:")


def esc_code(s, lineno):
    out = []
    n = len(s)
    for i, ch in enumerate(s):
        if ch == " ":
            # keep runs of spaces visible, allow a break at single spaces
            if i + 1 < n and s[i + 1] == " ":
                out.append(r"\ ")
            else:
                out.append(" ")
        elif ch in ASCII_TEXT:
            out.append(ASCII_TEXT[ch])
        elif ch == "-":
            out.append("-{}")
        elif ch == "\n":
            out.append(" ")
        elif ord(ch) < 128:
            out.append(ch)
        elif ch in TEXT_REPL:
            out.append(TEXT_REPL[ch])
        elif ch in SYM:
            out.append(r"\ensuremath{%s}" % SYM[ch])
        elif ch in TEXT_OK or _font_letter(ch):
            out.append(ch)
        else:
            err(lineno, "unmapped non-ASCII character %r U+%04X (%s) in inline code"
                % (ch, ord(ch), unicodedata.name(ch, "?")))
            out.append("?")
        if ch in TT_BREAK_AFTER and i + 1 < n and s[i + 1] != " ":
            out.append(r"\allowbreak{}")
    return "".join(out)


def esc_url(u):
    out = []
    for ch in u:
        if ch in "%#&":
            out.append("\\" + ch)
        elif ch == "\\":
            out.append("/")
        elif ch in "{}":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)


# --------------------------------------------------------------------------
# math
# --------------------------------------------------------------------------
BARE_ENVS = ("align", "align*", "gather", "gather*", "multline", "multline*",
             "equation", "equation*", "alignat", "alignat*", "flalign",
             "flalign*", "eqnarray", "eqnarray*")


def note_math(content, lineno):
    for ch in content:
        if ord(ch) > 127 and ch not in MATH_NONASCII:
            MATH_NONASCII[ch] = lineno


def tex_inline_math(content, lineno):
    note_math(content, lineno)
    if content.strip() == "":
        err(lineno, "empty inline math")
    if "\n\n" in content:
        err(lineno, "blank line inside inline math")
    if content[:1] in " \n" or content[-1:] in " \n":
        warn(lineno, "inline math with leading/trailing space (GitHub would not render it): $%s$"
             % content[:60])
    return "$" + content + "$"


def tex_display_math(content, lineno):
    note_math(content, lineno)
    body = content.strip("\n")
    if body.strip() == "":
        err(lineno, "empty display math")
    if re.search(r"\n[ \t]*\n", body):
        err(lineno, "blank line inside display math $$...$$")
    st = body.strip()
    m = re.match(r"\\begin\{([a-z]+\*?)\}", st)
    if m and m.group(1) in BARE_ENVS and st.endswith(r"\end{%s}" % m.group(1)):
        return "\n\\mddisplaybare\n" + body + "\n"
    return "\n\\begin{equation*}\n" + body + "\n\\end{equation*}\n"


# --------------------------------------------------------------------------
# inline parser
# --------------------------------------------------------------------------
ASCII_PUNCT = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")
ENTITIES = {"amp": r"\&", "lt": r"\textless{}", "gt": r"\textgreater{}",
            "nbsp": "~", "quot": '"', "apos": "'", "mdash": "—", "ndash": "–",
            "times": r"\ensuremath{\times}", "le": r"\ensuremath{\le}",
            "ge": r"\ensuremath{\ge}", "rarr": r"\ensuremath{\to}",
            "hellip": "…", "sect": "§"}
RE_TAG = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9-]*)((?:\s[^<>]*)?)(/?)>")
RE_AUTOLINK = re.compile(r"<((?:https?|ftp|mailto):[^<>\s]+)>")
RE_BAREURL = re.compile(r"https?://[^\s<>`$]+")
RE_ENTITY = re.compile(r"&(#[0-9]{1,7}|#[xX][0-9A-Fa-f]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});")


def _is_ws(ch):
    return ch == "" or ch.isspace() or ch == "\x01"


def _is_punct(ch):
    if ch == "":
        return False
    if ch in ASCII_PUNCT:
        return True
    cat = unicodedata.category(ch)
    return cat[0] in ("P", "S")


def find_code_close(s, i, n):
    """s[i:i+n] is a backtick run; return index of the closing run or -1."""
    j = i + n
    L = len(s)
    while j < L:
        if s[j] == "`":
            k = j
            while k < L and s[k] == "`":
                k += 1
            if k - j == n:
                return j
            j = k
        else:
            j += 1
    return -1


def find_dollar(s, j):
    """index of next unescaped single '$' at or after j, or -1."""
    L = len(s)
    while j < L:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "$":
            return j
        j += 1
    return -1


def find_ddollar(s, j):
    L = len(s)
    while j < L - 1:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "$" and s[j + 1] == "$":
            return j
        j += 1
    return -1


def inline(s, lineno):
    """Markdown inline source -> TeX."""
    pieces = []          # ('raw', tex) | ('text', str) | delimiter dict
    buf = []

    def flush():
        if buf:
            pieces.append(("text", "".join(buf)))
            del buf[:]

    i = 0
    L = len(s)
    while i < L:
        c = s[i]
        if c == "\\":
            if i + 1 < L and s[i + 1] in ASCII_PUNCT:
                flush()
                pieces.append(("raw", esc_text(s[i + 1], lineno)))
                i += 2
                continue
            if i + 1 < L and s[i + 1] == "\n":
                flush()
                pieces.append(("raw", "\\newline{}\n"))
                i += 2
                continue
            buf.append(c)
            i += 1
            continue
        if c == "`":
            n = 1
            while i + n < L and s[i + n] == "`":
                n += 1
            j = find_code_close(s, i, n)
            if j < 0:
                warn(lineno, "unmatched backtick run (kept literally)")
                buf.append("`" * n)
                i += n
                continue
            content = s[i + n:j].replace("\n", " ").replace("\x01", " ")
            if (len(content) >= 2 and content[0] == " " and content[-1] == " "
                    and content.strip() != ""):
                content = content[1:-1]
            flush()
            pieces.append(("raw", r"\texttt{%s}" % esc_code(content, lineno)))
            i = j + n
            continue
        if c == "$":
            if i + 1 < L and s[i + 1] == "$":
                j = find_ddollar(s, i + 2)
                if j < 0:
                    err(lineno, "unmatched $$ (display math not closed)")
                    buf.append("$$")
                    i += 2
                    continue
                flush()
                pieces.append(("raw", tex_display_math(
                    s[i + 2:j].replace("\x01", "\n"), lineno)))
                i = j + 2
                continue
            j = find_dollar(s, i + 1)
            if j < 0:
                err(lineno, "unmatched $ (inline math not closed): ...%s"
                    % s[i:i + 50].replace("\n", " "))
                buf.append("$")
                i += 1
                continue
            flush()
            pieces.append(("raw", tex_inline_math(
                s[i + 1:j].replace("\x01", "\n"), lineno)))
            i = j + 1
            continue
        if c == "*" or c == "_":
            n = 1
            while i + n < L and s[i + n] == c:
                n += 1
            prev = s[i - 1] if i > 0 else ""
            nxt = s[i + n] if i + n < L else ""
            left = (not _is_ws(nxt)) and (not _is_punct(nxt) or _is_ws(prev) or _is_punct(prev))
            right = (not _is_ws(prev)) and (not _is_punct(prev) or _is_ws(nxt) or _is_punct(nxt))
            if c == "*":
                can_open, can_close = left, right
            else:
                can_open = left and (not right or _is_punct(prev))
                can_close = right and (not left or _is_punct(nxt))
            flush()
            pieces.append({"ch": c, "n": n, "orig": n, "open": can_open,
                           "close": can_close, "opens": [], "closes": [],
                           "both": left and right})
            i += n
            continue
        if c == "!" and i + 1 < L and s[i + 1] == "[":
            k = _match_bracket(s, i + 1)
            if k > 0 and k + 1 < L and s[k + 1] == "(":
                err(lineno, "image syntax ![...](...) is not handled")
            buf.append(c)
            i += 1
            continue
        if c == "[":
            k = _match_bracket(s, i)
            if k > 0 and k + 1 < L and s[k + 1] == "(":
                e = _match_paren(s, k + 1)
                if e > 0:
                    target = s[k + 2:e].strip()
                    if re.search(r"\s", target):
                        err(lineno, "link with title or whitespace in target is not handled: (%s)" % target)
                    flush()
                    pieces.append(("raw", r"\href{%s}{%s}" % (
                        esc_url(target), inline(s[i + 1:k], lineno))))
                    i = e + 1
                    continue
            if s.startswith("[^", i) and k > 0:
                warn(lineno, "footnote-like reference %s kept literally" % s[i:k + 1])
            buf.append(c)
            i += 1
            continue
        if c == "<":
            m = RE_AUTOLINK.match(s, i)
            if m:
                flush()
                u = m.group(1)
                pieces.append(("raw", r"\href{%s}{\texttt{%s}}" % (esc_url(u), esc_code(u, lineno))))
                i = m.end()
                continue
            if s.startswith("<!--", i):
                err(lineno, "HTML comment is not handled")
            m = RE_TAG.match(s, i)
            if m:
                closing, name = m.group(1), m.group(2).lower()
                if name == "br":
                    flush()
                    pieces.append(("raw", r"\newline{}"))
                    i = m.end()
                    continue
                if name in ("sub", "sup") and not m.group(3).strip():
                    flush()
                    if closing:
                        pieces.append(("raw", "}"))
                    else:
                        pieces.append(("raw", r"\textsubscript{" if name == "sub"
                                       else r"\textsuperscript{"))
                    i = m.end()
                    continue
                err(lineno, "HTML tag %s is not handled" % m.group(0)[:40])
            buf.append(c)
            i += 1
            continue
        if c == "&":
            m = RE_ENTITY.match(s, i)
            if m:
                name = m.group(1)
                if name in ENTITIES:
                    flush()
                    pieces.append(("raw", ENTITIES[name]))
                    i = m.end()
                    continue
                err(lineno, "HTML entity %s is not handled" % m.group(0))
            buf.append(c)
            i += 1
            continue
        if c == "h" and (s.startswith("http://", i) or s.startswith("https://", i)) \
                and (i == 0 or not s[i - 1].isalnum()):
            m = RE_BAREURL.match(s, i)
            u = m.group(0)
            while u and u[-1] in ".,;:!?)'\"*_]":
                if u[-1] == ")" and u.count("(") >= u.count(")"):
                    break
                u = u[:-1]
            flush()
            pieces.append(("raw", r"\href{%s}{\texttt{%s}}" % (esc_url(u), esc_code(u, lineno))))
            i += len(u)
            continue
        buf.append(c)
        i += 1
    flush()

    # ---- emphasis resolution (CommonMark delimiter algorithm) -------------
    delims = [p for p in pieces if isinstance(p, dict)]
    for ci, closer in enumerate(delims):
        while closer["close"] and closer["n"] > 0:
            found = None
            for oi in range(ci - 1, -1, -1):
                op = delims[oi]
                if op["ch"] != closer["ch"] or not op["open"] or op["n"] <= 0:
                    continue
                if (op["both"] or closer["both"]) and (op["orig"] + closer["orig"]) % 3 == 0 \
                        and not (op["orig"] % 3 == 0 and closer["orig"] % 3 == 0):
                    continue
                found = oi
                break
            if found is None:
                break
            op = delims[found]
            use = 2 if (op["n"] >= 2 and closer["n"] >= 2) else 1
            tag = r"\textbf{" if use == 2 else r"\textit{"
            op["opens"].append(tag)
            closer["closes"].append("}")
            op["n"] -= use
            closer["n"] -= use
            for mid in delims[found + 1:ci]:
                mid["open"] = False
                mid["close"] = False
    out = []
    for p in pieces:
        if isinstance(p, dict):
            lit = p["ch"] * p["n"]
            if p["n"] and p["ch"] == "*":
                warn(lineno, "literal asterisk(s) %r not paired as emphasis" % lit)
            out.append("".join(p["closes"]) + esc_text(lit, lineno) + "".join(reversed(p["opens"])))
        elif p[0] == "raw":
            out.append(p[1])
        else:
            out.append(esc_text(p[1], lineno))
    return "".join(out)


def _match_bracket(s, i):
    """s[i]=='['; index of matching ']' skipping code/math, or -1."""
    depth = 0
    j = i
    L = len(s)
    while j < L:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "`":
            n = 1
            while j + n < L and s[j + n] == "`":
                n += 1
            k = find_code_close(s, j, n)
            j = (k + n) if k >= 0 else (j + n)
            continue
        if c == "$":
            if j + 1 < L and s[j + 1] == "$":
                k = find_ddollar(s, j + 2)
                j = (k + 2) if k >= 0 else (j + 2)
            else:
                k = find_dollar(s, j + 1)
                j = (k + 1) if k >= 0 else (j + 1)
            continue
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def _match_paren(s, i):
    depth = 0
    j = i
    L = len(s)
    while j < L:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "\n":
            return -1
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


PDF_MACRO_REPL = (
    (r"\\(?:mathcal|mathbb|mathrm|mathbf|mathit|mathsf|mathtt|text|textbf|textit)\{([^{}]*)\}", r"\1"),
    (r"\\leftrightarrow\b", " <-> "),
    (r"\\rightarrow\b|\\to\b", " -> "),
    (r"\\leftarrow\b", " <- "),
    (r"\\iff\b|\\Longleftrightarrow\b", " <=> "),
    (r"\\ge\b|\\geq\b", " >= "),
    (r"\\le\b|\\leq\b", " <= "),
    (r"\\neq\b|\\ne\b", " != "),
    (r"\\times\b", " x "),
    (r"\\cdot\b", " * "),
    (r"\\pm\b", "+/-"),
    (r"\\infty\b", "infinity"),
    (r"\\alpha\b", "alpha"),
    (r"\\beta\b", "beta"),
    (r"\\gamma\b", "gamma"),
    (r"\\delta\b", "delta"),
    (r"\\epsilon\b|\\varepsilon\b", "epsilon"),
    (r"\\zeta\b", "zeta"),
    (r"\\eta\b", "eta"),
    (r"\\theta\b", "theta"),
    (r"\\kappa\b", "kappa"),
    (r"\\lambda\b", "lambda"),
    (r"\\mu\b", "mu"),
    (r"\\nu\b", "nu"),
    (r"\\xi\b", "xi"),
    (r"\\pi\b", "pi"),
    (r"\\rho\b", "rho"),
    (r"\\sigma\b", "sigma"),
    (r"\\tau\b", "tau"),
    (r"\\phi\b|\\varphi\b", "phi"),
    (r"\\psi\b", "psi"),
    (r"\\omega\b", "omega"),
    (r"\\Delta\b", "Delta"),
    (r"\\Lambda\b", "Lambda"),
    (r"\\Sigma\b", "Sigma"),
    (r"\\Omega\b", "Omega"),
    (r"\\[,;:! ]", " "),
)


def pdf_plain(raw):
    """Plain-text version of a heading for the PDF outline."""
    s = raw
    for pat, repl in PDF_MACRO_REPL:
        s = re.sub(pat, repl, s)
    # Strip any remaining control sequences while keeping their arguments.
    s = re.sub(r"\\[A-Za-z]+", "", s)
    out = []
    for ch in s:
        if ch in "*`$\\{}":
            continue
        if ch in "#%&_":
            out.append("\\" + ch)
        elif ch == "^":
            out.append("^")
        elif ch == "~":
            out.append("~")
        else:
            out.append(ch)
    return re.sub(r"\s+", " ", "".join(out)).strip()


# --------------------------------------------------------------------------
# block parser
# --------------------------------------------------------------------------
RE_HEAD = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
RE_HR = re.compile(r"^ {0,3}(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})$")
RE_SETEXT = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")
RE_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
RE_BQ = re.compile(r"^ {0,3}> ?(.*)$")
RE_UL = re.compile(r"^( *)([-*+])(?:( +)(.*))?$")
RE_OL = re.compile(r"^( *)(\d{1,9})([.)])(?:( +)(.*))?$")
RE_DELIM = re.compile(r"^\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$")
RE_REFDEF = re.compile(r"^ {0,3}\[[^\]]+\]:\s+\S")
HEAD_CMD = {1: "section", 2: "subsection", 3: "subsubsection", 4: "paragraph"}


def blank(t):
    return t.strip() == ""


def indent_of(t):
    return len(t) - len(t.lstrip(" "))


def count_dd(t):
    """number of $$ in a line, outside inline code."""
    c = 0
    i = 0
    L = len(t)
    while i < L:
        ch = t[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "`":
            n = 1
            while i + n < L and t[i + n] == "`":
                n += 1
            k = find_code_close(t, i, n)
            i = (k + n) if k >= 0 else (i + n)
            continue
        if ch == "$" and i + 1 < L and t[i + 1] == "$":
            c += 1
            i += 2
            continue
        i += 1
    return c


def is_delim(t):
    return bool(RE_DELIM.match(t)) and "|" in t and "-" in t


def is_table_start(lines, i):
    return ("|" in lines[i][1] and i + 1 < len(lines) and is_delim(lines[i + 1][1])
            and not is_delim(lines[i][1]))


def list_marker(t):
    """-> (indent, label, ordered, content_offset, rest) or None."""
    if RE_HR.match(t):
        return None
    m = RE_UL.match(t)
    if m:
        ind = len(m.group(1))
        sp = m.group(3)
        rest = m.group(4) or ""
        off = ind + 1 + (len(sp) if sp and len(sp) <= 4 and rest else 1)
        return (ind, None, False, off, rest if (sp is None or len(sp) <= 4) else sp[1:] + rest)
    m = RE_OL.match(t)
    if m:
        ind = len(m.group(1))
        lab = m.group(2) + m.group(3)
        sp = m.group(4)
        rest = m.group(5) or ""
        off = ind + len(lab) + (len(sp) if sp and len(sp) <= 4 and rest else 1)
        return (ind, lab, True, off, rest if (sp is None or len(sp) <= 4) else sp[1:] + rest)
    return None


def starts_block(lines, j):
    t = lines[j][1]
    if RE_HEAD.match(t) or RE_FENCE.match(t) or RE_BQ.match(t) or RE_HR.match(t):
        return True
    if list_marker(t):
        return True
    if is_table_start(lines, j):
        return True
    return False


def split_row(t, smart):
    """split a table row into cells.  smart: pipes inside code/math do not split."""
    s = t.strip()
    cells = []
    cur = []
    i = 0
    L = len(s)
    protected = False
    while i < L:
        c = s[i]
        if c == "\\" and i + 1 < L:
            if s[i + 1] == "|" and not smart:
                cur.append("|")
            else:
                cur.append(s[i:i + 2])
            i += 2
            continue
        if smart and c == "`":
            n = 1
            while i + n < L and s[i + n] == "`":
                n += 1
            k = find_code_close(s, i, n)
            if k >= 0:
                if "|" in s[i:k + n]:
                    protected = True
                cur.append(s[i:k + n])
                i = k + n
                continue
            cur.append(s[i:i + n])
            i += n
            continue
        if smart and c == "$":
            if i + 1 < L and s[i + 1] == "$":
                k = find_ddollar(s, i + 2)
                e = k + 2
            else:
                k = find_dollar(s, i + 1)
                e = k + 1
            if k >= 0:
                if "|" in s[i:e]:
                    protected = True
                cur.append(s[i:e])
                i = e
                continue
            cur.append(c)
            i += 1
            continue
        if c == "|":
            cells.append("".join(cur))
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    cells.append("".join(cur))
    if s.startswith("|"):
        cells = cells[1:]
    if s.endswith("|") and not s.endswith("\\|") and cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip() for c in cells], protected


def _est_width(word):
    """rough printed width (in characters) of one whitespace-free source word."""
    w = re.sub(r"\\[A-Za-z]+", "x", word)
    w = re.sub(r"[*`${}^_\\]", "", w)
    return len(w)


def render_table(lines, i, out):
    hno, htxt = lines[i]
    header, hprot = split_row(htxt, True)
    aligns_raw, _ = split_row(lines[i + 1][1], False)
    ncol = len(aligns_raw)
    if len(header) != ncol:
        h2, _ = split_row(htxt, False)
        if len(h2) == ncol:
            header = h2
        else:
            err(hno, "table header has %d cells but delimiter row has %d" % (len(header), ncol))
    aligns = []
    for a in aligns_raw:
        a = a.strip()
        if a.startswith(":") and a.endswith(":") and len(a) > 1:
            aligns.append(r"\centering")
        elif a.endswith(":"):
            aligns.append(r"\raggedleft")
        else:
            aligns.append(r"\raggedright")
    rows = [(hno, header)]
    j = i + 2
    while j < len(lines) and not blank(lines[j][1]) and "|" in lines[j][1]:
        no, t = lines[j]
        cells, prot = split_row(t, True)
        if len(cells) != ncol:
            c2, _ = split_row(t, False)
            if len(c2) == ncol:
                warn(no, "table row only has %d cells when '|' inside math/code is "
                     "read as a column separator (GFM reading used)" % ncol)
                cells = c2
            elif len(cells) < ncol:
                warn(no, "table row has %d cells, table has %d columns (padded with empty cells)"
                     % (len(cells), ncol))
                cells = cells + [""] * (ncol - len(cells))
            else:
                err(no, "table row has %d cells, table has %d columns" % (len(cells), ncol))
        elif prot:
            warn(no, "table row has an unescaped '|' inside math/code; GitHub would split "
                 "the cell there (kept as one cell)")
        for c in cells:
            if "\\|" in c:
                warn(no, r"table cell contains \| (GitHub turns it into |; kept as written)")
        rows.append((no, cells))
        j += 1
    if j < len(lines) and not blank(lines[j][1]) and not starts_block(lines, j):
        warn(lines[j][0], "text line directly after a table without a blank line "
             "(GitHub would absorb it as a table row; rendered as a paragraph)")
    # column widths: a floor from the longest unbreakable word in the column,
    # the remainder shared in proportion to the amount of text
    size = r"\small" if ncol <= 4 else (r"\footnotesize" if ncol <= 7 else r"\scriptsize")
    chars_per_line = {r"\small": 84.0, r"\footnotesize": 94.0, r"\scriptsize": 112.0}[size]
    floors = []
    weights = []
    for c in range(ncol):
        mx = 1
        word = 1
        for _, cells in rows:
            if c < len(cells):
                mx = max(mx, len(cells[c]))
                for w in cells[c].split():
                    word = max(word, _est_width(w))
        weights.append(float(min(max(mx, 5), 90)) ** 0.7)
        floors.append((word + 1.5) / chars_per_line)
    fsum = sum(floors)
    if fsum >= 0.98:
        fr = [f / fsum for f in floors]
    else:
        tot = sum(weights)
        prop = [w / tot for w in weights]
        # raise every column to its floor, take the excess from the others
        fr = prop[:]
        for _ in range(50):
            low = [c for c in range(ncol) if fr[c] < floors[c] - 1e-9]
            if not low:
                break
            fixed = set(c for c in range(ncol) if fr[c] <= floors[c] + 1e-9)
            for c in low:
                fr[c] = floors[c]
            fixed.update(low)
            free = [c for c in range(ncol) if c not in fixed]
            rest = 1.0 - sum(fr[c] for c in fixed)
            cur = sum(fr[c] for c in free)
            if not free or cur <= 0:
                break
            for c in free:
                fr[c] = fr[c] * rest / cur
        tot = sum(fr)
        fr = [f / tot for f in fr]
    out.append("%% md:%d table\n" % hno)
    out.append("{%s\\setlength{\\tabcolsep}{4pt}\\renewcommand{\\arraystretch}{1.2}\\mdLTsetup"
               "\\setlength{\\mdtw}{\\dimexpr\\linewidth-\\tabcolsep*%d-\\arrayrulewidth*%d\\relax}\n"
               % (size, 2 * ncol, ncol + 1))
    spec = "|".join(">{%s\\arraybackslash}p{%.4f\\mdtw}" % (aligns[c], fr[c]) for c in range(ncol))
    out.append("\\begin{longtable}{|%s|}\n\\hline\n" % spec)
    for r, (no, cells) in enumerate(rows):
        tex = []
        for c in cells[:ncol]:
            body = inline(c, no)
            if r == 0 and body:
                body = r"\textbf{%s}" % body
            tex.append(r"\hspace{0pt}" + body if body else "")
        out.append(" & ".join(tex) + " \\tabularnewline\\hline\n")
        if r == 0:
            out.append("\\endhead\n")
    out.append("\\end{longtable}\n}\n\n")
    return j


def render_list(lines, i, out):
    first = list_marker(lines[i][1])
    ordered = first[2]
    env = "mdol" if ordered else "mdul"
    out.append("\\begin{%s}\n" % env)
    n = len(lines)
    prev_off = None
    while i < n:
        no, t = lines[i]
        mk = list_marker(t)
        if mk is None or mk[2] != ordered:
            break
        if prev_off is not None and mk[0] >= prev_off:
            break
        ind, lab, _, off, rest = mk
        thr = min(off, ind + 2)
        item = [(no, rest)]
        parity = count_dd(rest) % 2
        i += 1
        while i < n:
            no2, t2 = lines[i]
            if parity:
                item.append((no2, t2[min(indent_of(t2), off):]))
                parity = (parity + count_dd(t2)) % 2
                i += 1
                continue
            if blank(t2):
                k = i
                while k < n and blank(lines[k][1]):
                    k += 1
                if k < n and indent_of(lines[k][1]) >= thr:
                    for q in range(i, k):
                        item.append((lines[q][0], ""))
                    i = k
                    continue
                break
            ind2 = indent_of(t2)
            if ind2 >= thr:
                item.append((no2, t2[min(ind2, off):]))
            else:
                if starts_block(lines, i):
                    break
                if blank(item[-1][1]):
                    break
                item.append((no2, t2.lstrip()))     # lazy continuation
            parity = (parity + count_dd(t2)) % 2
            i += 1
        if ordered:
            out.append("\\item[%s] " % lab)
        else:
            out.append("\\item\\relax ")
        parse_blocks(item, out)
        prev_off = off
        # blank lines between sibling items
        k = i
        while k < n and blank(lines[k][1]):
            k += 1
        if k < n and k > i:
            mk2 = list_marker(lines[k][1])
            if mk2 and mk2[2] == ordered and mk2[0] < off:
                i = k
    out.append("\\end{%s}\n\n" % env)
    return i


def parse_blocks(lines, out):
    i = 0
    n = len(lines)
    while i < n:
        no, t = lines[i]
        if blank(t):
            i += 1
            continue
        m = RE_FENCE.match(t)
        if m:
            fence = m.group(1)
            j = i + 1
            body = []
            closed = False
            while j < n:
                tj = lines[j][1]
                mj = RE_FENCE.match(tj)
                if mj and mj.group(1)[0] == fence[0] and len(mj.group(1)) >= len(fence) \
                        and mj.group(2).strip() == "":
                    closed = True
                    break
                body.append(tj)
                j += 1
            if not closed:
                err(no, "unclosed fenced code block")
            out.append("%% md:%d code block\n\\begin{mdcode}\n" % no)
            for b in body:
                lead = len(b) - len(b.lstrip(" "))
                txt = esc_code(b[lead:], no)
                out.append("\\mbox{}%s%s\\\\\n" % ("\\ " * lead, txt))
            out.append("\\end{mdcode}\n\n")
            i = j + 1
            continue
        m = RE_HEAD.match(t)
        if m:
            level = len(m.group(1))
            title = re.sub(r"[ \t]+#+$", "", m.group(2) or "")
            if level not in HEAD_CMD:
                err(no, "heading level %d is not handled" % level)
                level = 4
            if title.strip() == "":
                err(no, "empty heading")
            out.append("%% md:%d\n\\%s{\\texorpdfstring{%s}{%s}}\n\n"
                       % (no, HEAD_CMD[level], inline(title, no), pdf_plain(title)))
            i += 1
            continue
        if RE_HR.match(t):
            out.append("%% md:%d\n\\mdrule\n\n" % no)
            i += 1
            continue
        if RE_BQ.match(t):
            inner = []
            j = i
            while j < n:
                mj = RE_BQ.match(lines[j][1])
                if not mj:
                    break
                inner.append((lines[j][0], mj.group(1)))
                j += 1
            if j < n and not blank(lines[j][1]) and not starts_block(lines, j):
                warn(lines[j][0], "text line directly after a blockquote without a blank line "
                     "(GitHub reads it as part of the quote; rendered outside it)")
            out.append("%% md:%d blockquote\n\\begin{mdquote}\n" % no)
            parse_blocks(inner, out)
            out.append("\\end{mdquote}\n\n")
            i = j
            continue
        if is_table_start(lines, i):
            i = render_table(lines, i, out)
            continue
        if list_marker(t):
            i = render_list(lines, i, out)
            continue
        if RE_REFDEF.match(t):
            err(no, "link/footnote reference definition is not handled")
        if indent_of(t) >= 4:
            err(no, "indented code block (4+ leading spaces at block start) is not handled")
        if t.lstrip().startswith("|"):
            warn(no, "line starts with '|' but is not a table (no delimiter row follows)")
        # paragraph
        para = [t]
        parity = count_dd(t) % 2
        j = i + 1
        while j < n:
            tj = lines[j][1]
            if not parity:
                if blank(tj):
                    break
                if RE_SETEXT.match(tj) and not RE_HR.match(tj):
                    err(lines[j][0], "setext heading underline is not handled")
                if RE_HR.match(tj) and tj.lstrip().startswith("-"):
                    err(lines[j][0], "'---' directly under a text line (setext heading in "
                        "GitHub) is not handled")
                if starts_block(lines, j):
                    break
            para.append(tj)
            parity = (parity + count_dd(tj)) % 2
            j += 1
        if parity:
            err(no, "paragraph has an odd number of $$ (display math not closed)")
        parts = []
        for q, pl in enumerate(para):
            last = q == len(para) - 1
            hard = (not last) and pl.endswith("  ")
            parts.append(pl.strip() if q else pl.lstrip().rstrip())
            if not last:
                parts.append("\x01" if hard else "\n")
        out.append("%% md:%d\n%s\n\n" % (no, inline("".join(parts), no)))
        i = j


# --------------------------------------------------------------------------
# document
# --------------------------------------------------------------------------
PREAMBLE = r"""% GENERATED by bin/build_tex.py from {src_name} -- do not edit.
\documentclass[11pt]{article}
\usepackage[letterpaper,margin=1in]{geometry}
\usepackage{fontspec}
\usepackage{amsmath,amssymb,mathtools}
\usepackage{graphicx}
\usepackage{array,longtable}
\usepackage{enumitem}
\usepackage{newunicodechar}
\usepackage[unicode,hidelinks,pdftitle={{pdf_title}},pdfauthor={TheCosmicPattern}]{hyperref}
\tracinglostchars=3
\setcounter{secnumdepth}{0}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.55em plus 0.2em minus 0.1em}
\emergencystretch=3em
\tolerance=2000
\hbadness=10000
\vbadness=10000
\hfuzz=1pt
\raggedbottom
\allowdisplaybreaks
\newlength{\mdtw}
\makeatletter
\newcommand{\mdLTsetup}{\setlength{\LTleft}{\@totalleftmargin}\setlength{\LTright}{0pt plus 1fill}}
\renewcommand\paragraph{\@startsection{paragraph}{4}{\z@}{2.2ex \@plus 1ex \@minus .2ex}{0.6ex}{\normalfont\normalsize\bfseries}}
\makeatother
\newcommand{\mdrule}{\par\medskip\noindent\rule{\linewidth}{0.4pt}\par\medskip}
\newcommand{\mddisplaybare}{}
\setlistdepth{12}
\newlist{mdul}{itemize}{12}
\setlist[mdul]{label=\textbullet,leftmargin=1.5em,itemsep=1pt,parsep=2pt,topsep=2pt}
\newlist{mdol}{itemize}{12}
\setlist[mdol]{label={},leftmargin=2.2em,itemsep=1pt,parsep=2pt,topsep=2pt}
\newenvironment{mdquote}{\begin{list}{}{\setlength{\leftmargin}{1.5em}\setlength{\rightmargin}{0pt}\setlength{\topsep}{4pt}\setlength{\parsep}{0.5em}\setlength{\itemsep}{0pt}}\item\relax}{\end{list}}
\newenvironment{mdcode}{\par\begingroup\ttfamily\small\raggedright\setlength{\parskip}{0pt}}{\par\endgroup}
"""


def _extract_pdf_title(lines, fallback):
    for _, t in lines:
        m = RE_HEAD.match(t)
        if m and len(m.group(1)) == 1 and m.group(2):
            return pdf_plain(m.group(2))
    return pdf_plain(fallback)


def convert(src_text, src_name="RH_UNIFIED_MANUSCRIPT.md"):
    del ERRORS[:]
    del WARNINGS[:]
    MATH_NONASCII.clear()
    if "\r" in src_text:
        src_text = src_text.replace("\r\n", "\n")
        if "\r" in src_text:
            err(0, "bare carriage return in source")
    raw = src_text.split("\n")
    if raw and raw[-1] == "":
        raw.pop()
    lines = []
    for k, t in enumerate(raw):
        lead = len(t) - len(t.lstrip(" \t"))
        if "\t" in t[:lead]:
            t = t[:lead].replace("\t", "    ") + t[lead:]
        lines.append((k + 1, t))
    body = []
    parse_blocks(lines, body)
    decl = []
    for ch in sorted(MATH_NONASCII):
        if ch in SYM:
            decl.append("\\newunicodechar{%s}{\\ensuremath{%s}}\n" % (ch, SYM[ch]))
        elif ch in TEXT_OK or _font_letter(ch) or ch in TEXT_REPL:
            pass     # legal inside \text{...}; a stray one is caught by \tracinglostchars
        else:
            err(MATH_NONASCII[ch], "unmapped non-ASCII character %r U+%04X (%s) inside math"
                % (ch, ord(ch), unicodedata.name(ch, "?")))
    pdf_title = _extract_pdf_title(lines, src_name)
    preamble = PREAMBLE.replace("{src_name}", src_name).replace("{{pdf_title}}", "{" + pdf_title + "}")
    return preamble + "".join(decl) + "\\begin{document}\n\n" + "".join(body) + "\\end{document}\n"


# --------------------------------------------------------------------------
# --check: counts taken independently from the .md and from the .tex
# --------------------------------------------------------------------------
def md_counts(src_text):
    """A deliberately separate, line-level scan of the Markdown source."""
    heads = disp_marks = tables = rows = 0
    fence = None
    lines = src_text.split("\n")
    stripped = []
    for t in lines:
        while True:
            m = re.match(r"^ {0,3}> ?(.*)$", t)
            if not m:
                break
            t = m.group(1)
        stripped.append(t)
    k = 0
    n = len(stripped)
    in_display = False
    while k < n:
        t = stripped[k]
        fm = re.match(r"^\s*(```+|~~~+)", t)
        if fence is None and fm:
            fence = fm.group(1)[0]
            k += 1
            continue
        if fence is not None:
            if fm and fm.group(1)[0] == fence:
                fence = None
            k += 1
            continue
        nocode = re.sub(r"(`+)(?:(?!\1).)*?\1", "", t) if "`" in t else t
        dd = nocode.replace("\\$", "").count("$$")
        if not in_display and re.match(r"^ {0,3}#{1,6}(\s|$)", t):
            heads += 1
        if (not in_display and "|" in t and "-" in t and k > 0
                and re.match(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$", t)
                and "|" in stripped[k - 1] and stripped[k - 1].strip() != ""):
            tables += 1
            rows += 1          # header row
            k += 1
            while k < n and stripped[k].strip() != "" and "|" in stripped[k]:
                rows += 1
                k += 1
            continue
        disp_marks += dd
        if dd % 2:
            in_display = not in_display
        k += 1
    return {"headings": heads, "display equations": disp_marks // 2,
            "tables": tables, "table rows": rows, "_odd": disp_marks % 2}


def tex_counts(tex):
    heads = len(re.findall(r"(?m)^\\(?:section|subsection|subsubsection|paragraph)\{", tex))
    disp = len(re.findall(r"(?m)^\\begin\{equation\*\}$", tex)) + \
        len(re.findall(r"(?m)^\\mddisplaybare$", tex))
    tables = len(re.findall(r"(?m)^\\begin\{longtable\}", tex))
    rows = tex.count("\\tabularnewline\\hline\n")
    return {"headings": heads, "display equations": disp, "tables": tables, "table rows": rows}


def report(stream, verbose):
    if WARNINGS and verbose:
        for no, msg in WARNINGS:
            stream.write("warning: md line %d: %s\n" % (no, msg))
    if WARNINGS and not verbose:
        stream.write("%d warning(s) (use -v to list them)\n" % len(WARNINGS))
    for no, msg in ERRORS:
        stream.write("ERROR: md line %d: %s\n" % (no, msg))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", default=DEFAULT_SRC)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--check", action="store_true",
                    help="check structural counts and compare existing TeX with freshly generated text")
    ap.add_argument("-v", "--verbose", action="store_true", help="list warnings")
    a = ap.parse_args(argv)

    with open(a.src, "r", encoding="utf-8", newline="") as f:
        src = f.read()
    src_label = os.path.relpath(os.path.abspath(a.src), ROOT) if os.path.abspath(a.src).startswith(ROOT + os.sep) else os.path.basename(a.src)
    tex = convert(src, src_name=src_label)
    report(sys.stderr, a.verbose)
    if ERRORS:
        sys.stderr.write("build_tex: %d error(s); nothing written\n" % len(ERRORS))
        return 2

    if a.check:
        fd, tmp = tempfile.mkstemp(suffix=".tex", prefix="build_tex_check_")
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
                f.write(tex)
            with open(tmp, "r", encoding="utf-8") as f:
                regenerated = f.read()
        finally:
            os.unlink(tmp)
        mc = md_counts(src)
        tc = tex_counts(regenerated)
        ok = True
        print("%-20s %8s %8s" % ("", "md", "tex"))
        for key in ("headings", "display equations", "tables", "table rows"):
            same = mc[key] == tc[key]
            ok = ok and same
            print("%-20s %8d %8d  %s" % (key, mc[key], tc[key], "ok" if same else "MISMATCH"))
        if mc["_odd"]:
            ok = False
            print("md: odd number of $$ markers")
        if os.path.exists(a.out):
            with open(a.out, "r", encoding="utf-8") as f:
                cur = f.read()
            current = cur == regenerated
            ok = ok and current
            print("build output %s: %s" % (os.path.relpath(a.out, ROOT),
                                           "up to date" if current else "STALE (rerun without --check)"))
        else:
            print("build output %s: not built yet" % os.path.relpath(a.out, ROOT))
        print("CHECK %s" % ("PASSED" if ok else "FAILED"))
        return 0 if ok else 1

    out_dir = os.path.dirname(os.path.abspath(a.out))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(tex)
    out_label = os.path.relpath(os.path.abspath(a.out), ROOT) if os.path.abspath(a.out).startswith(ROOT + os.sep) else a.out
    print("wrote %s (%d bytes, %d lines)" % (out_label, len(tex.encode("utf-8")), tex.count("\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
