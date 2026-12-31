"""Escribe datos/anuncios.csv y datos/transcripciones.md a partir de datos/anuncios.toml.

Uso: python3 -I analisis/crear_lista.py .
"""
import csv, pathlib, re, sys, tomllib

V = "https://hemerotecadigital.bne.es/hd/es/viewer?id={}&page={}"
SISTEMA = {"B": "vocales 5=a 4=e 3=i 2=o 1=u, y al revés", "A": "vocales 1=a 2=e 3=i 4=o 5=u",
           "A+": "vocales 1=a 2=e 3=i 4=o 5=u, y 7=r 8=s 9=t 0=n", "reves": "solo al revés",
           "radames": "vocal dos puestos después y consonante tres antes (b c d f g h j k l ll m n ñ p q r s t v x y z)",
           "invertido": "alfabeto invertido de 25 letras, sin k ni w (a=z, b=y…)", "desconocida": "sin descubrir",
           "nulas": "vocales 5=a 6=e 7=i 8=o 9=u; 1, 2, 3 y 4 de relleno, sin valor",
           "hda": "vocales 5=a 4=e 3=i 2=o 1=u; 6=c 7=r 8=l 9=m; (1)=n, 1¦2=t; espacios al azar",
           "fb": "vocales 9=a 8=e 7=i 6=o (y u); 1=s 0=d x=n; el resto en claro",
           "hda10": "vocales 5=a 4=e 3=i 2=o 1=u; 6=c 7=r 8=l 9=m; (9)=n (7)=s (2)=d (6)=c, 1¦2=t; espacios al azar",
           "hda10b": "vocales 5=a 4=e 3=i 2=o 1=u; 6=b (o v) 7=r 8=l 9=m; (9)=n (7)=s (2)=d (6)=c, 1¦2=t; espacios al azar"}
raiz = pathlib.Path(sys.argv[1])
datos = tomllib.loads((raiz / "datos/anuncios.toml").read_text(encoding="utf-8"))["anuncio"]

def periodico(a):
    return a["periodico"] + (f", n.º {a['numero']}" if "numero" in a else "")

def enlace(a):
    return V.format(a["id"], a["pagina"]) if a["id"] else ""

def impreso(t):
    """El anuncio como está en la página: un renglón por línea, (?) en lo dudoso."""
    t = re.sub(r"<<|>>|[{}]", "", t).replace("~", "(?)")
    return re.sub(r"\s+/\s+", "\n", t)

with open(raiz / "datos/anuncios.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["n", "fecha", "periodico", "pagina", "enlace", "sistema", "firma", "tipo", "visto_en", "lectura"])
    for a in datos:
        w.writerow([a["n"], a["fecha"], periodico(a), a["pagina"], enlace(a), SISTEMA[a["sistema"]], a["firma"], "sin leer" if a["sistema"] == "desconocida" else "amor",
                    "página" if a["texto"] else "solo extracto del buscador", a["lectura"].replace(" // ", " ")])

md = ["# Transcripciones", "",
      "Los anuncios copiados signo a signo de la página, con su lectura. Archivo generado: se cambia `anuncios.toml` y se ejecuta `analisis/crear_lista.py`.", "",
      "**Signos.** En la copia, (?) marca lo que se ve mal o es dudoso. En la lectura, [palabra] la ponemos nosotros, [?palabra] es dudosa, "
      "[...] no se puede leer y [... 3] son tres palabras sin leer. La puntuación y las mayúsculas de la lectura son nuestras.", ""]
for a in datos:
    md += [f"## {a['n']}. {a['fecha']}, *{a['periodico']}*" + (f", n.º {a['numero']}" if "numero" in a else "") + f", p. {a['pagina']}", ""]
    md += [("[Ver la página en la BNE](" + enlace(a) + ") · " if a["id"] else "") + f"Clave: {SISTEMA[a['sistema']]}" + (f" · Firma: {a['firma']}" if a["firma"] else " · Sin firma"), ""]
    if a["texto"]:
        md += ["```text", impreso(a["texto"]).replace(" // ", "\n\n"), "```", ""]
    md += ["**Lectura.** " + a["lectura"].replace(" // ", "\n\n"), ""]
    if a.get("erratas"):
        md += ["Leído como errata o con otra grafía: " + "; ".join(f"`{k.rstrip('~')}` → «{v}»" for k, v in a["erratas"].items()) + ".", ""]
    if a.get("nota_es"):
        md += [a["nota_es"], ""]
(raiz / "datos/transcripciones.md").write_text("\n".join(md), encoding="utf-8")

serie = [a for a in datos if a["grupo"] == "serie"]
print(len(datos), "anuncios;", len(serie), "de la serie 1908-09;", sum(bool(a["texto"]) for a in datos), "vistos en la página")
assert len(datos) == 93 and len(serie) == 22 and len({a["n"] for a in datos}) == 93
