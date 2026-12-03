"""Verifica no código as 5 regras de design para sistema web e os anti-padrões
mais comuns de interface feita por IA (avisos "AP").

Uso:
    python ferramentas/verificar_design.py [caminhos...] [--avisos]

Sem caminho, verifica a pasta atual. Sai com código 1 se houver erro
(bom para CI). Com --avisos, mostra tudo mas sai com 0.

Não precisa instalar nada (Python 3.8+).
"""
import argparse
import os
import re
import sys
from collections import defaultdict

EXTENSOES = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"}
IGNORAR = {"node_modules", "dist", "build", ".git", "vendor", ".next", ".nuxt", "coverage", "out"}

PX_PERMITIDOS = {0, 1, 2, 4}
PROP_ESPACO = re.compile(
    r"(?<![\w-])(margin|padding|gap|row-gap|column-gap)(-(top|right|bottom|left|inline|block)(-(start|end))?)?\s*:\s*([^;}{]+)",
    re.I,
)
PX = re.compile(r"(-?\d+(?:\.\d+)?)px")
TW_ESPACO = re.compile(r"(?<![\w:-])-?(?:[a-z]+:)*(p|px|py|pt|pr|pb|pl|ps|pe|m|mx|my|mt|mr|mb|ml|ms|me|gap|gap-x|gap-y|space-x|space-y)-(\d+(?:\.5)?)(?![\w.\[/])")
TW_DURACAO = re.compile(r"(?<![\w-])duration-(\d+)(?![\w])")
TRANSICAO = re.compile(r"(?<![\w-])(transition(?:-duration)?|animation(?:-duration)?)\s*:\s*([^;}{]+)", re.I)
TRANSICAO_PROP = re.compile(r"(?<![\w-])transition(?:-property)?\s*:\s*([^;}{]+)", re.I)
TEMPO = re.compile(r"(\d*\.?\d+)(ms|s)\b")
PROPS_RUINS = {"width", "height", "top", "left", "right", "bottom", "margin", "padding", "all"}
BOTAO = re.compile(r"<button\b[^>]*>([^<{}]*)</button>", re.I | re.S)
CLASSE = re.compile(r'class(?:Name)?\s*=\s*["\']([^"\']+)["\']')
REDUCED = re.compile(r"prefers-reduced-motion|motion-reduce:|motion-safe:")
BLOCO_REDUCED = re.compile(r"@media[^{]*prefers-reduced-motion[^{]*\{", re.I)
HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
GRADIENTE = re.compile(r"(?:linear|radial|conic)-gradient\(([^;{}]+)", re.I)
SOMBRA = re.compile(r"box-shadow\s*:\s*([^;{}]+)", re.I)
FONTE = re.compile(r"font-family\s*:\s*([^;{}]+)", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2728]")
TEXTO_TAG = re.compile(r"<(h[1-3]|button|a)\b[^>]*>(.*?)</\1>", re.I | re.S)
GENERICO = re.compile(r"lorem ipsum|welcome to our platform|transforme seu (neg[oó]cio|espa[cç]o)|lev(?:e|ar) seu .{0,30}ao pr[oó]ximo n[ií]vel|solu[cç][oõ]es completas", re.I)


def faixas_reduced(texto):
    """Trechos dentro de @media (prefers-reduced-motion ...) { ... }: lá, 1ms é o certo."""
    faixas = []
    for m in BLOCO_REDUCED.finditer(texto):
        nivel, i = 1, m.end()
        while i < len(texto) and nivel:
            nivel += {"{": 1, "}": -1}.get(texto[i], 0)
            i += 1
        faixas.append((m.start(), i))
    return faixas


def matiz(hexa):
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    if mx == mn:
        return None, 0
    d = mx - mn
    if mx == r:
        hue = (60 * ((g - b) / d) + 360) % 360
    elif mx == g:
        hue = 60 * ((b - r) / d) + 120
    else:
        hue = 60 * ((r - g) / d) + 240
    return hue, d / mx


class Achados:
    def __init__(self):
        self.itens = []  # (nivel, regra, arquivo, linha, msg)

    def add(self, nivel, regra, arquivo, linha, msg):
        self.itens.append((nivel, regra, arquivo, linha, msg))


def linha_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def arquivos(caminhos):
    for c in caminhos:
        if os.path.isfile(c):
            yield c
            continue
        for raiz, dirs, nomes in os.walk(c):
            dirs[:] = [d for d in dirs if d not in IGNORAR]
            for n in nomes:
                if os.path.splitext(n)[1].lower() in EXTENSOES:
                    yield os.path.join(raiz, n)


