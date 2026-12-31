"""Typeset note/partial-addition-symmetry.md as LaTeX and PDF, for reading.

The note writes mathematics as plain Unicode text (G_E, r_(n,i), 2^(b_n)). This
finds those expressions and typesets them; the wording is never changed. Needs
pandoc and tectonic.

    python note_to_latex.py            # writes note/partial-addition-symmetry.{tex,pdf}
"""
import json
import os
import re
import subprocess
import sys

NOTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'note')
BASE = os.path.join(NOTE, 'partial-addition-symmetry')

SYM = {'φ': r'\varphi ', 'τ': r'\tau ', 'σ': r'\sigma ', 'π': r'\pi ', 'ρ': r'\rho ', 'Γ': r'\Gamma ', 'Π': r'\Pi ',
       'ℕ': r'\mathbb{N}', '∅': r'\varnothing ', '∞': r'\infty ', '…': r'\ldots ', '𝓕': r'\mathcal{F}',
       'ℓ': r'\ell ', 'ε': r'\varepsilon ', 'ω': r'\omega ', '𝔽': r'\mathbb{F}',
       **{c: r'\%s ' % n for c, n in zip('αβγδζηθικλμνξχψϱΔΘΛΞΦΨΩ', (
           'alpha beta gamma delta zeta eta theta iota kappa lambda mu nu xi chi psi varrho '
           'Delta Theta Lambda Xi Phi Psi Omega').split())}}
OPS = {'+': '+', '−': '-', '·': r'\cdot ', '×': r'\times ', '=': '=', '≠': r'\ne ', '≤': r'\le ',
       '≥': r'\ge ', '<': '<', '>': '>', '≡': r'\equiv ', '≢': r'\not\equiv ', '∈': r'\in ', '∉': r'\notin ', '⊆': r'\subseteq ',
       '⊇': r'\supseteq ', '∪': r'\cup ', '∩': r'\cap ', '∖': r'\setminus ', '→': r'\to ', '↦': r'\mapsto ',
       '↔': r'\leftrightarrow ', '≅': r'\cong ', '≈': r'\approx ', '∣': r'\mid ', '∤': r'\nmid ', '/': '/', '±': r'\pm ', '≫': r'\gg '}
PREFIX = '−±≈≡≢=≤≥<>∈≅≫'
LONE = {'·': r'\cdot', '+': '+', '<': '<', '⊥': r'\perp'}
NAMES = {'Sym', 'Aut', 'gcd', 'max', 'ord', 'log', 'id', 'Th', 'Gal', 'mod', 'exp', 'min', 'deg', 'lcm', 'SU'}
TEXNAMES = {'max', 'log', 'gcd', 'exp', 'min', 'deg'}  # the others need \operatorname
PRODUCTS = {'dm', 'ck', 'zk', 'ab', 'Wn', 'dg', 'dx', 'Bz', 'Bxz', 'ij', 'uv', 'pq', 'uw', 'xy', 'wv', 'vx', 'vw', 'hu', 'hv', 'ekM', 'ek', 'kM',
            'sN', 'ps', 'ey'}
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', '0123456789+-'))
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉ᵢⱼ₊', '0123456789ij+'))
CLOSE = {'(': ')', '{': '}', '[': ']', '⟨': '⟩'}
TEXO = {'(': '(', '{': r'\{', '[': '[', '⟨': r'\langle '}
TEXC = {'(': ')', '{': r'\}', '[': ']', '⟨': r'\rangle '}
WORDSIN = ('odd primes', 'primes')
SPACED = re.compile(r'(a_i) (?=n\b)|(p_k) (?=q_k)|(p_n) (?=q_n)|(2\^a) (?=3\^b)|(a_v) (?=t\b)')


class Fail(Exception):
    pass


