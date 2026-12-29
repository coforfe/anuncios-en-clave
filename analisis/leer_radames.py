"""Lee las palabras en clave de las cartas de «Radamés» (Nuevo Mundo, Madrid, 1908) con la clave cerrada el 2026-12-29.

Uso: python3 -I analisis/leer_radames.py .

La clave (escrita en datos/PUNTO_DE_PARTIDA.md antes de mirar el trozo apartado):
  vocales: cada vocal se escribe con la que va dos puestos después en a-e-i-o-u;
  consonantes: cada consonante se escribe con la que va tres puestos antes en
  b c d f g h j k l ll m n ñ p q r s t v x y z («ll» es una letra; no hay «ch» ni «w»).
Qué hace:
  1. lee las palabras de ajuste (con las que se sacó la clave);
  2. lee el trozo apartado (28-5 y 30-7-1908), que no se usó para sacarla;
  3. control negativo A: las otras 109 claves de la misma familia sobre el trozo apartado;
  4. control negativo B: el trozo apartado con las letras barajadas dentro de cada palabra, 2.000 veces;
  5. control positivo: palabras en claro de las mismas cartas, cifradas con la clave y vueltas a leer
     (dice qué parte de las palabras de verdad reconoce el léxico, que es el del Quijote más unas pocas de 1900).
Necesita datos/raw/pg2000_es_quijote.txt (Proyecto Gutenberg n.º 2000, dominio público).
"""
import pathlib, random, re, sys, unicodedata

SEED = 20291229
VOC = ["a", "e", "i", "o", "u"]
CONS = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "ll", "m", "n", "ñ", "p", "q", "r", "s", "t", "v", "x", "y", "z"]
DV, DC = 2, -3                      # al cifrar: vocal +2, consonante -3

AJUSTE = {  # fecha: palabras en clave tal como están impresas
    "1908-01-23": ["ñoyuxukuolqa", "jociño", "zui", "roulquyulya"],
    "1908-01-30": ["mupaqalop", "zoxuhuqap"],
    "1908-02-27": ["yiki", "pollihuqip"],
    "1908-03-19": ["pollihuqi", "jociño", "zui", "roulqupuogo"],
    "1908-04-30": ["poñi", "zui", "puoqo", "zui", "yeiqña"],
    "1908-08-20": ["pollihuqip"],
}
APARTADO = {
    "1908-05-28": ["melqa", "kiñui", "buñki"],
    "1908-07-30": ["ñoyhika", "pokiliñua"],
}
GRUPOS = {  # anuncios enteros en grupos de letras: solo para ver qué da, no es prueba
    "1908-01-09 (C.)": "ermnñ arsizi foimr biproz dujra rsrmn iarllo rñdzj pndll ñnllz ipjiz llimi",
    "1908-01-23 (sin firma)": "rñpnr oadsi orpru jrerg izau zqdñn izifo nozdñ dydñl ldzrd zirñs orñnd llmra jpion xdtuc",
}
# Léxico neutral: el Quijote más la lista de palabras de hacia 1900 que ya tenía probar_claves.py
# (escrita antes de este trabajo). No se añade ninguna palabra sacada de la lectura.
MODERNAS = """tren tranvía teléfono telegrama correo anuncio periódico escríbeme contéstame espérame recuerdos besos beso
nena nene chiquilla paseo teatro café estación hotel lista retrato postal cita novio novia disgustado telefonea""".split()


def llano(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "\0"))
    return "".join(c for c in t if not unicodedata.combining(c)).replace("\0", "ñ")


def trozos(w):
    return re.findall("ll|[a-zñ]", w)


def mover(w, dv, dc):
    out = []
    for t in trozos(w):
        if t in VOC:
            out.append(VOC[(VOC.index(t) + dv) % 5])
        elif t in CONS:
            out.append(CONS[(CONS.index(t) + dc) % 22])
        else:
            out.append(t)
    return "".join(out)


def leer(w, dv=DV, dc=DC):
    return mover(w, -dv, -dc)