def em_ms(valor, unidade):
    v = float(valor)
    return v * 1000 if unidade == "s" else v


def verificar_arquivo(caminho, texto, a, estado):
    ext = os.path.splitext(caminho)[1].lower()
    tem_css = ext in {".css", ".scss", ".sass", ".less", ".html", ".htm", ".vue", ".svelte"} or "style" in texto

    # R3: px fora da grade de 8
    if tem_css:
        for m in PROP_ESPACO.finditer(texto):
            for p in PX.finditer(m.group(6)):
                v = abs(float(p.group(1)))
                if v not in PX_PERMITIDOS and v % 8 != 0:
                    a.add("erro", "R3", caminho, linha_de(texto, m.start()),
                          f"{m.group(1)}{m.group(2) or ''}: {p.group(0)} não é múltiplo de 8 (use 8, 16, 24, 32…)")

    # R3: Tailwind com passo ímpar (cada passo = 4px)
    for m in TW_ESPACO.finditer(texto):
        passo = m.group(2)
        if passo in {"0", "0.5", "1", "px"}:
            continue
        if "." in passo or int(passo) % 2 != 0:
            a.add("erro", "R3", caminho, linha_de(texto, m.start()),
                  f"classe {m.group(0).strip()}: passo {passo} = {float(passo) * 4:g}px, fora da grade de 8 (use passo par)")

    # R3: Tailwind com valor arbitrário em px (p-[13px])
    for m in re.finditer(r"(?<![\w-])(?:[a-z]+:)*(p[xytrblse]?|m[xytrblse]?|gap(?:-[xy])?|space-[xy])-\[(-?\d+(?:\.\d+)?)px\]", texto):
        v = abs(float(m.group(2)))
        if v not in PX_PERMITIDOS and v % 8 != 0:
            a.add("erro", "R3", caminho, linha_de(texto, m.start()),
                  f"classe {m.group(0)}: {m.group(2)}px fora da grade de 8")

    # R5: duração e propriedade das transições
    reduzido = faixas_reduced(texto)
    for m in TRANSICAO.finditer(texto):
        estado["tem_transicao"] = True
        if any(a0 <= m.start() < a1 for a0, a1 in reduzido):
            continue
        for t in TEMPO.finditer(m.group(2)):
            ms = em_ms(t.group(1), t.group(2))
            if ms and not 150 <= ms <= 250:
                a.add("erro", "R5", caminho, linha_de(texto, m.start()),
                      f"{m.group(1)}: {t.group(0)} fora de 150–250ms")
            break  # só a primeira duração de cada declaração
        if m.group(1).lower().startswith("animation") and re.search(r"\binfinite\b", m.group(2)):
            a.add("aviso", "R5", caminho, linha_de(texto, m.start()),
                  "animação em loop (infinite): só para indicar carregamento, nunca decorativa")
    for m in TRANSICAO_PROP.finditer(texto):
        props = {p.strip().split()[0].lower() for p in m.group(1).split(",") if p.strip()}
        ruins = props & PROPS_RUINS
        if ruins:
            a.add("erro", "R5", caminho, linha_de(texto, m.start()),
                  f"transição em {', '.join(sorted(ruins))}: anime só opacity, transform e cor")
    for m in re.finditer(r"(?<![\w-])animate-(spin|ping|pulse|bounce)(?![\w-])", texto):
        a.add("aviso", "R5", caminho, linha_de(texto, m.start()),
              f"classe animate-{m.group(1)} é loop: só para carregamento")
    for m in TW_DURACAO.finditer(texto):
        estado["tem_transicao"] = True
        if int(m.group(1)) not in (150, 200, 250):
            a.add("erro", "R5", caminho, linha_de(texto, m.start()),
                  f"classe duration-{m.group(1)} fora de 150/200/250")
    if REDUCED.search(texto):
        estado["tem_reduced"] = True

    # R4: rótulos de botão
    for m in BOTAO.finditer(texto):
        rotulo = " ".join(m.group(1).split())
        if not rotulo:
            continue
        palavras = rotulo.split()
        if re.search(r"clique aqui|click here", rotulo, re.I):
            a.add("erro", "R4", caminho, linha_de(texto, m.start()), f'botão "{rotulo}": diga a ação, não "clique aqui"')
        elif len(palavras) > 3:
            a.add("erro", "R4", caminho, linha_de(texto, m.start()),
                  f'botão "{rotulo}": {len(palavras)} palavras, use até 3 (verbo primeiro)')

    # AP: anti-padrões de interface feita por IA (avisos; o DESIGN.md do projeto pode justificar)
    if tem_css:
        for m in GRADIENTE.finditer(texto):
            for h in HEX.finditer(m.group(1)):
                hue, sat = matiz(h.group(0))
                if hue is not None and 230 <= hue <= 300 and sat > 0.3:
                    a.add("aviso", "AP", caminho, linha_de(texto, m.start()), "gradiente roxo/azul: o vício nº 1 de interface feita por IA")
                    break
        for m in re.finditer(r"backdrop-filter\s*:\s*[^;{}]*blur", texto, re.I):
            a.add("aviso", "AP", caminho, linha_de(texto, m.start()), "efeito de vidro (backdrop-filter: blur): prefira superfície opaca")
        for m in SOMBRA.finditer(texto):
            for camada in re.split(r",(?![^(]*\))", m.group(1)):
                px = [float(x) for x in re.findall(r"(?<![\w.#-])(-?\d+(?:\.\d+)?)(?:px)?(?=\s|$)", camada.strip())]
                if len(px) >= 3 and px[2] >= 40:
                    break
            else:
                continue
            if True:
                a.add("aviso", "AP", caminho, linha_de(texto, m.start()), f"sombra com desfoque de {px[2]:g}px: use borda fina ou espaçamento")
        for m in FONTE.finditer(texto):
            primeira = m.group(1).split(",")[0].strip().strip("'\"").lower()
            if primeira in {"inter", "system-ui", "-apple-system"}:
                a.add("aviso", "AP", caminho, linha_de(texto, m.start()), f"fonte padrão ({primeira}): confirme no DESIGN.md por que ela combina com o projeto")
    for m in TEXTO_TAG.finditer(texto):
        if EMOJI.search(m.group(2)):
            a.add("aviso", "AP", caminho, linha_de(texto, m.start()), f"emoji em <{m.group(1).lower()}>: use tipografia, não emoji")
    for m in GENERICO.finditer(texto):
        a.add("aviso", "AP", caminho, linha_de(texto, m.start()), f'texto genérico "{m.group(0)}": escreva algo específico do projeto')

    # R1: muitos botões com a mesma classe de destaque
    contagem = defaultdict(list)
    for m in CLASSE.finditer(texto):
        for c in m.group(1).split():
            if re.fullmatch(r"(btn-?primary|btn--primary|button-primary|primary|primario|btn-primario|bg-(?:primary|accent|destaque)(?:-\d+)?)", c, re.I):
                contagem[c].append(linha_de(texto, m.start()))
    for c, linhas in contagem.items():
        if len(linhas) > 3:
            a.add("aviso", "R1", caminho, linhas[0],
                  f'{len(linhas)} elementos com a classe de destaque "{c}" neste arquivo: deixe uma ação principal por tela ou bloco')


