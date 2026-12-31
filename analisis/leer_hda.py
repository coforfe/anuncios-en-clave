"""Lee los anuncios de «H. de A.» (El Liberal, Madrid, noviembre y diciembre de 1909) y pone a prueba su clave.

Uso: python3 -I analisis/leer_hda.py .

La clave (cerrada el 30-12-2026 con los anuncios 59 a 62, del 15 al 24 de diciembre, y escrita antes de seguir buscando):
  vocales: 5 = a, 4 = e, 3 = i (o y), 2 = o, 1 = u, como en la serie de «H. de S.» de 1908-1909;
  consonantes: 6 = c, 7 = r, 8 = l, 9 = m;
  dos signos impresos raros: «(1)» (a veces «(i)») = n y «1¦2» (un 1 y un 2 con una raya fina) = t;
  las demás letras van en claro, y los espacios dentro de lo cifrado caen en cualquier sitio.
Qué hace:
  1. lee los cuatro anuncios de ajuste (59 a 62), con los que se sacó la clave;
  2. lee con la clave sin tocar los dos de prueba: el 63 (30-12), copiado antes de tener la clave y que no sirvió
     para sacar ningún signo, y el 58 (26-11), encontrado después de escribir la clave;
  3. mide qué parte de lo descifrado se puede cortar en palabras castellanas de 3 letras o más (léxico: el Quijote
     y unas palabras de hacia 1900; no se añade ninguna palabra sacada de estas lecturas);
  4. control negativo A: 1000 claves al azar, con los mismos 11 signos puestos sobre letras distintas cualesquiera;
  5. control negativo B: solo la clave de «H. de S.» (las vocales), sin las consonantes nuevas;
  6. control positivo: una frase en claro cifrada con la clave y con espacios al azar, y vuelta a leer;
  7. aparte, el 64 (20-10) y el 66 (23-10), encontrados el 30-12-2026 después de publicar la serie: se leen con la
     clave sin tocar y con otras 1000 claves al azar. No entran en las cuentas de 3 a 5, que se escribieron antes;
  8. aparte, el 65 (4-10), que tiene palabras escritas al revés, como las de «H. de S.»: se mide cuánto se cubre con
     palabras de 3 letras o más puestas derechas o al revés (el 1 puede ser u o la letra l), con la clave y con
     1000 claves al azar que tienen la misma libertad; cuánto se cubre con la clave si no se deja dar la vuelta;
     y, para comparar, cuánto sube dar la vuelta en los otros anuncios de la serie, que se leen derechos;
  9. la misma medida en los cuatro anuncios de septiembre (67 a 70), encontrados después de formular la vuelta con
     el 65: son su texto apartado. Pasa si menos de 5 de 1000 claves al azar con la misma libertad llegan a la
     clave y si dar la vuelta sube más de 11 puntos; se refuta si llegan 50 o más, o si sube 11 o menos;
 10. los seis que salieron al repasar noviembre y diciembre con un detector nuevo (71 a 76, del 10-11 al 31-12),
     leídos con la clave sin tocar: se miden derechos, con la clave y con 1000 claves al azar. Escrito antes de
     medir: pasa si menos de 5 de 1000 claves al azar llegan a la clave; se refuta si llegan 50 o más;
 11. abril de 1910 (77 a 82): la misma clave con cuatro signos nuevos entre paréntesis, (9) = n, (7) = s, (2) = d y
     (6) = c, sacados solo del 77 (3-4-1910). Se mide en los otros cinco (78 a 82), copiados después de escribir la
     clave, contra 1000 claves al azar sobre los mismos 14 signos (cada signo, una letra al azar; pueden repetirse,
     como la c, que tiene dos signos) y contra el control B: leer cada paréntesis como la cifra de 1909 que lleva
     dentro ((9) m, (7) r, (2) o, (6) c). Escrito antes de medir: pasa si menos de 5 de 1000 claves al azar llegan a
     la clave y el control B da menos; se refuta si llegan 50 o más, o si el control B da tanto o más.
 12. mayo de 1910 (83 a 87), encontrados con el detector después de cerrar la clave de abril. Escrito antes de medir:
     a) la clave de abril sin tocar (el 6 suelto, c) sobre los cinco, contra 1000 claves al azar como en el 11: pasa
        si menos de 5 llegan a la clave; se refuta si llegan 50 o más;
     b) el 6 suelto = b (o v), propuesto con el 83 y el 84 (en abril ya salía como errata en el 80 y el 82): se mide
        solo en los tres encontrados después, 85, 86 y 87, probando las 25 letras para el 6 suelto con el resto de
        la clave sin tocar. Pasa si la letra que más castellano da es b o v; se refuta si la c, el valor de 1909, da
        tanto o más que la mejor de b y v.
 13. junio de 1910 (88 a 92: 2, 3, 22, 27 y 28 de junio), encontrados con el detector el 30-12-2026, después de
     cerrar la clave de mayo, y copiados de la página antes de medir. Escrito el 31-12-2026, antes de medir: la clave
     de mayo sin tocar (el 6 suelto, b) sobre los cinco, contra 1000 claves al azar sobre los mismos 14 signos, como
     en el 11 y el 12a. Pasa si menos de 5 llegan a la clave; se refuta si llegan 50 o más. Se dan también, sin que
     decidan nada, la clave de abril (el 6 suelto, c) y un control positivo con una frase cifrada con la clave de mayo.
 14. septiembre de 1910 (94, 16 de septiembre), encontrado con par() al barrer septiembre el 31-12-2026 y copiado de
     la página antes de medir (al copiar se reconocieron algunas palabras: la copia no es ciega). Escrito el
     31-12-2026, antes de medir: la clave de mayo sin tocar sobre el 94, contra 1000 claves al azar sobre los mismos
     14 signos, como en el 13. Pasa si menos de 5 llegan a la clave; se refuta si llegan 50 o más. Se lee la copia
     tal cual, con sus dos «(8)» y sus signos sueltos, sin corregir nada.
 15. octubre de 1910 (95, 3 de octubre), encontrado con par() al barrer octubre el 31-12-2026 y copiado de la página
     antes de medir (al copiar se reconocieron casi todas las palabras: la copia no es ciega). Escrito el 31-12-2026,
     antes de medir: la clave de mayo sin tocar sobre el 95, contra 1000 claves al azar sobre los mismos 14 signos,
     como en el 13 y el 14. Pasa si menos de 5 llegan a la clave; se refuta si llegan 50 o más. Se lee la copia tal
     cual, con su «(9» sin cerrar, su signo como una c al revés y su «6634», sin corregir nada.
 16. octubre de 1910 (96, 4 de octubre), encontrado con cif() al barrer octubre el 31-12-2026, medio en claro, y
     copiado de la página antes de medir (al copiar se reconoció la frase: la copia no es ciega). Escrito el
     31-12-2026, antes de medir: la clave de mayo sin tocar sobre los 18 grupos en clave del 96, contra 1000 claves al
     azar sobre los mismos 14 signos. Pasa si menos de 5 llegan a la clave; se refuta si llegan 50 o más. Es corto:
     si no pasa, se dice que con tan poco no se puede decir. Se lee la copia tal cual, con su «(3)» y su signo
     empastado, sin corregir nada.
 17. octubre de 1910 (97, 19 de octubre), encontrado con par() y cifn5() al barrer octubre el 31-12-2026, medio en
     claro, y copiado de la página antes de medir (al copiar se reconoció la frase: la copia no es ciega). Escrito
     el 31-12-2026, antes de medir: lo mismo que en el 16, sobre los grupos en clave del 97. Pasa si menos de 5 de
     1000 claves al azar llegan a la clave; se refuta si llegan 50 o más; si no, con tan poco no se puede decir. Se
     lee la copia tal cual, con su signo ilegible entre paréntesis, sin corregir nada.
 18. octubre de 1910 (98, 27 de octubre), encontrado con par() al barrer octubre el 31-12-2026, casi todo en claro,
     y copiado de la página antes de medir (la copia no es ciega). Escrito el 31-12-2026, antes de medir: lo mismo
     que en el 16 y el 17, sobre sus grupos en clave. Pasa si menos de 5 de 1000 claves al azar llegan; se refuta si
     llegan 50 o más; si no, con tan poco no se puede decir. Se lee la copia tal cual, con su «(2,».
Qué la refutaría (escrito antes de ejecutar): que en los anuncios de prueba la clave no diera más castellano que
la mayoría de las claves al azar, o que alguna clave al azar diera tanto como ella.
Lee la copia de datos/anuncios.toml tal cual, con sus erratas de imprenta, sin corregir nada.
Necesita datos/raw/pg2000_es_quijote.txt (Proyecto Gutenberg n.º 2000, dominio público).
"""
import pathlib, random, re, sys, tomllib, unicodedata