class Math:
    def __init__(self, s):
        self.s, self.i, self.vars = s, 0, 0

    def peek(self, k=0):
        j = self.i + k
        return self.s[j] if j < len(self.s) else ''

    def balanced(self):
        """Contents of the bracket at i, leaving i after it."""
        o, d, j = self.peek(), 0, self.i
        while j < len(self.s):
            d += (self.s[j] == o) - (self.s[j] == CLOSE[o])
            if d == 0:
                inner = self.s[self.i + 1:j]
                self.i = j + 1
                return inner
            j += 1
        raise Fail

    def whole(self, t):
        m = Math(t)
        out = m.items()
        if m.i != len(t):
            raise Fail
        self.vars += m.vars
        return out

    def items(self):
        out = [self.item()]
        while True:
            m = re.match(r'\s*([,;:])\s*', self.s[self.i:])
            if not m:
                s = ''.join(out)
                if len(s) <= 80:
                    return s
                # let long lists break after a comma; ragged if the entries are huge numbers
                gap = r'\hskip0pt plus 1fil\allowbreak\hskip0pt plus -1fil' if re.search(r'\d{20}', s) else r'\allowbreak'
                return s.replace(',\\ ', ',%s\\ ' % gap)
            self.i += m.end()
            out.append({',': ',\\ ', ';': ';\\ ', ':': r'\,:\,'}[m[1]])
            out.append(self.item())

    def item(self):
        for w in WORDSIN:
            if self.s.startswith(w, self.i):
                self.i += len(w)
                return r'\text{%s}' % w + (self.tail() if self.i < len(self.s) else '')
        m = re.match(r'<_([PΠ])', self.s[self.i:])
        if m:
            self.i += m.end()
            return '<_{%s}' % SYM.get(m[1], m[1])
        if self.peek() in LONE and (self.i + 1 == len(self.s) or self.peek(1) in ',)'):
            self.i += 1
            return LONE[self.s[self.i - 1]]
        m = re.match(r'\d+( \d+)+(?=$)', self.s[self.i:])  # a cycle, (5 7)
        if m:
            self.i += m.end()
            self.vars += 1
            return m[0].replace(' ', r'\;')
        return self.expr()

    def tail(self):
        out = ''
        while True:
            save = self.i, self.vars
            m = re.match(r'( ?)(mod|[' + re.escape(''.join(OPS)) + r'])( ?)', self.s[self.i:])
            if not m or (m[2] == 'mod' and not (m[1] and m[3])) or (m[2] == '/' and (m[1] or m[3])) \
                    or bool(m[1]) != bool(m[3]) and m[2] != 'mod':
                return out
            self.i += m.end()
            if m[2] == 'mod' and s_article(self.s, self.i):
                self.i, self.vars = save
                return out
            try:
                t = self.run()
            except Fail:
                self.i, self.vars = save
                return out
            self.vars += 1
            out += (r'\ \mathrm{mod}\ ' if m[2] == 'mod' else OPS[m[2]]) + t

    def expr(self):
        pre = ''
        if self.peek() and self.peek() in PREFIX:
            m = re.match(r'(.)( ?)', self.s[self.i:])
            self.i += m.end()
            pre = OPS[m[1]]
            self.vars += 1
            if self.peek() and self.peek() in '−±':
                pre += OPS[self.peek()]
                self.i += 1
        return pre + self.run() + self.tail()

    def run(self):
        if self.peek() and self.peek() in '−±':
            c = self.peek()
            self.i += 1
            self.vars += 1
            return OPS[c] + self.run()
        out = self.atom()
        while True:
            save = self.i, self.vars
            m = SPACED.match(self.s, self.i - 3 if self.i >= 3 else 0)
            if m and m.end() == self.i + 1:
                self.i += 1
                out += r'\,'
            c = self.peek()
            if not c or not (c.isalnum() or c in '([{√|' or c in SYM):
                return out
            if c in '[|' :
                if c == '|' or not out.endswith(('F_{q}', 'F}_{r}', '(2', '2')):
                    return out
            try:
                out += self.atom()
            except Fail:
                self.i, self.vars = save
                return out

    def atom(self):
        s, c = self.s, self.peek()
        if not c:
            raise Fail
        if c.isdigit() and c not in SUP and c not in SUB:
            m = re.match(r'\d+(,\d{3})*(\.\d+)?', s[self.i:])
            self.i += m.end()
            return self.post(m[0].replace(',', '{,}'))
        if c in 'Σ∏':
            self.i += 1
            self.vars += 1
            base = self.post(r'\sum' if c == 'Σ' else r'\prod')
            if self.peek() == ' ':
                self.i += 1
            return base + ' ' + self.run()
        if c == '√':
            self.i += 1
            self.vars += 1
            return r'\sqrt{%s}' % (self.whole(self.balanced()) if self.peek() == '(' else self.atom())
        if c in SYM:
            self.i += 1
            self.vars += (c != '…')
            return self.post(SYM[c])
        if c in CLOSE:
            inner = self.whole(self.balanced())
            return self.post(TEXO[c] + inner + TEXC[c])
        if c == '|':
            j = s.find('|', self.i + 1)
            if j < 0:
                raise Fail
            inner = self.whole(s[self.i + 1:j])
            self.i = j + 1
            return '|' + inner + '|'
        m = re.match(r'[A-Za-z]+', s[self.i:])
        if not m:
            raise Fail
        w = m[0]
        if len(w) == 1 and w.isupper() and s[self.i + 1:self.i + 2] in set('0123456789'):
            raise Fail  # a label such as C46 or S8; indices are written with _ or ₀–₉
        if w in NAMES:
            if w == 'mod':
                raise Fail
            self.i += len(w)
            base = self.post((r'\%s' if w in TEXNAMES else r'\operatorname{%s}') % w)
            m = re.match(r' (?=log [A-Z]|([A-Za-z]|f_)(?![A-Za-z]))', s[self.i:])
            if w in ('max', 'log') and m:
                self.i += 1
                self.vars += 1
                return base + ' ' + self.atom()
            self.vars += 1 if (w == 'id' or self.peek() in '([{' and self.peek()) else 0
            return base
        if len(w) == 1 or w in PRODUCTS:
            after = s[self.i + len(w):self.i + len(w) + 2]
            if re.match(r"\.[A-Za-z]|[^\W\d_]", after) and after[0] not in SYM and after[0] not in SUB and after[0] not in SUP:
                raise Fail
            self.i += len(w)
            self.vars += 1
            if w == 'Z' and self.peek() == '/' or w == 'Q' and (self.peek() == '(' or s[:self.i].endswith('K/Q') or s[:self.i].endswith('(i)/Q') or s == 'K:Q' or s[:self.i].endswith('extension of Q')):
                w = r'\mathbb{%s}' % w
            return self.post(w)
        raise Fail

    def post(self, base):
        sub = sup = ''
        while True:
            c = self.peek()
            if c == '!':
                base += '!'
                self.i += 1
            elif c == '′':
                sup += r'\prime '
                self.i += 1
            elif c and c in SUB:
                while self.peek() and self.peek() in SUB:
                    sub += SUB[self.peek()]
                    self.i += 1
            elif c and c in SUP:
                self.vars += 1
                while self.peek() and self.peek() in SUP:
                    sup += SUP[self.peek()]
                    self.i += 1
            elif c == '_' and not sub:
                self.i += 1
                d = self.peek()
                m = re.match(r'[a-z][₀-₉]+(?:[a-z](?![A-Za-z_]))?|(?:[πστ]\([a-z]\))+|\d+|[a-z]{2}(?![A-Za-z_])|[A-Za-z]|[∅Πστ]', self.s[self.i:])
                if d in ('(', '{') and d:
                    inner = self.whole(self.balanced())
                    sub = r'\{%s\}' % inner if d == '{' else inner
                    if d == '(' and ',' in inner and base in ('r',):
                        sub = inner.replace(',\\ ', ',')
                elif m:
                    w = 'σ' if base == SYM['φ'] else m[0]
                    self.i += len(w)
                    sub = ''.join('_{%s}' % SUB[x] if x in SUB else SYM.get(x, x) for x in w)
                else:
                    raise Fail
            elif c == '^' and not sup:
                self.i += 1
                d = self.peek()
                m = re.match(r'\d+|[A-Za-z]|ℕ|ℓ|[α-ω]', self.s[self.i:])
                if d == '(':
                    sup = self.whole(self.balanced())
                elif m:
                    self.i += m.end()
                    sup = SYM.get(m[0], m[0])
                else:
                    raise Fail
                self.vars += 1
            else:
                break
        return base + ('_{%s}' % sub if sub else '') + ('^{%s}' % sup if sup else '')