def main():
    ap = argparse.ArgumentParser(description="Verifica as 5 regras de design para sistema web e anti-padrões de IA.")
    ap.add_argument("caminhos", nargs="*", default=["."])
    ap.add_argument("--avisos", action="store_true", help="não falha (código de saída 0) mesmo com erros")
    args = ap.parse_args()

    a = Achados()
    estado = {"tem_transicao": False, "tem_reduced": False}
    total = 0
    for f in arquivos(args.caminhos):
        try:
            texto = open(f, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        total += 1
        verificar_arquivo(f, texto, a, estado)

    if estado["tem_transicao"] and not estado["tem_reduced"]:
        a.add("aviso", "R5", "(projeto)", 0, "há transições, mas nenhum prefers-reduced-motion / motion-reduce:")

    nomes = {"AP": "Anti-padrões de IA", "R1": "Menos design", "R2": "Cores 60-30-10", "R3": "Espaçamento 8px", "R4": "Rótulos curtos", "R5": "Animações"}
    for nivel, regra, arq, linha, msg in sorted(a.itens, key=lambda x: (x[2], x[3])):
        onde = f"{arq}:{linha}" if linha else arq
        print(f"{'ERRO ' if nivel == 'erro' else 'aviso'} [{regra}] {onde}  {msg}")

    erros = sum(1 for i in a.itens if i[0] == "erro")
    avisos = len(a.itens) - erros
    print()
    print(f"{total} arquivos · {erros} erros · {avisos} avisos")
    por_regra = defaultdict(int)
    for i in a.itens:
        por_regra[i[1]] += 1
    for r in sorted(por_regra):
        print(f"  {r} {nomes[r]}: {por_regra[r]}")
    print("  R2 Cores 60-30-10: meça um print com ferramentas/medir_cores.py e ferramentas/contraste.py")
    return 1 if erros and not args.avisos else 0


if __name__ == "__main__":
    sys.exit(main())