SEED = 20261230
AJUSTE, PRUEBA = (59, 60, 61, 62), (63, 58)
DESPUES = (64, 66)                               # aparecieron después de publicar; se miran aparte
VUELTA = 65                                      # palabras derechas o al revés
SEPT = (67, 68, 69, 70)                          # texto apartado para la vuelta (septiembre de 1909)
REPASO = (71, 72, 73, 74, 75, 76)                # repaso de noviembre y diciembre con cifn2(); clave sin tocar
SIGNOS = "54321" "6789" "NT"                     # N = «(1)», T = «1¦2»
ABRIL_AJUSTE, ABRIL_PRUEBA = (77,), (78, 79, 80, 81, 82)   # abril de 1910, con los signos entre paréntesis
SIGNOS10 = SIGNOS + "σδκ"                       # en 1910 N = «(9)»; σ = «(7)», δ = «(2)», κ = «(6)»
CLAVE10 = dict(zip(SIGNOS10, "aeiou" "crlm" "nt" "sdc"))
MAYO, MAYO_PROPUESTO, MAYO_PRUEBA = (83, 84, 85, 86, 87), (83, 84), (85, 86, 87)   # mayo de 1910
CLAVE10B = CLAVE10 | {"6": "b"}                  # mayo de 1910: el 6 suelto es b (que vale también v)
JUNIO = (88, 89, 90, 91, 92)                     # junio de 1910: la clave de mayo sin tocar
SEPT10 = (94,)                                   # septiembre de 1910: la clave de mayo sin tocar
OCT10 = (95,)                                    # octubre de 1910: la clave de mayo sin tocar
OCT10B = (96,)                                   # el del 4 de octubre, aparte (prueba 16)
OCT10C = (97,)                                   # el del 19 de octubre, aparte (prueba 17)
OCT10D = (98,)                                   # el del 27 de octubre, aparte (prueba 18)
CLAVE = dict(zip(SIGNOS, "aeiou" "crlm" "nt"))
LETRAS = "abcdefghijlmnñopqrstuvxyz"            # 25 letras, sin k ni w, como en los anuncios de la época
MODERNAS = """tren tranvía teléfono telegrama correo anuncio periódico escríbeme contéstame espérame recuerdos besos beso
nena nene chiquilla paseo teatro café estación hotel lista retrato postal cita novio novia disgustado telefonea""".split()