def s_article(s, i):
    return bool(re.match(r'a [a-z]{2,}', s[i:]))


def article(s, i):
    """Is the letter at i an English article, or a list label such as (a)?"""
    if s[i] not in 'aA':
        return False
    rest = s[i + 1:]
    if re.match(r'ab\b', s[i:]):
        return False
    if re.match(r'a(?:[,.;:)]| (?:avoid|and|or|is|are|has|contains|determines|corresponds|reads|for|if|on)\b)', s[i:]):
        return False  # words and signs that follow the element a, never an article
    if re.match(r" ?[+−·=≠≡≢≤≥<>∈∣↦/^_²′₀-₉]|, b\b|\(|[A-Z]'", rest):
        return False
    return True


def tex_escape(t):
    t = re.sub(r'([&%$#_{}])', r'\\\1', t.replace('\\', r'\textbackslash '))
    t = t.replace('^', r'\^{}').replace('~', r'\~{}').replace('∎', r'\hfill$\blacksquare$')
    t = t.replace('<', r'\textless{}').replace('>', r'\textgreater{}')
    for c, r in {**SYM, **OPS, '∗': r'\ast', '⊥': r'\perp', '′': r"'", '√': r'\surd ',
                 '⇒': r'\Rightarrow', '⇐': r'\Leftarrow'}.items():
        if ord(c) > 127 and c in t and c != '…' and c != '·':
            t = t.replace(c, '$%s$' % r.strip())
            LEFT.append(c)
    t = re.sub(r'[%s]+' % ''.join(SUP), lambda m: '$^{%s}$' % ''.join(SUP[x] for x in m[0]), t)
    t = re.sub(r'[%s]+' % ''.join(SUB), lambda m: '$_{%s}$' % ''.join(SUB[x] for x in m[0]), t)
    return t.replace('·', r'\textperiodcentered{}')