def main():
    raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    t = (raiz / "datos/raw/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    a, b = t.find("*** START"), t.find("*** END")
    quijote = set(re.findall("[a-zñ]+", llano(t[a:b])))
    lexico = quijote | {llano(p) for p in MODERNAS}
    rng = random.Random(SEED)

    print("1. Palabras de ajuste (con ellas se sacó la clave)")
    for f, ws in AJUSTE.items():
        print(f"   {f}: " + ", ".join(f"{w} → {leer(w)}" for w in ws))

    print("\n2. Trozo apartado (no se usó para sacar la clave)")
    ap = [w for ws in APARTADO.values() for w in ws]
    for f, ws in APARTADO.items():
        print(f"   {f}: " + ", ".join(f"{w} → {leer(w)}" + ("" if leer(w) in quijote else " (no está en el Quijote)") for w in ws))
    aciertos = sum(leer(w) in lexico for w in ap)
    print(f"   en el léxico: {aciertos} de {len(ap)}")

    print("\n3. Control negativo A: las otras claves de la familia sobre el trozo apartado")
    otras = []
    for dv in range(5):
        for dc in range(22):
            if (dv, dc) == (DV % 5, DC % 22):
                continue
            n = sum(leer(w, dv, dc) in lexico for w in ap)
            otras.append((n, dv, dc))
    otras.sort(reverse=True)
    print(f"   {len(otras)} claves; la mejor reconoce {otras[0][0]} de {len(ap)}; "
          f"reconocen 2 o más: {sum(n >= 2 for n, _, _ in otras)}")
    for n, dv, dc in otras[:3]:
        print(f"     vocal {dv:+d}, consonante {dc - 22 if dc > 11 else dc:+d}: " + " ".join(leer(w, dv, dc) for w in ap))

    print("\n4. Control negativo B: letras barajadas dentro de cada palabra del trozo apartado")
    cuenta = []
    for _ in range(2000):
        bar = []
        for w in ap:
            tz = trozos(w)
            rng.shuffle(tz)
            bar.append("".join(tz))
        cuenta.append(sum(leer(w) in lexico for w in bar))
    print(f"   2.000 barajados: media {sum(cuenta) / len(cuenta):.2f} palabras reconocidas; "
          f"con {aciertos} o más: {sum(c >= aciertos for c in cuenta)}")

    print("\n5. Control positivo: palabras en claro de las cartas, cifradas y vueltas a leer")
    claro = """concluiré trabajos alegría enloquecedora comparable tranvía pensando felicidad idolatría inquieto
    imprevisto loquísimo despido figurarse momento renglones tristísimo indispensablemente necesario ambición
    contento frenética recibimiento cariñoso suplicada deseada adivinarás trastornas enloqueces esclavo
    decididamente saludarte telegrama variación hermanito cuidado consumido angustiadísimo desesperadamente""".split()
    claro = [llano(w) for w in claro]
    ida_vuelta = sum(leer(mover(w, DV, DC)) == w for w in claro)
    print(f"   {ida_vuelta} de {len(claro)} vuelven igual (la clave no pierde letras); "
          f"el léxico reconoce {sum(w in lexico for w in claro)} de {len(claro)} palabras en claro")
    print("   ejemplos cifrados: " + ", ".join(f"{w} → {mover(w, DV, DC)}" for w in claro[:4]))

    print("\n6. Solo para ver: la misma clave en los anuncios de grupos de letras (no es prueba)")
    for f, s in GRUPOS.items():
        print(f"   {f}: " + " ".join(leer(w) for w in s.split()))
    parte_c(lexico)


# ---------- «C.», 1907: alfabeto invertido ----------
INV25 = [c for c in "abcdefghijlmnñopqrstuvxyz"]          # 25 letras, sin k ni w
C_AJUSTE = "zoushqz qnvuxqyou zo gzyuh vufq ñqdqvz qsezo ieuhqunvlfu llvzoz duruñunxqz vuñq zoñz unzñlhzvz"  # 6-6-1907
C_APARTADO = "oqflñql deuodzg untzvzhfu hunzxqvz xzoñz"   # 4-7-1907, palabras en clave


def invertido(w, giro=0):
    """a=z, b=y... con el alfabeto de 25; giro corre la tabla (giro 0 es la clave cerrada)."""
    out = []
    for c in w:
        if c in INV25:
            out.append(INV25[(24 - INV25.index(c) + giro) % 25])
        else:
            out.append(c)
    return "".join(out)


def parte_c(lexico):
    print("\n7. «C.» (6-6-1907 y 4-7-1907): alfabeto invertido de 25 letras, sin k ni w")
    print("   ajuste (6-6-1907): " + " ".join(invertido(w) for w in C_AJUSTE.split()))
    ap = C_APARTADO.split()
    print("   apartado (4-7-1907): " + ", ".join(f"{w} → {invertido(w)}" for w in ap))
    n = sum(invertido(w) in lexico for w in ap)
    otras = sorted(((sum(invertido(w, g) in lexico for w in ap), g) for g in range(1, 25)), reverse=True)
    print(f"   en el léxico: {n} de {len(ap)}; las otras 24 tablas invertidas: la mejor reconoce {otras[0][0]}")


if __name__ == "__main__":
    main()
