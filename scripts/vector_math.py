"""Conservative LaTeX recovery by matching PDF vector glyphs to MathJax SVG outlines."""
from collections import defaultdict
from dataclasses import dataclass
import re
import tarfile
import unicodedata

GREEK = dict(zip(
    "αβγδεζηθικλμνξοπρστυφχψωϵϑϕϱϖΓΔΘΛΞΠΣΥΦΨΩ",
    r"\alpha \beta \gamma \delta \varepsilon \zeta \eta \theta \iota \kappa \lambda \mu \nu \xi o \pi \rho \sigma \tau \upsilon \varphi \chi \psi \omega \epsilon \vartheta \phi \varrho \varpi \Gamma \Delta \Theta \Lambda \Xi \Pi \Sigma \Upsilon \Phi \Psi \Omega".split(),
))
SYMBOLS = dict(zip(
    "−±∓×÷·⋅≤≥≠≈≃≡→←⇒⇔∞′ʹ∗∈∉∂∇∑∏∫∝…⋯∣‖°",
    r"- \pm \mp \times \div \cdot \cdot \le \ge \ne \approx \simeq \equiv \to \leftarrow \Rightarrow \Leftrightarrow \infty \prime \prime \ast \in \notin \partial \nabla \sum \prod \int \propto \ldots \cdots \mid \| \circ".split(),
))