LEFT = []
FOUND = []


# list labels, abbreviations, and the letter in "Part B" or "Appendix C"
LABEL = re.compile(r'\((?:[a-e]|i{1,3})\)|e\.g\.|i\.e\.|(?<=Part )[A-C]\b|(?<=Appendix )[A-D]\b')


def convert(s):
    out, text, i = [], '', 0
    while i < len(s):
        c, prev = s[i], s[i - 1] if i else ' '
        start = not (prev.isalnum() or prev in "'’_") or not (c.isalnum())
        if c == '-' or (prev == '-' and c.isalpha()):
            start = False
        m = LABEL.match(s, i)
        if m and not prev.isalnum():
            text += m[0]
            i = m.end()
            continue
        if s.startswith('p. ', i) and s[i + 3:i + 4].isdigit() and not prev.isalnum():
            start = False
        if start and not (c in 'aA' and article(s, i)) and (c.isalnum() or c in SYM or c in CLOSE or c in PREFIX or c in '|√∏Σ'):
            m = Math(s)
            m.i = i
            try:
                t = m.expr()
                nxt = s[m.i:m.i + 1]
                bad = nxt.isalpha() or (nxt == '-' and s[i:m.i].isdigit())
                if m.vars and not bad:
                    out.append(tex_escape(text) + r'\(' + t.strip() + r'\)')
                    FOUND.append((s[i:m.i], t))
                    text, i = '', m.i
                    continue
            except (Fail, RecursionError):
                pass
            if c.isalnum():  # step over the whole word or number
                w = re.match(r'[^\W_]+', s[i:])[0]
                text += w
                i += len(w)
                continue
        text += c
        i += 1
    return ''.join(out) + tex_escape(text)