def llano(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "\0"))
    return "".join(c for c in t if not unicodedata.combining(c)).replace("\0", "ñ")


def signos(t):
    """Pasa los signos raros a una sola letra: (1) y (i) → N; 1¦2, o 1¦ suelto, → T. Abril de 1910: (9) → N,
    (7) → σ, (2) → δ, (6) → κ (en 1909 no sale ninguno de estos cuatro)."""
    t = re.sub(r"\((?:1|i|9)\)", "N", t)
    t = t.replace("(7)", "σ").replace("(2)", "δ").replace("(6)", "κ")
    return re.sub(r"1¦2?", "T", t)


def trozos(texto):
    """Lo cifrado de un anuncio (lo que no va entre << >>), en trozos seguidos, sin espacios."""
    texto = re.sub(r"~?-\s*/\s*", "", texto).replace("(?)", "")      # «(?)» marca un signo dudoso: no es del texto
    fuera = re.sub(r"<<.*?>>", "|", texto, flags=re.S)
    out = []
    for t in fuera.split("|"):
        t = re.sub(r"[^0-9a-zñ¦()NTσδκ]", "", signos(re.sub(r"[/~.,;:¿?¡!]", " ", t)).replace(" ", ""))
        if t:
            out.append(t)
    return out


def leer(t, clave=CLAVE):
    return "".join(clave.get(c, c) for c in t)


def cubre(s, lexico, largo=3):
    """Cuántas letras de s se pueden cubrir con palabras del léxico de 3 letras o más (programación dinámica)."""
    s = llano(s).replace("y", "i")
    mejor = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        mejor[i] = mejor[i - 1]
        for j in range(max(0, i - 16), i - largo + 1):
            if s[j:i] in lexico:
                mejor[i] = max(mejor[i], mejor[j] + i - j)
    return mejor[-1]


def cubre_vuelta(s, lexico, doble, largo=3):
    """Como cubre(), pero cada palabra puede ir derecha o al revés, y la «U» (el 1 impreso) vale doble[0] o doble[1]."""
    mejor = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        mejor[i] = mejor[i - 1]
        for j in range(max(0, i - 16), i - largo + 1):
            trozo, formas = s[j:i], [""]
            for ch in trozo:
                formas = [f + x for f in formas for x in (doble if ch == "U" else (ch,))]
            if any(f in lexico or f[::-1] in lexico for f in formas):
                mejor[i] = max(mejor[i], mejor[j] + i - j)
    return mejor[-1]


def nota(cifrado, lexico, clave=CLAVE):
    leido = [leer(t, clave) for t in cifrado]
    total = sum(len(x) for x in leido)
    return sum(cubre(x, lexico) for x in leido) / total