def svg_segments(path):
    tokens = iter(re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", "M" + path))
    result = []
    start = pos = (0, 0)
    previous = None
    for cmd in tokens:
        if cmd == "M":
            if pos != start:
                result.append(("l", pos, start))
            start = pos = float(next(tokens)), float(next(tokens))
            previous = None
            continue
        if cmd in ("Q", "T", "C"):
            if cmd == "C":
                c1 = float(next(tokens)), float(next(tokens))
                c2 = float(next(tokens)), float(next(tokens))
                end = float(next(tokens)), float(next(tokens))
                previous = None
            else:
                control = ((float(next(tokens)), float(next(tokens))) if cmd == "Q"
                           else tuple(2 * a - b for a, b in zip(pos, previous or pos)))
                end = float(next(tokens)), float(next(tokens))
                c1 = tuple((a + 2 * b) / 3 for a, b in zip(pos, control))
                c2 = tuple((a + 2 * b) / 3 for a, b in zip(end, control))
                previous = control
            result.append(("c", pos, c1, c2, end))
        else:
            if cmd == "L":
                end = float(next(tokens)), float(next(tokens))
            elif cmd == "H":
                end = float(next(tokens)), pos[1]
            elif cmd == "V":
                end = pos[0], float(next(tokens))
            elif cmd == "Z":
                end = start
            else:
                raise ValueError(cmd)
            if end != pos:
                result.append(("l", pos, end))
            previous = None
        pos = end
    if start != pos:
        result.append(("l", pos, start))
    return result


def signature(items, flip=False):
    points, ops = [], []
    for op, *coords in items:
        if op not in ("l", "c"):
            raise ValueError(op)
        ops.append(op)
        points.extend((x, -y if flip else y) for x, y in coords)
    x_min = min(x for x, _ in points)
    y_min = min(y for _, y in points)
    size = max(max(x for x, _ in points) - x_min, max(y for _, y in points) - y_min)
    coordinates = tuple((x - x_min) / size for x, _ in points) + tuple((y - y_min) / size for _, y in points)
    return tuple(ops), coordinates, size, y_min


def symbol(code, font):
    glyph = chr(code)
    latin = unicodedata.normalize("NFKC", glyph)
    description = unicodedata.name(glyph, "")
    if glyph in GREEK:
        return GREEK[glyph]
    if glyph in SYMBOLS:
        return SYMBOLS[glyph]
    if glyph in r"0123456789()+-=.,:/[]< >!|" and glyph != " ":
        return glyph
    if glyph in "{}%#":
        return "\\" + glyph
    if latin in GREEK:
        base = GREEK[latin]
    elif re.fullmatch(r"[A-Za-z]", latin):
        base = latin
    else:
        return None
    if font == "normal" and not description.startswith("MATHEMATICAL"):
        return r"\mathrm{" + base + "}" if latin.isascii() else base
    if "BOLD" in description or font.startswith("bold"):
        return r"\boldsymbol{" + base + "}"
    if "DOUBLE-STRUCK" in description or font == "double-struck":
        return r"\mathbb{" + base + "}"
    if "SCRIPT" in description or font == "script":
        return r"\mathcal{" + base + "}"
    if "ITALIC" in description or "italic" in font or font == "tex-mathit":
        return base
    return None


@dataclass(frozen=True)
class Match:
    latex: str
    scale: float
    baseline: float
    priority: int


@dataclass
class Token:
    box: object
    choices: list[Match]


class VectorMath:
    def __init__(self, archive):
        self.font_shapes = defaultdict(list)
        with tarfile.open(archive) as fonts:
            for file in fonts:
                if "/output/svg/fonts/tex/" not in file.name or not file.name.endswith(".js"):
                    continue
                font = file.name.rsplit("/", 1)[-1][:-3]
                definitions = fonts.extractfile(file).read().decode("utf-8")
                for code, path in re.findall(r"0x([0-9A-Fa-f]+): '([^']+)'", definitions):
                    code = int(code, 16)
                    latex = symbol(code, font)
                    if latex is None:
                        continue
                    try:
                        ops, offsets, size, y = signature(svg_segments(path), flip=True)
                    except (ValueError, StopIteration, ZeroDivisionError):
                        continue
                    # Prefer ASCII/standard mathematical Unicode when identical outlines are aliases.
                    priority = 0 if code < 128 else 1 if font == "normal" else 2
                    self.font_shapes[ops].append((offsets, size, y, latex, priority))

    def match(self, item):
        try:
            ops, offsets, size, y = signature(item["items"])
        except (ValueError, ZeroDivisionError):
            return []
        matches = []
        for reference, glyph_size, glyph_y, latex, priority in self.font_shapes.get(ops, ()):
            if max(abs(a - b) for a, b in zip(offsets, reference)) < 0.00018:
                scale = size / glyph_size
                matches.append(Match(latex, scale, y - glyph_y * scale, priority))
        return matches

    def transcribe(self, drawings):
        tokens, bars = [], []
        for item in drawings:
            if item["type"] == "fs":
                matches = self.match(item)
                if not matches:
                    return None
                tokens.append(Token(item["rect"], matches))
            elif item["type"] == "f" and item["rect"].height <= 1.5 and len(item["items"]) == 1:
                bars.append(item["rect"])
            else:
                return None
        for bar in sorted(bars, key=lambda b: b.width):
            in_column = [token for token in tokens if bar.x0 - 0.8 <= token.box.x0 and token.box.x1 <= bar.x1 + 0.8]
            upper = [token for token in in_column if 0 <= bar.y0 - token.box.y1 <= 17]
            lower = [token for token in in_column if 0 <= token.box.y0 - bar.y1 <= 17]
            top, bottom = linear(upper), linear(lower)
            if not top or not bottom or abs(top.scale - bottom.scale) > 0.001:
                return None
            joined = bar
            for token in upper + lower:
                joined = joined | token.box
                tokens.remove(token)
            latex = r"\frac{" + top.latex + "}{" + bottom.latex + "}"
            options = [
                Match(latex, scale, (bar.y0 + bar.y1) / 2 + 250 * scale, 0)
                for scale in (top.scale, top.scale / 0.707)
            ]
            tokens.append(Token(joined, options))
        return linear(tokens)


def linear(tokens):
    if not tokens:
        return None
    tokens = sorted(tokens, key=lambda item: (item.box.x0, item.box.y0))
    choices = [glyph for token in tokens for glyph in token.choices]
    # The fraction may have display or inline sizing. Test the measured baseline/scale pairs.
    largest = max(glyph.scale for glyph in choices)
    candidates = sorted({(round(g.baseline, 2), round(g.scale, 5)) for g in choices if g.scale >= 0.70 * largest})
    answers = []
    for base, maximum in candidates:
        atoms = []
        invalid = False
        for token in tokens:
            same_line = [g for g in token.choices if abs(g.baseline - base) < 1.15 and abs(g.scale / maximum - 1) < 0.052]
            if same_line:
                selected = min(same_line, key=lambda g: (g.priority, abs(g.baseline - base), g.latex))
                if atoms and token.box.x0 < atoms[-1][3].box.x0 + 0.05:
                    invalid = True
                    break
                atoms.append([selected.latex, [], [], token])
                continue
            scripts = [
                g for g in token.choices if 0.65 < g.scale / maximum < 0.77
                and 1.35 < abs(g.baseline - base) < 13
            ]
            if not atoms or not scripts or token.box.x0 < atoms[-1][3].box.x1 - 2:
                invalid = True
                break
            selected = min(scripts, key=lambda g: (g.priority, abs(g.scale / maximum - 0.707), g.latex))
            atoms[-1][1 if selected.baseline < base else 2].append(selected)
        if invalid or not atoms:
            continue
        parts = []
        if any(len(s) > 1 and max(g.baseline for g in s) - min(g.baseline for g in s) > 1.0 for atom in atoms for s in atom[1:3]):
            continue
        for value, superscript, subscript, _ in atoms:
            parts.append(value)
            for marker, glyphs in (("_", subscript), ("^", superscript)):
                if glyphs:
                    parts.append(marker + "{" + " ".join(g.latex for g in glyphs) + "}")
        latex = " ".join(parts)
        latex = re.sub(r"(?:\\mathrm\{[A-Za-z]\}(?: |$)){2,}",
                       lambda m: r"\mathrm{" + "".join(re.findall(r"\{([A-Za-z])\}", m.group())) + "} ", latex)
        answers.append((len(atoms), Match(latex.strip(), maximum, base, 0)))
    if not answers:
        return None
    most_atoms = max(count for count, _ in answers)
    best = [answer for count, answer in answers if count == most_atoms]
    if len({answer.latex for answer in best}) == 1:
        return min(best, key=lambda answer: answer.scale)
    return None