def inlines(xs):
    out, buf = [], ''

    def flush():
        nonlocal buf
        if buf:
            out.append({'t': 'RawInline', 'c': ['latex', convert(re.sub(r'"([^"]*)"', r'“\1”', buf))]})
            buf = ''
    for x in xs:
        t = x['t']
        if t == 'Str':
            buf += x['c']
        elif t in ('Space', 'SoftBreak'):
            buf += ' '
        else:
            flush()
            if t in ('Emph', 'Strong'):
                x = {'t': t, 'c': inlines(x['c'])}
            elif t == 'Link':
                x = {'t': t, 'c': [x['c'][0], inlines(x['c'][1]), x['c'][2]]}
            out.append(x)
    flush()
    return out


def raw(s):
    return {'t': 'RawBlock', 'c': ['latex', s]}


def plain(xs):
    return ''.join(x['c'] if x['t'] == 'Str' else ' ' if x['t'] in ('Space', 'SoftBreak') else
                   plain(x['c']) if x['t'] in ('Emph', 'Strong') else '' for x in xs)


BOX = re.compile(r'(Theorem|Lemma|Corollary|Proposition|Conjecture|Question)\b')
# numbers written in the headings of the note: LaTeX sets its own, which are the same
NUMBER = re.compile(r'(\d+(\.\d+)*\.?|[A-D]\.\d+) +|Appendix [A-D]: ')
state = {'sec': ''}


def para(b):
    xs = b['c']
    if xs and xs[0]['t'] == 'Strong' and b['t'] == 'Para':
        title, rest = xs[0], xs[1:]
        while rest and rest[0]['t'] == 'Space':
            rest = rest[1:]
        if BOX.match(plain(title['c'])):
            name = ''.join(y['c'][1] for y in inlines(title['c']) if y['t'] == 'RawInline').rstrip('.')
            toc = r'\phantomsection\addcontentsline{toc}{subsection}{%s}' % name
            return [raw(toc + '\n' + r'\begin{statement}'), {'t': 'Para', 'c': inlines(xs)}, raw(r'\end{statement}')]
        head = ''.join(y['c'][1] for y in inlines(title['c']) if y['t'] == 'RawInline').rstrip('.')
        tag = []
        if rest and rest[0]['t'] == 'Emph' and state['sec'] == 'Implications':
            tag = [rest[0]]
            rest = rest[1:]
        return [raw(r'\runhead{%s}' % head), {'t': 'Para', 'c': inlines(tag + rest)}]
    if xs and xs[0]['t'] == 'Emph' and b['t'] == 'Para':
        lead = plain(xs[0]['c'])
        if re.match(r'(Step \d[:.]|Idea|Dictionary|Claim|Proof)', lead):
            em = {'t': 'Strong', 'c': xs[0]['c']} if not lead.startswith('Proof') else xs[0]
            body = {'t': 'Para', 'c': inlines([em] + xs[1:])}
            if lead.startswith('Claim'):
                return [raw(r'\begin{statement}'), body, raw(r'\end{statement}')]
            return [raw(r'\stepgap')] * lead.startswith('Step') + [body]
    if plain(xs).startswith('(∗)'):
        return [raw(r'\begin{statement}'), {'t': 'Para', 'c': inlines(xs)}, raw(r'\end{statement}')]
    return [{'t': b['t'], 'c': inlines(xs)}]


