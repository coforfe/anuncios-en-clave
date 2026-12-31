"""Lee el anuncio de «F. B.» (El Liberal, Madrid, 16 de agosto de 1910, página 4) y pone a prueba su clave.

Uso: python3 -I analisis/leer_fb.py .

Es otra clave que la de «H. de S.» y «H. de A.»: las vocales van por cifras distintas y casi todas las consonantes
en claro, salvo la n, que va por una x, y la s y la d, que van por cifras. Encontrado el 31-12-2026 con el detector
mix() (palabras con letras y cifras alternadas), que se escribió para este anuncio.

Copia de la página (vista en el navegador integrado, ampliada; las dudas, en la nota del anuncio):
  M. G. x617c79 72pbrt9xt9 07- / 29 p9r90er6 0ar18 08t9- / 334' 8x18g6709, tr71t8 17x x6t- / t7c791 (80) 48181 08
  t6d7830 F. B.

Escrito el 31-12-2026, antes de medir:
  1. la clave se saca solo de la línea 3 y del principio de la 4 (AJUSTE): «8x18g6709» enseguida, «tr71t8» triste,
     «17x» sin, «x6t-t7c791» noticias. Sale: 9 = a, 8 = e, 7 = i, 6 = o (y u en «enseguida»), 1 = s, 0 = d, x = n;
     la t, la r, la g y la c van en claro;
  2. se lee con esa clave, sin tocarla, el resto del anuncio (PRUEBA). Las cifras 2, 3 y 4 no salen en el ajuste y
     se dejan sin leer. Aviso: la prueba no estaba tapada; se miró al copiar, aunque la clave no se ajustó con ella;
  3. se mide qué parte de lo leído se cubre con palabras castellanas de 3 letras o más (léxico: el Quijote), como en
     leer_hda.py, contra 1000 claves al azar sobre los mismos 7 signos (el 6 con dos letras al azar);
  4. control positivo: una frase en claro cifrada con la clave, con sus espacios quitados, y vuelta a leer.
Pasa si menos de 5 de 1000 claves al azar llegan a la clave en la prueba; se refuta si llegan 50 o más.
Necesita datos/raw/pg2000_es_quijote.txt (Proyecto Gutenberg n.º 2000, dominio público).
"""
import pathlib, random, re, sys, unicodedata

SEED = 20261231
AJUSTE = ["8x18g6709", "tr71t8", "17x", "x6tt7c791"]
PRUEBA = ["x617c79", "72pbrt9xt9", "0729", "p9r90er6", "0ar18", "08t9334", "80", "48181", "08", "t6d7830"]
SIGNOS = "9871" "0x" "6"
CLAVE = {"9": "a", "8": "e", "7": "i", "1": "s", "0": "d", "x": "n", "6": "ou"}
LETRAS = "abcdefghijlmnñopqrstuvxyz"
POSITIVO = "espero carta tuya enseguida no tengo noticias desde el domingo"


def llano(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "\0"))
    return "".join(c for c in t if not unicodedata.combining(c)).replace("\0", "ñ")


def cubre(s, lexico, clave, largo=3):
    """Letras de s que se cubren con palabras del léxico de 3 letras o más. Un signo con varias letras vale
    cualquiera de ellas dentro de cada palabra; un signo sin clave no lo cubre ninguna palabra."""
    mejor = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        mejor[i] = mejor[i - 1]
        for j in range(max(0, i - 16), i - largo + 1):
            formas = [""]
            for ch in s[j:i]:
                formas = [f + x for f in formas for x in clave.get(ch, ch if ch.isalpha() else "#")]
                if len(formas) > 64:
                    break
            if any(f in lexico for f in formas):
                mejor[i] = max(mejor[i], mejor[j] + i - j)
    return mejor[-1]


def nota(trozos, lexico, clave):
    return sum(cubre(t, lexico, clave) for t in trozos) / sum(len(t) for t in trozos)


def leer(t, clave):
    return "".join(clave.get(c, c)[0] if c in clave else c for c in t)


def main():
    raiz = pathlib.Path(sys.argv[1])
    q = raiz / "datos/raw/pg2000_es_quijote.txt"
    lexico = {w.replace("y", "i") for w in re.findall(r"[a-zñ]+", llano(q.read_text(encoding="utf-8")))}
    rng = random.Random(SEED)

    print("Ajuste (de aquí sale la clave):")
    for t in AJUSTE:
        print(f"  {t:12} → {leer(t, CLAVE)}")
    print("Prueba, con la clave sin tocar (el 6 se escribe o; 2, 3 y 4 quedan sin leer):")
    for t in PRUEBA:
        print(f"  {t:12} → {leer(t, CLAVE)}")

    n_aj, n_pr = nota(AJUSTE, lexico, CLAVE), nota(PRUEBA, lexico, CLAVE)
    azar = []
    for _ in range(1000):
        c = {s: "".join(rng.choice(LETRAS) for _ in range(2 if s == "6" else 1)) for s in SIGNOS}
        azar.append(nota(PRUEBA, lexico, c))
    llegan = sum(a >= n_pr for a in azar)
    print(f"\nCubierto con palabras de 3 letras o más: ajuste {n_aj:.0%}, prueba {n_pr:.0%}")
    print(f"1000 claves al azar en la prueba: media {sum(azar) / 1000:.0%}, la mejor {max(azar):.0%}, "
          f"llegan a la clave {llegan}")

    inversa = {v[0]: k for k, v in CLAVE.items()} | {"u": "6"}
    cifrada = "".join(inversa.get(ch, ch) for ch in POSITIVO.replace(" ", ""))
    print(f"Control positivo: {cifrada} → cubierto {nota([cifrada], lexico, CLAVE):.0%}")

    veredicto = "pasa" if llegan < 5 else ("se refuta" if llegan >= 50 else "queda sin decidir")
    print(f"\nResultado: la clave {veredicto} (pasa con menos de 5; se refuta con 50 o más).")
    return 0 if veredicto == "pasa" else 1


if __name__ == "__main__":
    sys.exit(main())
