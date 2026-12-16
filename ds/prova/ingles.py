"""A versão em inglês do site, em en/.

Gera a Home e os casos com os mesmos geradores da versão em português
(home.py e caso.py), com `comum.IDIOMA` em "en" e os assets um nível acima,
e depois troca o texto. A tradução mora em ds/prova/textos_en.py, um par
por trecho, com o trecho em português exatamente como sai no HTML. Onde
o inglês pede outra forma que a troca de texto não alcança, como tirar uma
palavra do hero, entra um ajuste em TRECHOS, aplicado sobre o inglês pronto.

O texto em português continua mandando. Se um trecho muda em português e a
tradução não acompanha, o gerador para e lista o que falta, com o trecho
novo. Mudou o texto, atualize a tradução no textos_en.py e rode de novo.

Uso
  python3 ds/prova/ingles.py            escreve en/*.html
  python3 ds/prova/ingles.py --faltando lista só o que não tem tradução
"""
import re
import sys
from pathlib import Path

import comum as c

c.IDIOMA = "en"

import caso  # noqa: E402
import home  # noqa: E402
from textos_en import TEXTOS, MESMOS, TRECHOS  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
PASTA = RAIZ / "en"
PRE = "../"

# Etiquetas, comentários, scripts e estilos ficam como estão. O texto
# entre eles é o que se traduz.
PEDACOS = re.compile(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", re.S)
ATRIBUTOS = re.compile(r'\b(aria-label|alt|title|content)="([^"]+)"')
LETRA = re.compile(r"[A-Za-zÀ-ÿ]")

# Palavra curta de ligação não termina linha. Em inglês ela se amarra à
# seguinte com espaço rígido, como no português.
CURTAS = ("a", "an", "the", "of", "to", "in", "on", "at", "by", "for", "and", "or", "with",
          "from", "as", "is", "it", "its", "we", "our", "my", "no", "not", "into", "per", "via", "so", "but")
AMARRA = re.compile(r"(?<![\w&;])(" + "|".join(CURTAS) + r") (?=\S)", re.I)


def amarra(texto):
    return AMARRA.sub(lambda m: m.group(1) + "&nbsp;", texto)


def traduz_texto(nucleo, faltando, no_titulo=False):
    if nucleo in TEXTOS:
        en = TEXTOS[nucleo]
        return en if no_titulo else amarra(en)
    if nucleo not in MESMOS:
        faltando.append(nucleo)
    return nucleo


def traduz(html, faltando):
    partes = PEDACOS.split(html)
    anterior = ""
    for i, p in enumerate(partes):
        if i % 2:
            if p.startswith("<") and not p.startswith(("<!--", "<script", "<style")):
                partes[i] = ATRIBUTOS.sub(
                    lambda m: f'{m.group(1)}="{traduz_texto(m.group(2), faltando, True)}"'
                    if LETRA.search(m.group(2)) and not m.group(2).startswith("width=") else m.group(0), p)
                anterior = p
            continue
        nucleo = p.strip()
        if not nucleo or not (LETRA.search(nucleo) or nucleo in TEXTOS):
            continue
        ini = p[: len(p) - len(p.lstrip())]
        fim = p[len(p.rstrip()):]
        partes[i] = ini + traduz_texto(nucleo, faltando, anterior.startswith("<title")) + fim
    return "".join(partes)


def paginas():
    yield home.ARQUIVO, home.pagina(PRE)
    for d in caso.CASOS:
        yield d.ARQUIVO, caso.pagina(d, PRE)


if __name__ == "__main__":
    faltando = []
    saida = {arq: traduz(html, faltando) for arq, html in paginas()}
    # Os ajustes de trecho entram por último, sobre o inglês pronto.
    for de, para in TRECHOS.items():
        usado = False
        for arq, html in saida.items():
            if de in html:
                saida[arq], usado = html.replace(de, para), True
        if not usado:
            faltando.append(f"(trecho) {de}")
    vistos = list(dict.fromkeys(faltando))
    if vistos:
        for n, t in enumerate(vistos, 1):
            print(f"{n}|{t!r}")
        print(f"\n{len(vistos)} trechos sem tradução em ds/prova/textos_en.py", file=sys.stderr)
        sys.exit(1)
    if "--faltando" not in sys.argv:
        PASTA.mkdir(exist_ok=True)
        for arq, html in saida.items():
            (PASTA / arq).write_text(html)
        print("ok")