def unnumbered(xs):
    m = NUMBER.match(plain(xs))
    n = len(m[0]) if m else 0
    xs = list(xs)
    while n > 0:  # the number is made of whole words and spaces
        n -= len(plain(xs[:1]))
        xs = xs[1:]
    return xs


def blocks(bs):
    out = []
    for b in bs:
        t = b['t']
        if t == 'Header':
            state['sec'] = plain(b['c'][2])
            if b['c'][0] == 1:
                continue
            head = plain(b['c'][2])
            if head.startswith('Appendix A: '):
                out.append(raw(r'\appendix'))
            xs = unnumbered(b['c'][2])
            text = ''.join(x['c'][1] for x in inlines(xs) if x['t'] == 'RawInline')
            mark = re.sub(r'([&%$#_{}])', r'\\\1', plain(xs))  # the PDF bookmark is plain text
            if head == 'References':
                out.append(raw(r'\phantomsection\addcontentsline{toc}{section}{References}\section*{References}'))
                continue
            out.append(raw(r'\%ssection{\texorpdfstring{%s}{%s}}' % ('sub' * (b['c'][0] - 2), text, mark)))
        elif state['sec'] == 'References':
            out.append(refs(b))
        elif t in ('Para', 'Plain'):
            out += para(b)
        elif t == 'BulletList':
            out.append({'t': t, 'c': [blocks(i) for i in b['c']]})
        elif t == 'OrderedList':
            out.append({'t': t, 'c': [b['c'][0], [listitem(i) for i in b['c'][1]]]})
        elif t == 'CodeBlock':
            out.append(raw('\\[\n%s\n\\]' % b['c'][1]))
        elif t == 'Table':
            out += table(b)
        else:
            out.append(b)
    return out


def listitem(bs):
    return [{'t': 'Para' if b['t'] == 'Para' else b['t'], 'c': inlines(b['c'])} if b['t'] in ('Para', 'Plain')
            else blocks([b])[0] for b in bs]


def refs(b):
    """References keep their text as it is: no mathematics is looked for."""
    def walk(x):
        if isinstance(x, list):
            return [walk(y) for y in x]
        if isinstance(x, dict):
            if x.get('t') == 'Str':
                t = x['c']
                return {'t': 'RawInline', 'c': ['latex', tex_escape(t)]} if any(
                    k in t for k in '²≠−αβ') else x
            return {k: walk(v) for k, v in x.items()}
        return x
    return walk(b)


WIDTHS = {2: (0.20, 0.70), 3: (0.24, 0.26, 0.40), 5: (0.20, 0.20, 0.12, 0.15, 0.16),
          6: (0.13, 0.06, 0.15, 0.21, 0.13, 0.135)}


def table(b):
    attr, cap, spec, head, bodies, foot = b['c']
    rows = [r for r in head[1]] + [r for bd in bodies for r in bd[3]]
    n = len(spec)
    lines = []
    for k, r in enumerate(rows):
        cells = []
        for c in r[1]:
            doc = {'pandoc-api-version': API, 'meta': {}, 'blocks': [
                {'t': 'Plain', 'c': inlines(x['c'])} for x in c[4]]}
            p = subprocess.run(['pandoc', '-f', 'json', '-t', 'latex', '--wrap=none'], input=json.dumps(doc),
                               capture_output=True, text=True, check=True)
            t = p.stdout.strip()
            cells.append(r'\textbf{%s}' % t if k == 0 else t)
        lines.append(' & '.join(cells) + r' \\' + (r' \midrule\endhead' if k == 0 else r' \addlinespace'))
    cols = ''.join(r'>{\raggedright\arraybackslash}p{%.3f\linewidth}' % w for w in WIDTHS[n])
    return [raw('{\\small\\begin{longtable}{%s}\n\\toprule\n%s\n\\bottomrule\n\\end{longtable}}'
                % (cols, '\n'.join(lines)))]


