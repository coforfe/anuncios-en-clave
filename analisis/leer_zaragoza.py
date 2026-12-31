"""Lee la carta de «Zaragoza» (Nuevo Mundo, Madrid, 24-10-1907, p. 31) y pone a prueba su clave.

Uso: python3 -I analisis/leer_zaragoza.py .

La clave (cerrada con las 8 primeras palabras en clave de la carta, en el orden en que salen impresas):
  vocales en números: 5 = a, 6 = e, 7 = i, 8 = o, 9 = u;
  los números 1, 2, 3 y 4 no valen nada (relleno) y se quitan;
  las letras que no son vocales se dejan como están.
Qué hace:
  1. lee las 8 palabras de ajuste (con las que se sacó la clave);
  2. lee las 12 palabras siguientes con la clave ya cerrada. OJO: no se apartaron por escrito antes de mirar.
     Se vieron al copiar la carta, así que es una comprobación dentro de la misma carta, más débil que un trozo apartado;
  3. control negativo A: las otras 119 maneras de repartir las cinco vocales entre el 5 y el 9, sobre esas 12 palabras;
  4. control negativo B: las claves de los otros anuncios (54321 y 12345) sobre las 20 palabras de esta carta;
  5. control positivo: una frase de la propia carta escrita en claro, cifrada con la clave y relleno al azar, y vuelta a leer.
Qué la refutaría (escrito antes de ejecutar): que la clave cerrada no diera castellano en la mayoría de las 12 palabras,
o que otra de las 120 maneras de repartir las vocales diera tantas palabras como ella.
Necesita datos/raw/pg2000_es_quijote.txt (Proyecto Gutenberg n.º 2000, dominio público).
"""
import itertools, pathlib, random, re, sys, unicodedata

SEED = 20261230
AJUSTE = ["R6c7b72", "23c5rt5", "45y62r", "315l3m5", "p1r68c9p5d8", "4r6t2r5t8", "72d65l", "4l8c28"]
SIGUIENTES = ["326l2l5", "2346l", "6s2t531", "6nc5nt25d84r5", "7nv5r75b2l6", "996r6rt26",
              # «7nv5r75b2l6»: corregido el 2026-12-31 tras el aviso 5260 (antes copiamos una l de más).
              "d6s628", "42v6r1t6", "d7c2h5", "42v63n", "5c5t5r2r5d48", "42d9t2t8n"]
# Léxico neutral: el Quijote más la misma lista de palabras de hacia 1900 de leer_radames.py.
# No se añade ninguna palabra sacada de esta lectura.
MODERNAS = """tren tranvía teléfono telegrama correo anuncio periódico escríbeme contéstame espérame recuerdos besos beso
nena nene chiquilla paseo teatro café estación hotel lista retrato postal cita novio novia disgustado telefonea""".split()


def llano(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "\0"))
    return "".join(c for c in t if not unicodedata.combining(c)).replace("\0", "ñ")


def leer(w, vocales="aeiou", cifras="56789", nulas="1234"):
    m = dict(zip(cifras, vocales))
    return "".join(m.get(c, "" if c in nulas else c) for c in w.lower())


def cifrar(frase, rng):
    m = dict(zip("aeiou", "56789"))
    out = []
    for c in llano(frase):
        out.append(m.get(c, c))
        if c.isalpha() and rng.random() < 0.35:
            out.append(rng.choice("1234"))
    return "".join(out)


def main():
    raiz = pathlib.Path(sys.argv[1])
    q = raiz / "datos/raw/pg2000_es_quijote.txt"
    lexico = set(re.findall(r"[a-zñ]+", llano(q.read_text(encoding="utf-8")))) | {llano(w) for w in MODERNAS}
    print(f"Léxico: {len(lexico)} formas (Quijote + {len(MODERNAS)} de hacia 1900)\n")

    print("1. Ajuste (con estas se cerró la clave):")
    print("   " + "  ".join(f"{w}→{leer(w)}" for w in AJUSTE))
    print("\n2. Las 12 siguientes, con la clave ya cerrada:")
    sale = [(w, leer(w), leer(w) in lexico) for w in SIGUIENTES]
    for w, r, ok in sale:
        print(f"   {w:<15} → {r:<14} {'en el léxico' if ok else 'NO está en el léxico'}")
    aciertos = sum(ok for *_, ok in sale)
    print(f"   Aciertos: {aciertos} de {len(SIGUIENTES)}")

    print("\n3. Control negativo A: las 120 maneras de repartir a e i o u entre 5 6 7 8 9 (relleno 1-4 igual):")
    cuentas = sorted(((sum(leer(w, "".join(p)) in lexico for w in SIGUIENTES), "".join(p))
                      for p in itertools.permutations("aeiou")), reverse=True)
    print("   Las mejores: " + ", ".join(f"5-9={p}: {n}" for n, p in cuentas[:5]))
    otras = [n for n, p in cuentas if p != "aeiou"]
    print(f"   La clave cerrada (aeiou): {aciertos}; la mejor de las otras 119: {max(otras)}")

    print("\n4. Control negativo B: claves de otros anuncios sobre las 20 palabras de esta carta:")
    todas = AJUSTE + SIGUIENTES
    for nombre, voc, cif, nul in (("54321 (El Liberal)", "aeiou", "54321", ""), ("12345 (Micape)", "aeiou", "12345", "")):
        n = sum(leer(w, voc, cif, nul) in lexico for w in todas)
        print(f"   {nombre}: {n} de {len(todas)} palabras en el léxico; p. ej. {', '.join(leer(w, voc, cif, nul) for w in todas[:4])}")
    n = sum(leer(w) in lexico for w in todas)
    print(f"   Esta clave: {n} de {len(todas)}")

    print("\n5. Control positivo: frase en claro de la propia carta, cifrada con la clave y relleno al azar, y vuelta a leer:")
    rng = random.Random(SEED)
    frase = "que deseaba con toda el alma tanto tiempo sin ella espero con ansia el dia que me digas"
    c = [cifrar(w, rng) for w in frase.split()]
    v = [leer(w) for w in c]
    print("   cifrada: " + " ".join(c))
    print(f"   vuelta a leer igual: {v == [llano(w) for w in frase.split()]}; en el léxico: {sum(w in lexico for w in v)} de {len(v)}")

    ok = aciertos >= len(SIGUIENTES) // 2 + 1 and aciertos > max(otras)
    print("\nResultado: " + ("la clave pasa la prueba" if ok else "LA CLAVE NO PASA LA PRUEBA"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
