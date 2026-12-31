"""Aplica la clave a cada anuncio y mira si sale la lectura publicada, palabra por palabra.

Uso: python3 -I analisis/comprobar_lecturas.py .        (con --todo enseña lo que da la clave en cada anuncio)
Solo prueba que la lectura sale del texto copiado con la clave. No prueba que la copia sea buena: eso se miró en la página.
"""
import difflib, pathlib, re, sys, tomllib, unicodedata

CLAVE = {
    "B":  dict(zip("54321", "aeiou")),
    "A":  dict(zip("12345", "aeiou")),
    "A+": dict(zip("123457890", "aeiou" "rstn")),
    "nulas": dict(zip("56789", "aeiou")) | dict.fromkeys("1234", ""),   # Zaragoza (1907): 5-9 vocales, 1-4 relleno
    "hda": dict(zip("54321", "aeiou")) | dict(zip("6789", "crlm")) | {"¹": "n", "²": "t"},   # H. de A. (1909)
    "hda10": dict(zip("54321", "aeiou")) | dict(zip("6789", "crlm")) | {"¹": "n", "²": "t", "ˢ": "s", "ᵈ": "d", "ᶜ": "c"},   # H. de A. (abril de 1910)
    "hda10b": dict(zip("54321", "aeiou")) | dict(zip("6789", "brlm")) | {"¹": "n", "²": "t", "ˢ": "s", "ᵈ": "d", "ᶜ": "c"},  # mayo de 1910: el 6 suelto es b (y v)
    "fb": dict(zip("98761", "aeios")) | {"0": "d", "x": "n"},   # F. B. (agosto de 1910): el 6 vale o y u
    "reves": {},
    "radames": {},
    "invertido": {},
    "desconocida": {},
}
VOC = ["a", "e", "i", "o", "u"]
CONS = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "ll", "m", "n", "ñ", "p", "q", "r", "s", "t", "v", "x", "y", "z"]
INV25 = list("abcdefghijlmnñopqrstuvxyz")

def radames(p):
    """Radamés (Nuevo Mundo, 1908-1909): vocal dos puestos atrás, consonante tres adelante, con «ll» como letra."""
    out = []
    for t in re.findall(r"ll|.", p):
        out.append(VOC[(VOC.index(t) - 2) % 5] if t in VOC else CONS[(CONS.index(t) + 3) % 22] if t in CONS else t)
    return "".join(out)

def invertido(p):
    """C. (Nuevo Mundo, 1907): a = z, b = y… en un alfabeto de 25 letras sin k ni w."""
    return "".join(INV25[24 - INV25.index(c)] if c in INV25 else c for c in p)

def llano(p):
    p = unicodedata.normalize("NFD", p.lower().replace("ñ", "\0"))
    p = "".join(c for c in p if not unicodedata.combining(c)).replace("\0", "ñ")
    return re.sub(r"[^a-zñ0-9/]", "", p)

def palabra(p, a, clave):
    """Lo que da la clave para una palabra impresa (ya sin puntuación)."""
    if a["sistema"] == "radames":
        return radames(p)
    if a["sistema"] == "invertido":
        return invertido(p)
    if any(c in clave for c in p):
        return "".join(clave.get(c, c) for c in p)
    if a["modo"] == "normal":
        return p
    # la «ch» contaba como una sola letra: «echón» es «noche», no «nohce»
    return "".join(reversed(re.findall(r"ch|.", p)))

def trocear(texto):
    """Devuelve trozos (en_claro, texto), con las palabras partidas ya unidas."""
    texto = re.sub(r"~?-\s*/\s*", "", texto)
    texto = re.sub(r"\s+//?\s+", " ", texto)
    for t in re.split(r"(<<.*?>>)", texto, flags=re.S):
        if t.strip():
            yield (True, t[2:-2]) if t.startswith("<<") else (False, t)

def signos(t):
    """H. de A. (1909): «(1)» o «(i)» es n y «1¦2» (o «1¦» suelto) es t; se pasan a un solo signo.
    En abril de 1910 (hda10) la n es «(9)», y salen «(7)» s, «(2)» d y «(6)» c. En 1909 no hay ninguno de los cuatro.
    En mayo de 1910 (hda10b) es igual, pero el 6 sin paréntesis es b, que vale también v."""
    t = re.sub(r"\((?:1|i|9)\)", "¹", t)
    t = t.replace("(7)", "ˢ").replace("(2)", "ᵈ").replace("(6)", "ᶜ")
    return re.sub(r"1¦2?", "²", t)

def descifrar(a):
    """Lista de (palabra impresa, palabra que se entiende, estado) en orden de lectura."""
    clave, erratas = CLAVE[a["sistema"]], a.get("erratas", {})
    sin_leer, salida, texto = list(a.get("sin_leer", [])), [], a["texto"]
    if a["sistema"] in ("hda", "hda10", "hda10b"):
        texto, sin_leer = signos(texto), [signos(x) for x in sin_leer]
        erratas = {signos(k): v for k, v in erratas.items()}
    for claro, t in trocear(texto):
        trozo = []                                    # lista de grupos; {8 1/2} es un solo grupo
        for f in re.findall(r"\{[^}]*\}~?|\S+", t):
            entero, dudoso, grupo = f.startswith("{"), "~" in f, []
            for p in re.sub(r"[{}~]", "", f).split():
                q = p if p == "..." else p.strip(".,;:¡!¿?()—\"")
                n = q.lower()
                if not q:
                    continue
                if dudoso and (q in sin_leer or p in sin_leer):
                    grupo.append((q, None, "sin leer"))
                elif p.lower() in erratas or n in erratas or (dudoso and n + "~" in erratas):
                    # p.lower(): un signo impreso mal, con su puntuación («(2,» por «(2)», 27-10-1910)
                    grupo.append((q, erratas.get(p.lower()) or erratas.get(n) or erratas[n + "~"], "errata"))
                elif claro or entero:
                    grupo.append((q, q, "claro"))
                else:
                    grupo.append((q, palabra(n, a, clave), "clave"))
            trozo.append(grupo)
        if a["modo"] == "reves" and not claro:
            trozo.reverse()
        trozo = [x for g in trozo for x in g]
        salida += trozo
    return salida