TEMPLATE = r'''\documentclass[11pt]{article}
\usepackage[letterpaper,left=1.05in,right=1.75in,top=1in,bottom=1in,marginparwidth=1.3in]{geometry}
\usepackage{amsmath,amssymb,fontspec,xcolor,longtable,booktabs,array,enumitem,lineno,microtype}
\usepackage[most]{tcolorbox}
\usepackage{titlesec}
\usepackage[hidelinks,colorlinks,linkcolor=blue!45!black,urlcolor=blue!45!black]{hyperref}
\usepackage{xurl}
\setlength{\parindent}{0pt}\setlength{\parskip}{7pt plus 2pt}\linespread{1.1}
\emergencystretch=3em\raggedbottom
\setlist{itemsep=4pt,parsep=2pt,topsep=3pt}
\titleformat{\section}{\Large\bfseries}{\thesection}{0.7em}{}
\titleformat{\subsection}{\large\bfseries}{\thesubsection}{0.7em}{}
\newcommand{\runhead}[1]{\pagebreak[2]\vspace{9pt}\phantomsection\addcontentsline{toc}{subsection}{#1}%
  {\large\bfseries\color{blue!35!black}#1\par}\nopagebreak\vspace{-2pt}}
\newcommand{\stepgap}{\pagebreak[1]\vspace{8pt}}
\newtcolorbox{statement}{enhanced,colback=blue!4,colframe=blue!4,borderline west={2.5pt}{0pt}{blue!45!black},
  sharp corners,left=9pt,right=8pt,top=5pt,bottom=5pt,before skip=9pt,after skip=9pt}
\providecommand{\tightlist}{}
\newcommand{\pandocbounded}[1]{#1}
\renewcommand{\linenumberfont}{\normalfont\tiny\sffamily\color{gray}}
\begin{document}
\begin{center}{\LARGE\bfseries Partial Addition and Multiplicative Symmetry\par}\vspace{6pt}
{Aaron \quad$\cdot$\quad 3 December 2026\par}\vspace{3pt}
{\small\color{gray}Reading copy, generated from \texttt{note/partial-addition-symmetry.md}%VERSION%\par}\end{center}
\setcounter{tocdepth}{2}{\footnotesize\linespread{0.92}\selectfont\setlength{\parskip}{0pt}\tableofcontents}\vspace{1em}
\linenumbers
%BODY%
\end{document}
'''


def main():
    global API
    src = open(BASE + '.md').read()
    p = subprocess.run(['pandoc', '-f', 'gfm-tex_math_dollars', '-t', 'json'], input=src, capture_output=True,
                       text=True, check=True)
    doc = json.loads(p.stdout)
    API = doc['pandoc-api-version']
    bs = doc['blocks']
    bs = [b for k, b in enumerate(bs) if k != 1]  # the byline, set in the title block
    doc['blocks'] = blocks(bs)
    p = subprocess.run(['pandoc', '-f', 'json', '-t', 'latex', '--wrap=none'], input=json.dumps(doc),
                       capture_output=True, text=True, check=True)
    git = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=NOTE, capture_output=True, text=True)
    ver = ', commit ' + git.stdout.strip() if git.returncode == 0 else ''
    open(BASE + '.tex', 'w').write(TEMPLATE.replace('%BODY%', p.stdout).replace('%VERSION%', ver))
    if '--debug' in sys.argv:
        for a, t in dict(FOUND).items():
            print(a, ' => ', t)
        print('LEFT', sorted(set(LEFT)), len(LEFT))
    p = subprocess.run(['tectonic', '-X', 'compile', BASE + '.tex'], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, errors='replace')
    print(p.stdout, end='')
    missing = sorted(set(re.findall(r'could not represent character "(.)"', p.stdout)))
    if missing:  # TeX only warns, and the character is then absent from the PDF
        sys.exit('characters missing from the PDF, add them to SYM: ' + ' '.join(missing))
    p.check_returncode()


if __name__ == '__main__':
    main()