def main():
    raiz = pathlib.Path(sys.argv[1])
    q = raiz / "datos/raw/pg2000_es_quijote.txt"
    lexico = {w.replace("y", "i") for w in re.findall(r"[a-zñ]+", llano(q.read_text(encoding="utf-8")))}
    lexico |= {llano(w).replace("y", "i") for w in MODERNAS}
    datos = {a["n"]: a for a in tomllib.loads((raiz / "datos/anuncios.toml").read_text(encoding="utf-8"))["anuncio"]}
    print(f"Léxico: {len(lexico)} formas (Quijote + {len(MODERNAS)} de hacia 1900)\n")

    for titulo, grupo in (("1. Ajuste (con estos se cerró la clave)", AJUSTE), ("2. Prueba, con la clave sin tocar", PRUEBA)):
        print(titulo + ":")
        for n in grupo:
            cif = trozos(datos[n]["texto"])
            print(f"   {n} ({datos[n]['fecha']}): " + " | ".join(leer(t) for t in cif))
            print(f"      parte que se corta en palabras de 3 letras o más: {nota(cif, lexico):.0%}")
        print()

    prueba = [t for n in PRUEBA for t in trozos(datos[n]["texto"])]
    ajuste = [t for n in AJUSTE for t in trozos(datos[n]["texto"])]
    buena = nota(prueba, lexico)
    print(f"3. Clave cerrada sobre los dos de prueba: {buena:.0%} de las letras en palabras.")

    rng = random.Random(SEED)
    azar = []
    for _ in range(1000):
        clave = dict(zip(SIGNOS, rng.sample(LETRAS, len(SIGNOS))))
        azar.append(nota(prueba, lexico, clave))
    azar.sort()
    iguales = sum(x >= buena for x in azar)
    print(f"4. Control negativo A, 1000 claves al azar: media {sum(azar) / len(azar):.0%}, "
          f"la mejor {azar[-1]:.0%}; con {buena:.0%} o más: {iguales}.")

    solo_b = dict(zip("54321", "aeiou"))
    print(f"5. Control negativo B, solo las vocales de «H. de S.»: prueba {nota(prueba, lexico, solo_b):.0%}, "
          f"ajuste {nota(ajuste, lexico, solo_b):.0%} (con la clave entera, ajuste {nota(ajuste, lexico):.0%}).")

    frase = "no me olvides ni un momento que te quiero con locura"
    inversa = {v: k for k, v in CLAVE.items()}
    cif = "".join(inversa.get(c, c) for c in frase.replace(" ", ""))
    con_espacios = "".join(c + (" " if rng.random() < 0.25 else "") for c in cif)
    vuelta = leer(con_espacios.replace(" ", ""))
    print(f"6. Control positivo: «{frase}»\n   cifrada con espacios al azar: {con_espacios.replace('N', '(1)').replace('T', '1¦2')}"
          f"\n   leída: {vuelta} → {cubre(vuelta, lexico) / len(vuelta):.0%} en palabras")

    rng2 = random.Random(SEED + 1)
    for n in DESPUES:
        cif = trozos(datos[n]["texto"])
        suya = nota(cif, lexico)
        otras = sorted(nota(cif, lexico, dict(zip(SIGNOS, rng2.sample(LETRAS, len(SIGNOS))))) for _ in range(1000))
        print(f"7. Aparecido después de publicar, {n} ({datos[n]['fecha']}): " + " | ".join(leer(t) for t in cif)
              + f"\n   {suya:.0%} en palabras; 1000 claves al azar: media {sum(otras) / len(otras):.0%}, "
              f"la mejor {otras[-1]:.0%}; con {suya:.0%} o más: {sum(x >= suya for x in otras)}.")

    cif = "".join(trozos(datos[VUELTA]["texto"]))
    def con_u(clave):                            # el 1 impreso se marca «U»: vale su letra o la l
        x = llano(leer(cif, clave)).replace("y", "i")
        assert len(x) == len(cif)
        return "".join("U" if c == "1" else ch for c, ch in zip(cif, x))
    s = con_u(CLAVE)
    suya = cubre_vuelta(s, lexico, ("u", "l")) / len(s)
    derecha = cubre(leer(cif), lexico) / len(s)
    rng3, otras = random.Random(SEED + 2), []
    for _ in range(1000):
        k = dict(zip(SIGNOS, rng3.sample(LETRAS, len(SIGNOS))))
        x = con_u(k)
        otras.append(cubre_vuelta(x, lexico, (llano(k["1"]), "l")) / len(x))
    otras.sort()
    print(f"8. Palabras derechas o al revés, {VUELTA} ({datos[VUELTA]['fecha']}): {s}\n   con la clave, {suya:.0%} en palabras "
          f"(sin dar la vuelta, {derecha:.0%}); 1000 claves al azar con la misma libertad: media "
          f"{sum(otras) / len(otras):.0%}, la mejor {otras[-1]:.0%}; con {suya:.0%} o más: {sum(x >= suya for x in otras)}.")

    suben = []                                   # cuánto sube dar la vuelta en los que se leen derechos
    for n in AJUSTE + PRUEBA + DESPUES:
        c = "".join(trozos(datos[n]["texto"]))
        x = llano(leer(c)).replace("y", "i")
        u = "".join("U" if ch == "1" else y for ch, y in zip(c, x))
        suben.append(cubre_vuelta(u, lexico, ("u", "l")) / len(x) - cubre(x, lexico) / len(x))
    print(f"   En los otros {len(suben)} anuncios, que se leen derechos, dejar dar la vuelta sube de 0 a "
          f"{max(suben):.0%} (media {sum(suben) / len(suben):.0%}); en el {VUELTA}, {suya - derecha:.0%}.")

    def con_u_de(c, clave):
        x = llano(leer(c, clave)).replace("y", "i")
        assert len(x) == len(c)
        return "".join("U" if a == "1" else b for a, b in zip(c, x))
    sep = [ "".join(trozos(datos[n]["texto"])) for n in SEPT ]
    tot = sum(len(c) for c in sep)
    suyas = [cubre_vuelta(con_u_de(c, CLAVE), lexico, ("u", "l")) for c in sep]
    derechas = [cubre(leer(c), lexico) for c in sep]
    rng4, otras9 = random.Random(SEED + 3), []
    for _ in range(1000):
        k = dict(zip(SIGNOS, rng4.sample(LETRAS, len(SIGNOS))))
        otras9.append(sum(cubre_vuelta(con_u_de(c, k), lexico, (llano(k["1"]), "l")) for c in sep) / tot)
    otras9.sort()
    m9, d9 = sum(suyas) / tot, sum(derechas) / tot
    llegan = sum(x >= m9 for x in otras9)
    print(f"9. Texto apartado para la vuelta, {', '.join(str(n) for n in SEPT)} ({tot} letras en clave): con la clave, "
          f"{m9:.0%} en palabras (sin dar la vuelta, {d9:.0%}; sube {m9 - d9:.0%})")
    for n, c, a, b in zip(SEPT, sep, suyas, derechas):
        print(f"   {n} ({datos[n]['fecha']}): {a / len(c):.0%} (sin dar la vuelta, {b / len(c):.0%})")
    print(f"   1000 claves al azar con la misma libertad: media {sum(otras9) / len(otras9):.0%}, la mejor {otras9[-1]:.0%}; "
          f"con {m9:.0%} o más: {llegan}.")
    veredicto = ("pasa" if llegan < 5 and m9 - d9 > 0.11 else
                 "se refuta" if llegan >= 50 or m9 - d9 <= 0.11 else "no se puede decir")
    print(f"   La vuelta, en texto apartado: {veredicto}.")

    rep = [t for n in REPASO for t in trozos(datos[n]["texto"])]
    m10 = nota(rep, lexico)
    rng5 = random.Random(SEED + 4)
    otras10 = sorted(nota(rep, lexico, dict(zip(SIGNOS, rng5.sample(LETRAS, len(SIGNOS))))) for _ in range(1000))
    llegan10 = sum(x >= m10 for x in otras10)
    print(f"10. Repaso de noviembre y diciembre, {', '.join(str(n) for n in REPASO)} "
          f"({sum(len(leer(t)) for t in rep)} letras en clave): con la clave, {m10:.0%} en palabras")
    for n in REPASO:
        cif = trozos(datos[n]["texto"])
        print(f"   {n} ({datos[n]['fecha']}): {nota(cif, lexico):.0%}  " + " | ".join(leer(t) for t in cif))
    print(f"   1000 claves al azar: media {sum(otras10) / len(otras10):.0%}, la mejor {otras10[-1]:.0%}; "
          f"con {m10:.0%} o más: {llegan10}.")
    v10 = "pasa" if llegan10 < 5 else "se refuta" if llegan10 >= 50 else "no se puede decir"
    print(f"   La clave, en los seis del repaso: {v10}.")

    aj = [t for n in ABRIL_AJUSTE for t in trozos(datos[n]["texto"])]
    pr = [t for n in ABRIL_PRUEBA for t in trozos(datos[n]["texto"])]
    m11 = nota(pr, lexico, CLAVE10)
    solo09 = CLAVE10 | {"N": "m", "σ": "r", "δ": "o", "κ": "c"}       # control B: la cifra de dentro, como en 1909
    b11 = nota(pr, lexico, solo09)
    rng6 = random.Random(SEED + 5)
    otras11 = sorted(nota(pr, lexico, dict(zip(SIGNOS10, (rng6.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan11 = sum(x >= m11 for x in otras11)
    print(f"\n11. Abril de 1910, con los signos entre paréntesis. Ajuste, 77: {nota(aj, lexico, CLAVE10):.0%} en palabras  "
          + " | ".join(leer(t, CLAVE10) for t in aj))
    print(f"   Prueba, {', '.join(str(n) for n in ABRIL_PRUEBA)} ({sum(len(t) for t in pr)} signos en clave): "
          f"con la clave, {m11:.0%} en palabras")
    for n in ABRIL_PRUEBA:
        cif = trozos(datos[n]["texto"])
        print(f"   {n} ({datos[n]['fecha']}): {nota(cif, lexico, CLAVE10):.0%}  " + " | ".join(leer(t, CLAVE10) for t in cif))
    print(f"   1000 claves al azar: media {sum(otras11) / len(otras11):.0%}, la mejor {otras11[-1]:.0%}; "
          f"con {m11:.0%} o más: {llegan11}.")
    print(f"   Control B, los paréntesis leídos como en 1909: {b11:.0%} en palabras.")
    frase = "no te olvides que te adoro con delirio y que solo pienso en ti"
    inv = {v: k for k, v in CLAVE10.items()}
    cif = "".join(inv.get(c, c) for c in frase.replace(" ", ""))
    esp = "".join(c + (" " if rng6.random() < 0.25 else "") for c in cif)
    vuelta = leer(esp.replace(" ", ""), CLAVE10)
    impresa = esp.replace("N", "(9)").replace("T", "1¦2").replace("σ", "(7)").replace("δ", "(2)").replace("κ", "(6)")
    print(f"   Control positivo: «{frase}»\n   cifrada: {impresa}\n   leída: {vuelta} → {cubre(vuelta, lexico) / len(vuelta):.0%} en palabras")
    v11 = ("pasa" if llegan11 < 5 and b11 < m11 else
           "se refuta" if llegan11 >= 50 or b11 >= m11 else "no se puede decir")
    print(f"   La clave ampliada, en los cinco de prueba: {v11}.")

    may = [t for n in MAYO for t in trozos(datos[n]["texto"])]
    m12 = nota(may, lexico, CLAVE10)
    rng7 = random.Random(SEED + 6)
    otras12 = sorted(nota(may, lexico, dict(zip(SIGNOS10, (rng7.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan12 = sum(x >= m12 for x in otras12)
    print(f"\n12a. Mayo de 1910, {', '.join(str(n) for n in MAYO)} ({sum(len(t) for t in may)} signos en clave), "
          f"con la clave de abril sin tocar: {m12:.0%} en palabras")
    for n in MAYO:
        cif = trozos(datos[n]["texto"])
        print(f"   {n} ({datos[n]['fecha']}): {nota(cif, lexico, CLAVE10):.0%}  " + " | ".join(leer(t, CLAVE10) for t in cif))
    print(f"   1000 claves al azar: media {sum(otras12) / len(otras12):.0%}, la mejor {otras12[-1]:.0%}; "
          f"con {m12:.0%} o más: {llegan12}.")
    v12a = "pasa" if llegan12 < 5 else "se refuta" if llegan12 >= 50 else "no se puede decir"
    print(f"   La clave de abril, en los cinco de mayo: {v12a}.")

    pb = [t for n in MAYO_PRUEBA for t in trozos(datos[n]["texto"])]
    seis = sum(t.count("6") for t in pb)
    por_letra = sorted(((nota(pb, lexico, CLAVE10 | {"6": x}), x) for x in LETRAS), reverse=True)
    puntos = dict((x, v) for v, x in por_letra)
    mejor_bv = max(puntos["b"], puntos["v"])
    print(f"12b. El 6 suelto, en los tres de después ({', '.join(str(n) for n in MAYO_PRUEBA)}; {seis} seises sueltos), "
          f"con cada una de las 25 letras:")
    puesto = {x: i + 1 for i, (_, x) in enumerate(por_letra)}
    print("   " + ", ".join(f"{x} {v:.1%}" for v, x in por_letra[:6])
          + f"; … b {puntos['b']:.1%} (puesto {puesto['b']}), c {puntos['c']:.1%} (puesto {puesto['c']})."
          + "\n   El léxico escribe la v como hoy: «tranvía», «olvides», «veamos» solo los reconoce con v.")
    for n in MAYO_PRUEBA:
        cif = trozos(datos[n]["texto"])
        print(f"   {n} ({datos[n]['fecha']}), con 6 = b: {nota(cif, lexico, CLAVE10B):.0%}  "
              + " | ".join(leer(t, CLAVE10B) for t in cif))
    frase = "no te olbides que te adoro y ben el sabado a berme con cuidado"
    inv = {v: k for k, v in CLAVE10B.items()}
    cif = "".join(inv.get(c, c) for c in frase.replace(" ", ""))
    esp = "".join(c + (" " if rng7.random() < 0.25 else "") for c in cif)
    vuelta = leer(esp.replace(" ", ""), CLAVE10B)
    impresa = esp.replace("N", "(9)").replace("T", "1¦2").replace("σ", "(7)").replace("δ", "(2)").replace("κ", "(6)")
    print(f"   Control positivo: «{frase}»\n   cifrada: {impresa}\n   leída: {vuelta} → {cubre(vuelta, lexico) / len(vuelta):.0%} en palabras")
    v12b = ("pasa" if por_letra[0][1] in ("b", "v") else
            "se refuta" if puntos["c"] >= mejor_bv else "no se puede decir")
    print(f"   El 6 suelto = b o v, en los tres de después: {v12b} (la mejor letra es la {por_letra[0][1]}).")

    jun = [t for n in JUNIO for t in trozos(datos[n]["texto"])]
    m13 = nota(jun, lexico, CLAVE10B)
    rng8 = random.Random(SEED + 7)
    otras13 = sorted(nota(jun, lexico, dict(zip(SIGNOS10, (rng8.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan13 = sum(x >= m13 for x in otras13)
    print(f"\n13. Junio de 1910, {', '.join(str(n) for n in JUNIO)} ({sum(len(t) for t in jun)} signos en clave), "
          f"con la clave de mayo sin tocar: {m13:.0%} en palabras")
    for n in JUNIO:
        cif = trozos(datos[n]["texto"])
        print(f"   {n} ({datos[n]['fecha']}): {nota(cif, lexico, CLAVE10B):.0%}  " + " | ".join(leer(t, CLAVE10B) for t in cif))
    print(f"   1000 claves al azar: media {sum(otras13) / len(otras13):.0%}, la mejor {otras13[-1]:.0%}; "
          f"con {m13:.0%} o más: {llegan13}.")
    print(f"   Sin decidir nada: la clave de abril (6 suelto = c) da {nota(jun, lexico, CLAVE10):.0%} en palabras.")
    frase = "te espero el sabado en la calle de siempre y no olbides que te adoro"
    inv = {v: k for k, v in CLAVE10B.items()}
    cif = "".join(inv.get(c, c) for c in frase.replace(" ", ""))
    esp = "".join(c + (" " if rng8.random() < 0.25 else "") for c in cif)
    vuelta = leer(esp.replace(" ", ""), CLAVE10B)
    impresa = esp.replace("N", "(9)").replace("T", "1¦2").replace("σ", "(7)").replace("δ", "(2)").replace("κ", "(6)")
    print(f"   Control positivo: «{frase}»\n   cifrada: {impresa}\n   leída: {vuelta} → {cubre(vuelta, lexico) / len(vuelta):.0%} en palabras")
    v13 = "pasa" if llegan13 < 5 else "se refuta" if llegan13 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en los cinco de junio: {v13}.")

    sep = [t for n in SEPT10 for t in trozos(datos[n]["texto"])]
    m14 = nota(sep, lexico, CLAVE10B)
    rng9 = random.Random(SEED + 8)
    otras14 = sorted(nota(sep, lexico, dict(zip(SIGNOS10, (rng9.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan14 = sum(x >= m14 for x in otras14)
    print(f"\n14. Septiembre de 1910, {', '.join(str(n) for n in SEPT10)} ({sum(len(t) for t in sep)} signos en clave), "
          f"con la clave de mayo sin tocar: {m14:.0%} en palabras")
    for n in SEPT10:
        print("   " + " | ".join(leer(t, CLAVE10B) for t in trozos(datos[n]["texto"])))
    print(f"   1000 claves al azar: media {sum(otras14) / len(otras14):.0%}, la mejor {otras14[-1]:.0%}; "
          f"con {m14:.0%} o más: {llegan14}.")
    v14 = "pasa" if llegan14 < 5 else "se refuta" if llegan14 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en el de septiembre: {v14}.")

    octu = [t for n in OCT10 for t in trozos(datos[n]["texto"])]
    m15 = nota(octu, lexico, CLAVE10B)
    rng10 = random.Random(SEED + 9)
    otras15 = sorted(nota(octu, lexico, dict(zip(SIGNOS10, (rng10.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan15 = sum(x >= m15 for x in otras15)
    print(f"\n15. Octubre de 1910, {', '.join(str(n) for n in OCT10)} ({sum(len(t) for t in octu)} signos en clave), "
          f"con la clave de mayo sin tocar: {m15:.0%} en palabras")
    for n in OCT10:
        print("   " + " | ".join(leer(t, CLAVE10B) for t in trozos(datos[n]["texto"])))
    print(f"   1000 claves al azar: media {sum(otras15) / len(otras15):.0%}, la mejor {otras15[-1]:.0%}; "
          f"con {m15:.0%} o más: {llegan15}.")
    v15 = "pasa" if llegan15 < 5 else "se refuta" if llegan15 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en el de octubre: {v15}.")

    oct2 = [t for n in OCT10B for t in trozos(datos[n]["texto"])]
    m16 = nota(oct2, lexico, CLAVE10B)
    rng11 = random.Random(SEED + 10)
    otras16 = sorted(nota(oct2, lexico, dict(zip(SIGNOS10, (rng11.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan16 = sum(x >= m16 for x in otras16)
    print(f"\n16. Octubre de 1910, {', '.join(str(n) for n in OCT10B)} ({sum(len(t) for t in oct2)} signos en clave), "
          f"con la clave de mayo sin tocar: {m16:.0%} en palabras")
    for n in OCT10B:
        print("   " + " | ".join(leer(t, CLAVE10B) for t in trozos(datos[n]["texto"])))
    print(f"   1000 claves al azar: media {sum(otras16) / len(otras16):.0%}, la mejor {otras16[-1]:.0%}; "
          f"con {m16:.0%} o más: {llegan16}.")
    v16 = "pasa" if llegan16 < 5 else "se refuta" if llegan16 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en el del 4 de octubre: {v16}.")

    oct3 = [t for n in OCT10C for t in trozos(datos[n]["texto"])]
    m17 = nota(oct3, lexico, CLAVE10B)
    rng12 = random.Random(SEED + 11)
    otras17 = sorted(nota(oct3, lexico, dict(zip(SIGNOS10, (rng12.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan17 = sum(x >= m17 for x in otras17)
    print(f"\n17. Octubre de 1910, {', '.join(str(n) for n in OCT10C)} ({sum(len(t) for t in oct3)} signos en clave), "
          f"con la clave de mayo sin tocar: {m17:.0%} en palabras")
    for n in OCT10C:
        print("   " + " | ".join(leer(t, CLAVE10B) for t in trozos(datos[n]["texto"])))
    print(f"   1000 claves al azar: media {sum(otras17) / len(otras17):.0%}, la mejor {otras17[-1]:.0%}; "
          f"con {m17:.0%} o más: {llegan17}.")
    v17 = "pasa" if llegan17 < 5 else "se refuta" if llegan17 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en el del 19 de octubre: {v17}.")

    oct4 = [t for n in OCT10D for t in trozos(datos[n]["texto"])]
    m18 = nota(oct4, lexico, CLAVE10B)
    rng13 = random.Random(SEED + 12)
    otras18 = sorted(nota(oct4, lexico, dict(zip(SIGNOS10, (rng13.choice(LETRAS) for _ in SIGNOS10)))) for _ in range(1000))
    llegan18 = sum(x >= m18 for x in otras18)
    print(f"\n18. Octubre de 1910, {', '.join(str(n) for n in OCT10D)} ({sum(len(t) for t in oct4)} signos en clave), "
          f"con la clave de mayo sin tocar: {m18:.0%} en palabras")
    for n in OCT10D:
        print("   " + " | ".join(leer(t, CLAVE10B) for t in trozos(datos[n]["texto"])))
    print(f"   1000 claves al azar: media {sum(otras18) / len(otras18):.0%}, la mejor {otras18[-1]:.0%}; "
          f"con {m18:.0%} o más: {llegan18}.")
    v18 = "pasa" if llegan18 < 5 else "se refuta" if llegan18 >= 50 else "no se puede decir"
    print(f"   La clave de mayo, en el del 27 de octubre: {v18}.")

    ok = (iguales == 0 and buena > azar[len(azar) // 2] and llegan10 < 5 and v11 == "pasa"
          and v12a == "pasa" and v12b == "pasa" and v13 == "pasa" and v14 == "pasa" and v15 == "pasa" and v16 != "se refuta" and v17 != "se refuta" and v18 != "se refuta")
    print("\nResultado:", "la clave pasa la prueba." if ok else "LA CLAVE NO PASA LA PRUEBA.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
