"""Aplica la clave a cada anuncio y mira si sale la lectura publicada, palabra por palabra.

Uso: python3 -I analisis/comprobar_lecturas.py .        (con --todo enseña lo que da la clave en cada anuncio)
Solo prueba que la lectura sale del texto copiado con la clave. No prueba que la copia sea buena: eso se miró en la página.
"""
import difflib, pathlib, re, sys, tomllib, unicodedata

CLAVE = {
    "B":  dict(zip("54321", "aeiou")),
    "A":  dict(zip("12345", "aeiou")),
    "A+": dict(zip("123457890", "aeiou" "rstn")),
    "reves": {},
}

def llano(p):
    p = unicodedata.normalize("NFD", p.lower().replace("ñ", "\0"))
    p = "".join(c for c in p if not unicodedata.combining(c)).replace("\0", "ñ")
    return re.sub(r"[^a-zñ0-9/]", "", p)

def palabra(p, a, clave):
    """Lo que da la clave para una palabra impresa (ya sin puntuación)."""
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

def descifrar(a):
    """Lista de (palabra impresa, palabra que se entiende, estado) en orden de lectura."""
    clave, erratas = CLAVE[a["sistema"]], a.get("erratas", {})
    sin_leer, salida = list(a.get("sin_leer", [])), []
    for claro, t in trocear(a["texto"]):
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
                elif n in erratas or (dudoso and n + "~" in erratas):
                    grupo.append((q, erratas.get(n) or erratas[n + "~"], "errata"))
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

def suena(p):
    """Letras que en esta escritura valen lo mismo: y/i."""
    return p.replace("y", "i")

def main():
    raiz = pathlib.Path(sys.argv[1])
    datos = tomllib.loads((raiz / "datos/anuncios.toml").read_text(encoding="utf-8"))["anuncio"]
    assert [a["n"] for a in datos] == list(range(1, 29)) and [a["fecha"] for a in datos] == sorted(a["fecha"] for a in datos)
    malos = tot = huecos = erratas = 0
    for a in datos:
        if not a["texto"]:
            print(f"{a['n']:>2} {a['fecha']}  sin texto: no se ha visto la página")
            continue
        d = descifrar(a)
        da = [suena(llano(x)) for _, x, e in d if x is not None and llano(x)]
        dice = [suena(p) for p in palabras_lectura(a["lectura"])]
        for v in (da, dice):                          # palabras que hoy se escriben juntas o separadas
            s = " ".join(v).replace("en seguida", "enseguida").replace("a menudo", "amenudo")
            s = re.sub(r"\bpor que\b", "porque", s).replace("a pesar", "apesar")
            v[:] = s.split()
        h, e = sum(x[2] == "sin leer" for x in d), sum(x[2] == "errata" for x in d)
        difs = [(da[i:j], dice[k:l]) for o, i, j, k, l in difflib.SequenceMatcher(None, da, dice, False).get_opcodes() if o != "equal"]
        tot += len(d); huecos += h; erratas += e; malos += len(difs)
        print(f"{a['n']:>2} {a['fecha']}  {len(d):>3} palabras, {h} sin leer, {e} erratas  {'BIEN' if not difs else 'REVISAR ' + str(difs)}")
        if "--todo" in sys.argv:
            print("     ", " ".join(x or "[...]" for _, x, _ in d))
    print(f"Total: {tot} palabras impresas, {huecos} sin leer, {erratas} leídas como errata, {malos} diferencias")
    sys.exit(bool(malos))

if __name__ == "__main__":
    main()