def palabras_lectura(t):
    t = re.sub(r"\[\?([^\]]*)\]", r"\1", t)          # dudosas: se comparan
    t = re.sub(r"v\[iernes\]", "v", t)
    t = re.sub(r"\[[^\]]*\]|//", " ", t)             # huecos y palabras puestas por nosotros: fuera
    return [llano(p) for p in t.split() if llano(p)]

def vuelta(letras, palabras):
    """H. de A., 4-10-1909: ¿se puede cortar la salida de la clave en las palabras de la lectura, cada una derecha
    o al revés? El 1 impreso sale como u, pero en esta letra de imprenta es igual que la l: vale las dos."""
    igual = lambda x, y: x == y or (x == "u" and y == "l")
    puntos = {0}
    for w in palabras:
        puntos = {i + len(w) for i in puntos for v in (w, w[::-1])
                  if all(igual(x, y) for x, y in zip(letras[i:i + len(w)], v)) and i + len(w) <= len(letras)}
    return len(letras) in puntos

def suena(p):
    """Letras que en esta escritura valen lo mismo: y/i."""
    return p.replace("y", "i")

def main():
    raiz = pathlib.Path(sys.argv[1])
    datos = tomllib.loads((raiz / "datos/anuncios.toml").read_text(encoding="utf-8"))["anuncio"]
    assert sorted(a["n"] for a in datos) == list(range(1, 99)) and [a["fecha"] for a in datos] == sorted(a["fecha"] for a in datos)
    malos = tot = huecos = erratas = 0
    for a in datos:
        if not a["texto"]:
            print(f"{a['n']:>2} {a['fecha']}  sin texto: no se ha visto la página")
            continue
        if a["sistema"] == "desconocida":
            print(f"{a['n']:>2} {a['fecha']}  sin leer: no se conoce la clave")
            continue
        d = descifrar(a)
        da = [suena(llano(x)) for _, x, e in d if x is not None and llano(x)]
        dice = [suena(p) for p in palabras_lectura(a["lectura"])]
        if a["sistema"] in ("hda", "hda10", "hda10b"):  # H. de A. escribe la ñ con el mismo signo que la n
            da, dice = [p.replace("ñ", "n") for p in da], [p.replace("ñ", "n") for p in dice]
        if a["sistema"] == "hda10b":                  # y en mayo de 1910 la v con el mismo signo que la b
            da, dice = [p.replace("v", "b") for p in da], [p.replace("v", "b") for p in dice]
        if a["sistema"] == "fb":                      # F. B. escribe la o y la u con el mismo 6
            da, dice = [p.replace("u", "o") for p in da], [p.replace("u", "o") for p in dice]
        for v in (da, dice):                          # palabras que hoy se escriben juntas o separadas
            s = " ".join(v).replace("en seguida", "enseguida").replace("a menudo", "amenudo")
            s = re.sub(r"\bpor que\b", "porque", s).replace("a pesar", "apesar")
            v[:] = s.split()
        h, e = sum(x[2] == "sin leer" for x in d), sum(x[2] == "errata" for x in d)
        if a["modo"] == "vuelta":                     # palabras derechas o al revés (ver vuelta())
            ok = vuelta("".join(da), dice)
            tot += len(d); huecos += h; erratas += e; malos += not ok
            print(f"{a['n']:>2} {a['fecha']}  {len(d):>3} palabras, {h} sin leer, {e} erratas  "
                  f"{'BIEN (palabras derechas o al revés)' if ok else 'REVISAR: no se corta en las palabras de la lectura'}")
            continue
        # una diferencia que solo es de espacios («deti» / «de ti») no cuenta: las letras son las mismas.
        # Si todas las letras seguidas son iguales, no hay diferencia (difflib puede emparejar mal una «a» suelta).
        difs = [] if "".join(da) == "".join(dice) else [
                (da[i:j], dice[k:l]) for o, i, j, k, l in difflib.SequenceMatcher(None, da, dice, False).get_opcodes()
                if o != "equal" and "".join(da[i:j]) != "".join(dice[k:l])]
        tot += len(d); huecos += h; erratas += e; malos += len(difs)
        print(f"{a['n']:>2} {a['fecha']}  {len(d):>3} palabras, {h} sin leer, {e} erratas  {'BIEN' if not difs else 'REVISAR ' + str(difs)}")
        if "--todo" in sys.argv:
            print("     ", " ".join(x or "[...]" for _, x, _ in d))
    print(f"Total: {tot} palabras impresas, {huecos} sin leer, {erratas} leídas como errata, {malos} diferencias")
    sys.exit(bool(malos))

if __name__ == "__main__":
    main()
