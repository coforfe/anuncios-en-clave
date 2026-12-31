"""Escribe README.es.md y README.md: el texto está aquí y los anuncios, en datos/anuncios.toml.

Uso: python3 -I analisis/crear_readme.py .
"""
import datetime, pathlib, re, sys, tomllib

raiz = pathlib.Path(sys.argv[1])
A = tomllib.loads((raiz / "datos/anuncios.toml").read_text(encoding="utf-8"))["anuncio"]
V = "https://hemerotecadigital.bne.es/hd/es/viewer?id={}&page={}"
BNE = "https://hemerotecadigital.bne.es/hd/es/"
F_LIB, F_BUF = BNE + "card?sid=ffc97910-eb5d-4002-a605-568b9a18499f", BNE + "card?sid=1f6970e3-8448-49b7-9377-c6b64160ecb5"
F_ABC, F_BYN = BNE + "issn/1136-0143", BNE + "issn/0006-4572"
F_COR, F_NAC = BNE + "issn/1137-1188", BNE + "issn/2387-0583"
N_COR, N_NAC = V.format("fb0d3c09-3889-49fc-a4a4-b981e34e790c", 3), V.format("14d746d8-6377-4cd7-9874-66fbc1f33f87", 3)
N_NEZ = V.format("76543223-cf6d-4f8f-a183-d7a962ad51c1", 11)
F_NM = BNE + "card?sid=570e5b95-6263-465a-ad29-59002db00b3b"
MES = {"es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
       "en": "January February March April May June July August September October November December".split()}
CORTA = {"es": "ene feb mar abr may jun jul ago sep oct nov dic".split(), "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()}
CLAVE = {"es": {"B": "54321 y revés", "A": "12345", "A+": "12345 y 7890", "reves": "Solo al revés",
                "radames": "Vocales y consonantes corridas", "invertido": "Alfabeto invertido", "desconocida": "Sin descubrir",
                "nulas": "56789 con relleno", "hda": "54321 y 6789", "hda10": "54321 y 6789, con paréntesis",
                "hda10b": "54321 y 6789, con paréntesis; 6 = b", "fb": "9876, 1, 0 y x"},
         "en": {"B": "54321, backwards", "A": "12345", "A+": "12345 and 7890", "reves": "Just backwards",
                "radames": "Vowels and consonants shifted", "invertido": "Reversed alphabet", "desconocida": "Not found",
                "nulas": "56789 with padding", "hda": "54321 and 6789", "hda10": "54321 and 6789, with brackets",
                "hda10b": "54321 and 6789, with brackets; 6 = b", "fb": "9876, 1, 0 and x"}}

def fecha(a, i, corta=False):
    d = datetime.date.fromisoformat(a["fecha"])
    if corta:
        return f"{d.day}&nbsp;{CORTA[i][d.month-1]}&nbsp;{d.year}"
    return f"{d.day} de {MES['es'][d.month-1]} de {d.year}" if i == "es" else f"{d.day} {MES['en'][d.month-1]} {d.year}"

def estado(a, i):
    if not a["texto"]:
        return ("Un trozo", "A fragment")[i == "en"]
    if a["sistema"] == "desconocida":
        return ("Sin leer", "Unread")[i == "en"]
    mal = re.search(r"\[\?|\[\.\.\.", a["lectura"])
    return (("Casi entero", "Almost all") if mal else ("Entero", "All"))[i == "en"]

def impreso(t):
    return re.sub(r"\s+/\s+", "\n", re.sub(r"<<|>>|[{}]", "", t).replace("~", "(?)"))

def marcado(t):
    """Copia con las palabras en clave en negrita (para las cartas casi en claro de Radamés)."""
    out = []
    for x in re.split(r"(<<.*?>>)", t, flags=re.S):
        out.append(x[2:-2] if x.startswith("<<") else re.sub(r"([^\s,.;:?!¿¡]+)", r"**\1**", x))
    return impreso("".join(out))

def cita(t):
    return "> " + t.replace(" // ", "\n>\n> ")

def palabras(a):
    """Palabras impresas, contando la firma. Las partidas entre dos renglones cuentan una vez."""
    t = re.sub(r"~?-\s*/\s*", "", a["texto"])
    return len([p for p in re.sub(r"<<|>>|[{}~]|\s//?\s|—|\.\.\.|\(sigue\)\.?", " ", t).split() if re.search(r"\w", p)])

LINEA = {"es": {"El Liberal": "republicano moderado, de izquierda", "ABC": "monárquico y conservador, de derecha", "El Gran Bufón": "humor crítico, sin partido",
                "Nuevo Mundo": "revista gráfica de actualidad, sin línea política conocida"},
         "en": {"El Liberal": "moderate republican, on the left", "ABC": "monarchist and conservative, on the right", "El Gran Bufón": "critical humour, no party",
                "Nuevo Mundo": "illustrated news weekly, no known political line"}}

def imagen(a):
    """Recorte del anuncio, si está en docs/img/ (n.º y fecha: 01_1908-01-10.png o .jpg)."""
    for ext in ("png", "jpg"):
        f = f"docs/img/{a['n']:02d}_{a['fecha']}.{ext}"
        if (raiz / f).exists():
            return f
    return ""

def tabla(i):
    cab = ("| N.º | Fecha | Periódico | Firma | De qué trata | Palabras | Qué se lee |" if i == "es" else
           "| No. | Date | Newspaper | Signed | What it says | Words | How much is read |")
    f = [cab, "|:---:|:---:|:---:|:---:|:---|:---:|:---:|"]
    for a in A:
        f.append(f"| {a['n']} | {fecha(a, i, True)} | *{a['periodico'].replace(' ', '&nbsp;')}* | {a['firma'].replace(' ', '&nbsp;') or '—'} | [{a['asunto_'+i]}](#a{a['n']}) | {palabras(a) or '—'} | {estado(a, i).replace(' ', '&nbsp;')} |")
    return "\n".join(f)

def ficha(a, i):
    es = i == "es"
    d = fecha(a, i)
    num = (f", n.º {a['numero']}" if es else f", no. {a['numero']}") if "numero" in a else ""
    firma = (f"Firma: {a['firma']}" if es else f"Signed: {a['firma']}") if a["firma"] else ("Sin firma" if es else "Unsigned")
    o = [f'<a id="a{a["n"]}"></a>', "", f"### {a['n']} · {d} · {a['asunto_'+i]}", "",
         f"**{a['periodico']}**, Madrid{num}, p. {a['pagina']} ({LINEA[i][a['periodico']]})  ",
         f"*{firma} · {(('Sin leer' if es else 'Unread') if a['sistema'] == 'desconocida' else ('Mensaje de amor' if es else 'Love message'))} · {'Clave' if es else 'Key'}: {CLAVE[i][a['sistema']][0].lower() + CLAVE[i][a['sistema']][1:]}"
         + (f" · {palabras(a)} {'palabras' if es else 'words'}" if a["texto"] else "") + "*", ""]
    v = V.format(a["id"], a["pagina"])
    if imagen(a):
        alt = (f"Recorte del anuncio en {a['periodico']}, {d}" if es else f"Clipping of the notice in {a['periodico']}, {d}")
        pie = (f"Foto: Biblioteca Nacional de España, {a['periodico']}, {d}, p. {a['pagina']}, CC BY 4.0; recortada." if es else
               f"Photo: Biblioteca Nacional de España, {a['periodico']}, {d}, p. {a['pagina']}, CC BY 4.0; cropped.")
        o += [f'<p align="center"><a href="{v.replace("&", "&amp;")}"><img src="{imagen(a)}" alt="{alt}"></a><br><sub>{pie}</sub></p>', ""]
    largo = a["grupo"] in ("micape", "radames") or a["modo"] == "palabra"      # casi todo en claro: la copia va plegada
    if a["texto"] and largo:
        copia = marcado(a["texto"]) if a["grupo"] == "radames" else impreso(a["texto"])
        o += [f"<details><summary><b>{'Cómo salió impreso' if es else 'As printed'}</b></summary>", "", cita(copia), "", "</details>", ""]
    elif a["texto"]:
        o += ["**Cómo salió impreso**" if es else "**As printed**", "", "```text", impreso(a["texto"]), "```", ""]
    o += ["**Qué dice**" if es else "**What it says**", ""]
    if es:
        o += [cita(a["lectura"]), ""]
    else:
        ing = cita(" // ".join(f"*{x}*" for x in a["lectura_en"].replace("*", "").split(" // ")))
        o += [cita(a["lectura"]), "", "**In English**", "", ing, ""] if largo else [cita(a["lectura"]), ">", ing, ""]
    if a.get("nota_"+i):
        o += [a["nota_"+i], ""]
    if a["n"] == 25:
        o += [NEZ[i], ""]
    o += [(f"➜ [{'Ver la página en la BNE' if es else 'See the page at the BNE'}]({v}) · " if a["id"] else "")
          + ("[↑ Todos los anuncios](#todos)" if es else "[↑ All the notices](#todos)"), "", "---", ""]
    return "\n".join(o)

def ano(x, i):
    return "\n".join(ficha(a, i) for a in A if a["fecha"].startswith(x))

FOTO = ({"es": "Los recortes son «Imágenes procedentes de los fondos de la Biblioteca Nacional de España», con licencia CC BY 4.0; solo se han recortado y ampliado.",
         "en": "The clippings are “Imágenes procedentes de los fondos de la Biblioteca Nacional de España”, under CC BY 4.0; they have only been cropped and enlarged."}
        if any(imagen(a) for a in A) else
        {"es": "Aquí no se reproduce ninguna imagen.", "en": "No image is reproduced here."})
NEZ = {"es": f"""**Uno que no contamos.** En el mismo número de *El Gran Bufón* que Pepillo (22 de febrero de 1913, p. 15) se lee: «CAPAZ soy de no volver si estuviera seguro de 38910. Nez.» El 38910 **está sin leer**: con la clave de Pepillo daría «istan», que no dice nada. No fuimos los únicos. Dos semanas después ([n.º 12]({N_NEZ}), 8 de marzo, p. 11) le contestaron en el mismo periódico: «NEZ. Tu anuncio del Gran Bufón del día 22 Febrero no lo pude entender. ¡Ni nadie! Te espera… sentada, tu Oreille.» *Nez* y *oreille* son «nariz» y «oreja» en francés.""",
       "en": f"""**One we do not count.** The same issue of *El Gran Bufón* that carries Pepillo (22 February 1913, p. 15) says: «CAPAZ soy de no volver si estuviera seguro de 38910. Nez.» (I am capable of not coming back if I were sure of 38910.) The 38910 **remains unread**: with Pepillo's key it would give “istan”, which means nothing. We were not the only ones. Two weeks later ([no. 12]({N_NEZ}), 8 March, p. 11) came a reply in the same paper: «NEZ. Tu anuncio del Gran Bufón del día 22 Febrero no lo pude entender. ¡Ni nadie! Te espera… sentada, tu Oreille.» (I could not understand your notice of 22 February. Nor could anyone! Waiting for you… sitting down, your Oreille.) *Nez* and *oreille* are French for “nose” and “ear”."""}

vistos = sum(bool(a["texto"]) for a in A)
enteros = sum(estado(a, "es") == "Entero" for a in A)
dud = sum(len(re.findall(r"\[\?", a["lectura"])) for a in A)
serie = [a for a in A if a["grupo"] == "serie"]
firmados = sum(bool(a["firma"]) for a in serie)
lib = sum(a["periodico"] == "El Liberal" for a in A)
nm = sum(a["periodico"] == "Nuevo Mundo" for a in A)
sinleer = [a for a in A if a["sistema"] == "desconocida"]
amor = len(A) - len(sinleer)
rad = [a for a in A if a["grupo"] == "radames"]
hda = [a for a in A if a["grupo"] == "hda"]
assert (len(A), vistos, len(serie), nm, len(sinleer), len(rad), len(hda)) == (98, 97, 22, 29, 2, 23, 40)

ES = f'''# Anuncios en clave en la prensa española antes de la Guerra Civil (hasta julio de 1936)

[English](README.md) · **Español**

«Escríbeme lo que te sucede; te adoro con locura.» El 4 de octubre de 1908 esa frase salió impresa en *El Liberal* de Madrid, a la vista de todo el mundo. Pero salió así: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`.

<table>
<tr>
<td align="center" valign="middle" width="40%"><a href="docs/img/17_1908-10-04.png"><img src="docs/img/17_1908-10-04.png" width="320" alt="Recorte del anuncio de El Liberal del 4 de octubre de 1908"></a><br><sub><b>El anuncio</b>, tal como salió impreso.</sub></td>
<td align="center" valign="middle"><a href="docs/img/17_1908-10-04_pagina.png"><img src="docs/img/17_1908-10-04_pagina.png" width="420" alt="Página 6 de El Liberal del 4 de octubre de 1908, con el anuncio en un recuadro rojo"></a><br><sub><b>La página entera</b>, la 6 de ese día. El anuncio está en el recuadro rojo. Pulsa para ampliar.</sub></td>
</tr>
</table>

<sub>Imágenes: Biblioteca Nacional de España, Hemeroteca Digital, *El Liberal*, 4 de octubre de 1908, p. 6, CC BY 4.0. El recuadro rojo es nuestro.</sub>

Por lo que cuentan, sus autores no podían verse ni hablar con libertad. Les quedaba un recurso: poner un anuncio por palabras y disfrazarlo un poco. Aquí están reunidos los **{len(A)} anuncios en clave** que hemos encontrado en la prensa española anterior a la Guerra Civil: {amor} leídos y {len(sinleer)} sin leer. Hemos buscado hasta julio de 1936, pero todos los encontrados son de entre 1907 y 1913. De cada uno se da la copia, la lectura y lo que no se entiende.

**Por qué cuesta encontrarlos.** El anuncio ocupa menos del 0,3 % de la página, entre decenas de anuncios por palabras y de reclamos de comercios. No lleva ninguna marca que lo distinga. Y el texto que la máquina de la Biblioteca Nacional ha leído en esa página dice «Arucol noc oroda t i . Edecus t4 ql4 ol 43cr3b4m4;»: confunde letras y números, así que buscar por palabras falla a menudo. Hay que dar con la página, mirarla y copiar el anuncio a mano.

**Ir a:** [Cómo están escritos](#clave) · [Todos los anuncios](#todos) · [Por tipo de mensaje](#amor) · [Uno a uno, por fecha](#uno) · [Después de 1913](#despues) · [Los periódicos y su línea política](#periodicos) · [Fiabilidad y límites](#limites) · [Durante la guerra →](guerra.es.md)

**El estudio, en tres etapas.** Esta página es la primera. La segunda [ya está empezada](guerra.es.md) y la tercera está por hacer.

1. **Antes de la guerra**, hasta el 17 de julio de 1936: es lo que hay aquí. Entre 1914 y 1936 aún no hemos encontrado ninguno: contamos [qué hemos mirado](#despues).
2. **[Durante la guerra](guerra.es.md)**, del 18 de julio de 1936 al 1 de abril de 1939: una primera mirada a la prensa, sin ningún mensaje cifrado por ahora. En un capítulo aparte irán los mensajes militares en cifra.
3. **Después de la guerra.**

> **Qué fiabilidad tienen.** Hemos mirado {vistos} de los {len(A)} anuncios en la página digitalizada, ampliada; el de *ABC* solo lo conocemos por un trozo. Las lecturas son de un modelo de Claude y **falta que las revise una persona experta**. No se intenta averiguar quiénes eran los firmantes, que usan iniciales o apodos.

<a id="clave"></a>

## Cómo están escritos

Son claves muy sencillas. No resistían a un lector con paciencia. Suponemos que bastaba con que un familiar o un vecino pasara de largo. En *El Liberal* y *El Gran Bufón* hay dos trucos, solos o juntos: **cambiar las vocales por números** y **escribir al revés**. En *Nuevo Mundo* se **cambia cada letra por otra**, corriendo el alfabeto o dándole la vuelta; y en una carta las vocales van en números, **con otros números de relleno**. A finales de 1909, en *El Liberal*, alguien pasa a números **también algunas consonantes** y pone los espacios donde no van. En abril de 1910 añade **cifras entre paréntesis** para otras cuatro consonantes, y en mayo el 6 solo pasa a ser b. En agosto de 1910, en el mismo periódico, otro anunciante, «F. B.», usa **otros números para las vocales** y escribe la n con una x.

| Clave | Cómo funciona | Ejemplo | Anuncios |
|:---:|:---|:---:|:---:|
| **Solo al revés** | Las letras de cada palabra, de la última a la primera. En el 1 y el 3 va también al revés el orden de las palabras. | `noisap noc` → con pasión | 1, 2, 3 y 26 |
| **Números 54321, y al revés** | 5 = a, 4 = e, 3 = i, 2 = o, 1 = u. Las palabras con números van hacia delante; las que no llevan números, al revés. Y el mensaje se lee empezando por el final. | `c2m2 erpmeis` → siempre como | 4 a 24 |
| **Números 12345** | 1 = a, 2 = e, 3 = i, 4 = o, 5 = u. Solo en algunas palabras; el resto va en claro. | `c1r3ñ4` → cariño | 27 y 28 |
| **Números 12345 y 7890** | Como la anterior, y además 7 = r, 8 = s, 9 = t, 0 = n. | `0202` → nene | 25 |
| **Vocales y consonantes corridas** | Cada vocal se escribe con la que va dos puestos después (a → i, e → o, i → u, o → a, u → e). Cada consonante, con la que va tres puestos antes en b c d f g h j k l ll m n ñ p q r s t v x y z, donde la «ll» es una letra. Solo en algunas palabras. | `zui` → día | 33 a 48 y 50 a 56 |
| **Alfabeto invertido** | a = z, b = y, c = x…, en un alfabeto de 25 letras sin k ni w. Casi todo el anuncio. | `zoñz` → alma | 29, 30 y 57 |
| **Números 56789, con relleno** | 5 = a, 6 = e, 7 = i, 8 = o, 9 = u. Los números 1, 2, 3 y 4 no valen nada: se meten entre las letras para despistar. Solo en algunas palabras. | `42v6r1t6` → verte | 49 |
| **Números 54321 y 6789** | Las vocales como en la de 54321 (5 = a, 4 = e, 3 = i, 2 = o, 1 = u), y además 6 = c, 7 = r, 8 = l y 9 = m. Dos signos raros: (1) = n y 1¦2 (en la imprenta, la fracción ½) = t. Los espacios caen en cualquier sitio. Va mezclado con texto en claro. De septiembre al 4 de octubre, muchas palabras van además al revés. | `9294 (1) 1¦2 2` → momento | 58 a 76 |
| **Números 54321 y 6789, con paréntesis** | La misma, con cifras solas entre paréntesis para cuatro consonantes: (9) = n, (7) = s, (2) = d y (6) = c. La n ya no es (1). | `(6) 2 (9)` → con | 77 a 82 |
| **Números 54321 y 6789, con paréntesis y 6 = b** | La de abril, pero el 6 sin paréntesis es b, que vale también v: suenan igual. La c es siempre (6). | `1¦2 75 (9) 635 (7)` → tranvías | 83 a 92 |
| **Números 9876, 1, 0 y x** | 9 = a, 8 = e, 7 = i, 6 = o (y también u), 1 = s, 0 = d y x = n. Las demás letras van en claro, dentro de la misma palabra. | `tr71t8` → triste | 93 |
| **Sin descubrir** | Grupos de letras que no salen con ninguna de estas claves ni con otras sencillas que probamos. | — | 31 y 32 |

### Un ejemplo, paso a paso

El anuncio [17](#a17) empieza en claro y termina con esto: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`

1. **Números por vocales:** t4 → te, q14 → que, 4scr3b4m4 → escríbeme.
2. **Dar la vuelta a las palabras que no llevan números:** Arucol → locura, noc → con, oroda → adoro, Edecus → sucede, ol → lo.
3. **Leer desde el final:** «Escríbeme lo que te sucede; te adoro con locura.»

### Detalles curiosos

- **La «ch» era una sola letra.** Al dar la vuelta a «noche» sale `echón`, y a «dichosos», `sosochid`: la *ch* queda entera, como en el alfabeto de entonces. No siempre lo cumple: «echas» sale `sahce`.
- **El 3 vale también por «y»**, y hay números que son números de verdad: «3 días», «8 1/2».
- **También la «ll» era una letra.** En la clave de Radamés la «ñ» se escribe `ll` y la «ll» se escribe `j`: «señalitas» sale `pollihuqip` y «llegaré», `jociño`.
- **Letras sueltas.** S es un lugar donde se veían: en el anuncio [21](#a21) le pide «que fueras hoy a S». C y H parecen otros lugares o casas; eso es una deducción. No sabemos qué son «2.ª», «3.ª», «primera» y «segunda».
- **Espacios para despistar.** En la serie de H. de A. los espacios caen en cualquier sitio: `s4p5757 1¦2 41 (1) 9294 (1) 1¦2 2` se lee «separarte un momento». Y un anuncio corrige al anterior: «Anterior errata, en lugar oandera, bandera» ([61](#a61)). El signo de la t parece la fracción ½ de la imprenta: en octubre va detrás de las horas («hoy 4 1¦2», [64](#a64)) y en diciembre vale t. Es una deducción.

<a id="todos"></a>

## Todos los anuncios

Van por fecha. El número de cada uno no cambia al añadir otros: del 1 al 28 son los primeros que encontramos, del 29 al 57, los de *Nuevo Mundo*, que vinieron después, del 58 al 92, la serie de H. de A., el 93, de «F. B.», y del 94 al 98, otros cinco de H. de A., los últimos que han aparecido.

{tabla("es")}

La copia completa está también en [datos/transcripciones.md](datos/transcripciones.md), y la lista para hoja de cálculo, en [datos/anuncios.csv](datos/anuncios.csv).

<a id="amor"></a>

## Por tipo de mensaje

**Cartas de amor: {amor}.** No hemos forzado el reparto: todos los que se leen son mensajes de amor. El de *ABC* se pone aquí por el trozo que se conoce. Hay cinco historias que se siguen de un anuncio a otro:

- **El novio de *El Liberal*, 1908-1909** ([3](#a3) a [24](#a24)). Son 22 anuncios en quince meses. Leídos seguidos cuentan una historia: un hombre pasa por delante de una casa esperando que ella se asome, se citan en un sitio que llama S, ella cae enferma, luego él, hay un disgusto serio, y meses después le pide una carta que irá a recoger a medianoche en mitad de la calle. Creemos que es siempre la misma pareja, pero es una deducción: coinciden la clave, el periódico, los lugares (S, C, H) y las frases. Solo {firmados} de los 22 van firmados, y los {firmados}, por «H. de S.».
- **H. de A., en *El Liberal*, septiembre de 1909 a octubre de 1910** ([67](#a67) a [70](#a70), [65](#a65), [64](#a64), [66](#a66), [71](#a71), [72](#a72), [58](#a58), [73](#a73), [74](#a74), [59](#a59) a [62](#a62), [75](#a75), [63](#a63), [76](#a76), [77](#a77) a [82](#a82), [83](#a83) a [87](#a87), [88](#a88) a [92](#a92), [94](#a94) a [98](#a98)). {len(hda)} anuncios: diecinueve del 14 de septiembre al 31 de diciembre de 1909, el primero cinco semanas después del último de «H. de S.», seis de abril de 1910, cinco de mayo, cinco de junio, uno de septiembre y cuatro de octubre. De enero a marzo de 1910 la BNE no tiene ejemplares en abierto de *El Liberal*. Escribe sin h («asta», «oi», «elado», «ambriento») y cita dos veces un sitio en claro, «plagran», que no sabemos qué es. Él está enfermo y desesperado. Hablan de un entierro, de unos «dichos», de la boda de una sobrina, de ir al teatro si H va «con capa» y no «con gabán», de una señal con una bandera, de una carta que él quiere entregarle y del bigote que se quemó al rizárselo. El del 31 de diciembre la llama «abuela», habla de un «rorro» y él se llama «abuelastro». En abril de 1910 la clave cambia un poco, pero las frases son las mismas («te adoro con delirio», «con locura», «Siempre»): él se va al campo, le pregunta si se hace «la interesante» y le dice que se prodiga demasiado. En mayo cuenta que la portera no ha visto a nadie, le pide que no salga «viernes y 13» y que tenga cuidado con «tranvías, apreturas y tíos»; dos veces dice que fue «en moto». En junio le dice que se volvió loco con tanto movimiento de «visillos» y que ha tomado una habitación «mientras dure la obra», en un sitio donde «no te verá nadie». En septiembre, tras dos meses y medio sin anuncios suyos, le dice que está «un poco mejor» y le manda «mil besos». En octubre: «Dos noches sin verte; ¿ya está bien? ¿Me olvidas?», y al día siguiente, «cuando más deseos tengo de verte, se divierte la suerte conmigo». El 19 le avisa de que por la mañana «se estera» en «ese» (quizá el sitio S), «te lo advierto para que no vayas», y de que por la tarde está libre. El 27, casi todo en claro: «otro día no me hubiera importado tanto tu ausencia como ayer», y en clave, «tan desgraciado como siempre». Solo uno va firmado, «H. de A.». Puede ser el mismo novio de 1908-1909: el mismo periódico, los mismos números para las vocales y frases parecidas («no me olvides ni un momento», «delirio»), el sitio S y, en los primeros, palabras escritas al revés. Es una deducción.
- **La carta a Micape, 1913** ([27](#a27) y [28](#a28)). Un hombre que firma «C.» escribe a «Micape» largas cartas partidas en siete u ocho anuncios seguidos. Casi todo va en claro, en estilo de telegrama. Solo pone en números lo que más le compromete o le duele.
- **C., en *Nuevo Mundo*, 1907** ([29](#a29), [30](#a30) y [57](#a57)). Anuncios casi enteros en clave, firmados «C.» y escritos en femenino. Los de junio y julio van justo debajo de una carta de Radamés; el de agosto, no. Puede que sea ella quien le contesta, pero es una deducción. No hay nada que la una al C. de Micape, que escribe en otro periódico cinco años después. Con la misma clave hay al menos tres anuncios en *ABC* de agosto y septiembre de 1907; el buscador de la BNE da trozos que se leen («volver», «ilusión», «verte», «te quiero con verdadero…»), pero esas páginas solo se ven en la BNE y **no las hemos visto**.
- **Radamés, en *Nuevo Mundo*, 1908-1911** ([33](#a33) a [48](#a48) y [50](#a50) a [56](#a56)). Son {len(rad)} cartas casi todas en claro, con unas pocas palabras en clave: el día en que llegará, una cama, unos pisotones y, sobre todo, las «señalitas» que ella debe poner en sus anuncios, como «un punto después del María de la firma». El buscador encuentra unas 33 cartas firmadas por Radamés entre junio de 1907 y diciembre de 1909, y al menos otras diez de 1910 y 1911; las últimas hablan de una «temporada» y de un palco. Aquí van solo las {len(rad)} que tienen clave y hemos visto en la página.
- **Los otros seis van sueltos:** [1](#a1), [2](#a2), [25](#a25), [26](#a26), [49](#a49) y [93](#a93). El 49 es una carta firmada «Zaragoza» en *Nuevo Mundo*, 1907, con una clave que no sale en ningún otro. El 93 lo firma «F. B.» en *El Liberal* el 16 de agosto de 1910, también con una clave propia: pide a «M. G.» que le diga dónde está y dice que está «triste sin noticias». No dice que sea de amor; es una deducción.

**Sin leer: {len(sinleer)}.** Uno de C. de 1908 ([31](#a31)), que solo termina en claro («conseguiremos. Siempre»), y quince grupos de letras sin firma ([32](#a32)).

**Otros mensajes: ninguno.** Solo hay una [noticia de 1896](#otros) que prueba que existieron.

<a id="uno"></a>

## Uno a uno, del más antiguo al más reciente

Cómo leer las fichas: en la copia, (?) marca lo que se ve mal o es dudoso. En la lectura, [palabra] la ponemos nosotros, [?palabra] es dudosa, [...] no se puede leer y [... 3] son tres palabras sin leer. La puntuación es nuestra. En las palabras de cada anuncio se cuenta también la firma. En las cartas de Radamés, que van casi en claro, las palabras en clave van en negrita.

<a id="otros"></a>

### Antes, en 1896 · Una noticia sobre estafadores

**La Correspondencia de España** y **El Nacional**, Madrid, 21 de agosto de 1896, p. 3  
*No es un anuncio: es una noticia sobre anuncios*

[*La Correspondencia de España*]({N_COR}) contó cómo se entendían unos estafadores de Madrid con sus cómplices, presos en Inglaterra: ponían en periódicos madrileños «anuncios convenidos entre ellos», y les contestaban con otros en *The Times*. Otra trama usaba números de lotería que en realidad eran nombres propios. [*El Nacional*]({N_NAC}) dio la misma noticia ese día. No hemos localizado los anuncios.

[↑ Todos los anuncios](#todos)

---

{ano("1907", "es")}
{ano("1908", "es")}
{ano("1909", "es")}
{ano("1910", "es")}
{ano("1911", "es")}
{ano("1913", "es")}
<a id="despues"></a>

## Después de 1913: qué hemos buscado hasta la guerra

**No hemos encontrado ningún anuncio en clave entre 1914 y julio de 1936.** Hemos mirado 100 ejemplares de cinco diarios de Madrid, muy pocos para veintidós años. Interesaban sobre todo los meses anteriores a la guerra, por si alguien usaba los anuncios para pasar mensajes ocultos.

| Periódico | Fechas | Ejemplares | Vistos en la imagen | Solo texto automático |
|:---:|:---:|:---:|:---:|:---:|
| *El Liberal* | 1914‑1935 | 66 | 36 | 30 |
| *El Liberal* | Enero a julio de 1936 | 11 | 11 | 0 |
| *La Voz* | Marzo y julio de 1936 | 14 | 2 | 12 |
| *Ahora* | Julio de 1936 | 6 | 1 | 5 |
| *La Libertad* | Marzo de 1936 | 2 | 0 | 2 |
| *Heraldo de Madrid* | Marzo de 1936 | 1 | 1 | 0 |
| **Total** | | **100** | **51** | **49** |

**Cómo se ha mirado.** «En la imagen» quiere decir que ampliamos una parte de la página, casi siempre la de los mensajes personales, no el periódico entero. En los demás ejemplares solo se leyó, a veces en parte, el texto que saca la máquina, que tiene muchos errores: ahí el resultado está sin comprobar. En *El Liberal* de 1914 a 1935 buscamos además, con un programa, números dentro de palabras y palabras al revés. Lo probamos antes con dos páginas de 1908 y 1913 que sí tienen clave, y la reconoció en las dos.

**Qué se ve.** La gente seguía mandándose mensajes por el periódico, pero en claro. En *El Liberal* de 1914 a 1918 van mezclados con los demás anuncios. Más tarde tienen un apartado propio, «Correspondencia»: el primero que hemos visto es del 23 de mayo de 1920, y sigue ahí el 18 de julio de 1936. En los años treinta parecen menos y más cortos. Es una impresión de pocos días, no un recuento.

**Otras revistas (30 de diciembre de 2026).** Los mensajes personales siguieron también en *Mundo Gráfico* (de 1912 a 1928 por lo menos) y en *La Tribuna* (de 1916 a 1921). Hemos pasado un programa por el texto automático de 8 páginas con mensajes personales de 1914 a 1922 (*Mundo Gráfico*, *La Tribuna*, *La Nación* y *Nuevo Mundo*): no salió ninguna palabra en clave, solo errores de la máquina. Y hemos hecho 6 búsquedas más con palabras corrientes escritas con las claves de números (por ejemplo `m5ñ5n5`, mañana): dieron la carta [49](#a49), de 1907, y nada después de 1913. Después pasamos el programa, con una lista de palabras castellanas y nuestras claves, por las 82 páginas con mensajes personales de 1914 a 1935 que da el buscador: ninguna tiene un texto en clave que el programa pueda ver. No ve claves nuevas ni páginas donde la máquina lee muy mal, así que no prueba que no haya ninguno.

**Qué no se puede decir.** No hemos visto nada que pruebe mensajes de conspiración, pero tampoco podemos descartarlos. Una frase normal, pactada de antemano, no se distingue de un anuncio corriente. Puede haber claves en los días que no hemos mirado, o de un tipo que no supimos ver.

[↑ Todos los anuncios](#todos)

<a id="periodicos"></a>

## Los periódicos y su línea política

De los firmantes no hay retratos ni datos. Sí se sabe en qué periódicos publicaban. «Izquierda» y «derecha» se dicen aquí **para la época**: en 1908 España era una monarquía en la que se turnaban en el gobierno conservadores y liberales. Pedir una república, aunque fuera con moderación, era estar a la izquierda. Van por la fecha en que aparecen en esta página.

| Periódico | Anuncios | Años de vida | Línea en esas fechas | En una palabra |
|:---:|:---:|:---:|:---|:---:|
| *La Correspondencia de España* | Noticia de 1896 | 1859‑1925 | Informativa, monárquica, sin partido | Centro |
| *El Nacional* | Noticia de 1896 | 1894‑1934 | No hemos encontrado fuente | Sin datos |
| *Nuevo Mundo* | {nm} | 1895‑1933 | Revista gráfica de actualidad y entretenimiento; la ficha no le da línea política | Sin datos |
| *El Liberal* | {lib} | 1879‑1939 | Republicana moderada, contra los conservadores de Maura | Izquierda moderada |
| *ABC* | 1 | Desde&nbsp;1903 | Monárquica y conservadora | Derecha |
| *El Gran Bufón* | 2 | 1912‑1913 | Humor y sátira contra el poder, sin partido declarado | Crítico, sin partido |

**La Correspondencia de España.** Fue el gran diario de noticias del siglo XIX, fundado por Manuel María de Santa Ana. Presumía de no ser de ningún partido; la BNE habla de «neutralidad monárquica». En 1896 lo dirigía Andrés Mellado. Desapareció en 1925. [Fuente: ficha de la BNE]({F_COR}).

**El Nacional.** Según su ficha en la BNE, salió de 1894 a 1934. La [ficha]({F_NAC}) no dice nada de su línea política y en dos búsquedas no hemos encontrado otra fuente. Preferimos dejarlo sin clasificar.

**Nuevo Mundo.** Semanario ilustrado de Madrid, fundado en 1894 por José del Perojo. La BNE lo pone entre las revistas de información general: actualidad con fotografía, para entretener más que para instruir. Llegó a 266.000 ejemplares en 1909, con un reportaje sobre el Barranco del Lobo, y en 1913 lo compró *Mundo Gráfico*. Tenía una «Sección de anuncios telegráficos» que mezclaba comercios y mensajes personales, por orden alfabético. La ficha no le atribuye línea política y no hemos encontrado otra fuente que lo haga, así que lo dejamos sin clasificar. [Fuente: ficha de la BNE]({F_NM}).

**El Liberal.** Salió el 31 de mayo de 1879, fundado por redactores que dejaron *El Imparcial*. La BNE lo describe como republicano moderado, leído sobre todo por las capas obreras, y dice que fue el que introdujo y afianzó en España los anuncios por palabras. Eso ayuda a entender por qué casi todos los anuncios en clave están ahí. Desde 1906 era de la Sociedad Editorial de España, el llamado «Trust», que presidía Miguel Moya. Desde 1907 lo dirigía Alfredo Vicenti. Hacía oposición a Maura y veía bien al Partido Liberal de Moret y Canalejas. Se vendió a los hermanos Busquets en 1923 y dejó de salir en marzo de 1939, incautado. [Fuente: ficha de la BNE]({F_LIB}).

**ABC.** Lo fundó Torcuato Luca de Tena en 1903 y era diario desde 1905. La BNE lo llama «monárquico-conservador». En 1908, el año de nuestro anuncio, era por tanto el diario de derechas de esta lista. La ficha del propio *ABC* no trae perfil; la descripción está en la de su revista hermana. Fuentes: [ficha de *Blanco y Negro*]({F_BYN}) y [ficha de *ABC*]({F_ABC}), en la BNE; la fecha de 1905, en [Biografías y Vidas](https://www.biografiasyvidas.com/biografia/l/luca_de_tena_torcuato.htm).

**El Gran Bufón.** Fue un semanario ilustrado de humor, de aire modernista. Duró 19 números, del 22 de diciembre de 1912 al 3 de mayo de 1913. Lo fundó, dirigió y editó el dibujante Ricardo Marín, que después de la guerra se exilió en México. Atacaba tanto al conservador Maura como al liberal Romanones, a la burocracia y a la burguesía. La BNE cree probable que lo cerrara una orden del ministerio. No encontramos que se declarara de ningún partido. [Fuente: ficha de la BNE]({F_BUF}).

<a id="limites"></a>

## Fiabilidad y límites

- **Comprobado.** Los {vistos} anuncios que tienen copia se han leído en la página, ampliada. Un [programa](analisis/comprobar_lecturas.py) aplica la clave a la copia y confirma que sale la lectura, palabra por palabra. De 4.119 palabras impresas, 23 están sin leer y 57 se leen como errata o con otra grafía. Eso prueba que la lectura sale de la copia, no que la copia sea perfecta.
- **Las claves de *Nuevo Mundo*, probadas aparte.** Antes de buscar cada clave dejamos aparte unas palabras y no las usamos para sacarla. Con la clave ya cerrada, las de Radamés dieron «punto», «María», «firma», «reclamo» y «semanario»: las cinco encajan en su frase. Ninguna de las otras 109 claves del mismo tipo acierta más de una. Cuatro cartas más, que solo miramos en la imagen después, dieron con la misma clave «iré», «anónimo» y «central». Las de C. dieron «vuelvas», «enfadarte», «renacida» y «calma». La quinta da «litomio»; después, Cyphersolver propuso leerla «Lito mío» ([aviso 5199](https://github.com/dbourdeau/cyphersolver/issues/5199)) y la damos como dudosa. Una tercera carta de C. ([57](#a57)), encontrada después, sale entera con la misma clave: sus nueve palabras en clave, letra a letra. Las pruebas las repite este [programa](analisis/leer_radames.py), que usa como muestra de castellano el *Quijote* del Proyecto Gutenberg.
- **Radamés en 1910 y 1911, sin tocar la clave.** Estas siete cartas aparecieron después y no se usaron para sacar la clave. De sus 18 palabras en clave, 12 salen limpias, como «rayitas», «fecha», «cinco», «llegaré» o «Aragón». Otras cuatro salen con una letra de diferencia, que explicamos en cada ficha. Quedan dos dudosas: «Vejer», que parece un nombre, y «mimín».
- **La clave de Zaragoza (49) es la menos probada.** Es una sola carta y corta. La sacamos con sus ocho primeras palabras en clave y después leímos las doce siguientes sin cambiarla. Pero esas doce las habíamos visto al copiar: no se apartaron antes. Un [programa](analisis/leer_zaragoza.py) lo repite. Con las doce, la clave da 8 palabras que están en el *Quijote*; la mejor de las otras 119 maneras de repartir las vocales da 7. Las claves 54321 y 12345 no dan ninguna de las 20. El margen es corto porque las palabras cortas, como «el», «ella» o «ven», salen también con otras claves.
- **La clave de H. de A. (58 a 92 y 94 a 98), probada aparte.** La sacamos con cuatro anuncios de diciembre ([59](#a59) a [62](#a62)) y la dejamos escrita. Después la probamos sin tocarla con otros dos: el del 30 de diciembre ([63](#a63)), copiado antes de tener la clave, que no sirvió para sacar ningún signo, y el del 26 de noviembre ([58](#a58)), que encontramos ya con la clave escrita. Salen «entierro», «dichos», «va con capa», «con gabán», «con locura», «o más que tú» y «la niebla». Un [programa](analisis/leer_hda.py) lo repite: en esos dos anuncios, el 71 % de las letras forma palabras del *Quijote* de tres letras o más; con 1000 claves al azar de los mismos signos, la media es el 5 % y la mejor, el 28 %. Hay erratas de imprenta, explicadas en cada ficha: cuatro veces un 6 donde hace falta una a, y algún signo suelto. Después de publicar aparecieron tres más. El del 20 de octubre ([64](#a64)) y el del 23 ([66](#a66)) salen con la clave sin tocar («cure», «con locura», «salir cuando», «estoi desesperado»); de 1000 claves al azar, ninguna los iguala. El del 4 de octubre ([65](#a65)) tiene además palabras al revés: con la clave, y dejando que cada palabra vaya derecha o al revés, el 85 % de las letras forma palabras (el 46 % si no se deja); con 1000 claves al azar y la misma libertad, la mejor llega al 49 %. En los otros anuncios de la serie, dejar dar la vuelta sube como mucho 11 puntos; en este, 39. Luego probamos la vuelta, con la prueba escrita antes, en cuatro anuncios de septiembre que no se usaron para formularla ([67](#a67) a [70](#a70)): con la clave, el 75 % de sus letras forma palabras (el 46 % sin dar la vuelta); de 1000 claves al azar con la misma libertad, la mejor llega al 47 %. La vuelta pasa la prueba. Las lecturas del 65 y de los de septiembre siguen siendo en parte: hay grupos sin leer y signos que no cuadran. Al repasar noviembre y diciembre con un detector nuevo aparecieron seis más ([71](#a71) a [76](#a76)), que no se usaron para nada: con la clave sin tocar, el 66 % de sus letras forma palabras; con 1000 claves al azar, la media es el 5 % y la mejor, el 26 %. Llevan las mismas erratas de imprenta, explicadas en cada ficha. En abril de 1910 aparecieron seis más con cuatro signos nuevos: cifras solas entre paréntesis. Los sacamos de uno solo, el del 3 de abril ([77](#a77)): (9) = n, (7) = s, (2) = d y (6) = c. Los otros cinco ([78](#a78) a [82](#a82)) los copiamos después de escribir la clave: con ella, el 57 % de sus letras forma palabras; con 1000 claves al azar, la media es el 6 % y la mejor, el 30 %. Si los paréntesis se leen como la cifra de 1909 que llevan dentro, baja al 35 %. La prueba estaba escrita antes de medir. En mayo de 1910 el detector encontró cinco más ([83](#a83) a [87](#a87)). Con la clave de abril sin tocar, el 64 % de sus letras forma palabras; con 1000 claves al azar, la media es el 6 % y la mejor, el 28 %. En el del 7 de mayo ([84](#a84)) tres palabras piden que el 6 sin paréntesis sea b y no c: «tranbía», «abiertos» y «buenos». En abril ya había dos 6 así, apuntados como erratas ([80](#a80) y [82](#a82)). Lo probamos, con la prueba escrita antes, en los tres anuncios encontrados después ([85](#a85) a [87](#a87)): de las 25 letras, la que más palabras da para el 6 suelto es la v, con el 72 %; la c, la de 1909, da el 61 %. La b queda más abajo porque el *Quijote* escribe con v «tranvía», «olvides» o «veamos». Para H. de A. son la misma letra: escribe «abisto» por «ha visto». En junio de 1910 el detector encontró cinco más ([88](#a88) a [92](#a92)), que copiamos de la página antes de medir. Con la clave de mayo sin tocar, el 66 % de sus letras forma palabras; con 1000 claves al azar, la media es el 6 % y la mejor, el 31 %. La prueba estaba escrita antes de medir. En septiembre de 1910 apareció uno más ([94](#a94)), copiado de la página antes de medir (al copiarlo ya se reconocían algunas palabras). Con la clave de mayo sin tocar, y la copia tal cual, con sus erratas y sus grupos sin leer, el 35 % de sus letras forma palabras; con 1000 claves al azar, la media es el 4 % y la mejor, el 32 %. Ninguna lo iguala, pero la distancia es corta: un tercio del anuncio no se lee. En octubre aparecieron cuatro más, cada uno con su prueba escrita antes de medir. El del 3 de octubre ([95](#a95)) se lee entero con la clave de mayo sin tocar: el 68 % de sus letras forma palabras; con 1000 claves al azar, la media es el 6 % y la mejor, el 46 %. El del 4 ([96](#a96)) va medio en claro y solo tiene 27 signos en clave: forman palabras el 44 %, pero 9 de 1000 claves al azar llegan a eso. Con tan poco, la prueba no decide; su lectura se apoya en la clave probada en los demás. Los del 19 ([97](#a97)) y el 27 ([98](#a98)) también van medio en claro: el 67 % y el 84 % de sus letras en clave forman palabras; de 1000 claves al azar, una llega al 67 % y ninguna al 84 %.
- **La clave de F. B. (93), probada en parte.** Es un solo anuncio, así que la probamos dentro de él. Escribimos la clave solo con la línea 3 y el principio de la 4 («enseguida», «triste», «sin», «noticias») y la aplicamos sin tocarla al resto. El resto no estaba tapado: lo habíamos visto al copiarlo. Un [programa](analisis/leer_fb.py) lo mide: en el resto, el 44 % de las letras forma palabras del *Quijote* de tres letras o más; con 1000 claves al azar de los mismos signos, la media es el 5 % y la mejor, el 32 %. La prueba estaba escrita antes de medir. Salen «paradero», «darse» y «de»; «noticia», «importante» y «dime» llevan erratas. Tres cifras, el 2, el 3 y el 4, solo salen en palabras sin probar o sin leer. Después, a propuesta de Cyphersolver ([aviso 5651](https://github.com/dbourdeau/cyphersolver/issues/5651)), volvimos a mirar seis signos en la página: corregimos tres en la copia y damos como dudosas «darte», «detalles» y «besos», que no entran en esta prueba.
- **Entero o casi.** {enteros} anuncios se leen enteros. En los demás hay algún hueco o alguna de las {dud} palabras dudosas, marcadas con [?].
- **Deducido.** Que los 22 anuncios de 1908-1909 sean de la misma pareja, y qué significan S, C y H. Que H. de A. sea el mismo novio, y qué son los «dichos». En *Nuevo Mundo*, que C. conteste a Radamés y qué son las «señalitas» y «la general».
- **Sin ver.** El de *ABC* solo se puede consultar en los ordenadores de la BNE. Lo copiamos del trozo que enseña el buscador.
- **Faltan anuncios, casi seguro.** El buscador de la BNE solo encuentra lo que la máquina leyó bien, y estos anuncios los lee mal. No hemos encontrado ninguno entre 1914 y 1939; eso no prueba que no los hubiera ([qué hemos mirado hasta la guerra](#despues) y [durante la guerra](guerra.es.md#mirado)). Se probaron pocas claves, todas sencillas.
- **Publicados antes.** En tres búsquedas en la web y una en [Cyphersolver](https://cyphersolver.com/) no hemos encontrado estos anuncios. Los de *Nuevo Mundo* solo los hemos buscado en Cyphersolver. Puede haber estudios que no conozcamos.
- **Las claves eran fáciles.** Lo que tiene interés aquí no es la clave, sino los mensajes: qué se escondía y de quién.

## De dónde salen

Los periódicos se consultan en la [Hemeroteca Digital](https://hemerotecadigital.bne.es/) de la Biblioteca Nacional de España (BNE). Cada ficha enlaza su página. {FOTO["es"]}

El texto se puede reutilizar con la licencia [CC BY 4.0](LICENSE-CC-BY-4.0.md), y el código, con la [MIT](LICENSE). Si encuentras otro anuncio, o una lectura mejor, abre un aviso en este repositorio.

Página hermana: [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas).
'''

EN = f'''# Notices in cipher in the Spanish press before the Civil War (up to July 1936)

**English** · [Español](README.es.md)

“Write to me what is happening to you; I adore you madly.” On 4 October 1908 that sentence was printed in the Madrid daily *El Liberal*, for everyone to see. But it was printed like this: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`.

<table>
<tr>
<td align="center" valign="middle" width="40%"><a href="docs/img/17_1908-10-04.png"><img src="docs/img/17_1908-10-04.png" width="320" alt="Clipping of the notice in El Liberal, 4 October 1908"></a><br><sub><b>The notice</b>, as it was printed.</sub></td>
<td align="center" valign="middle"><a href="docs/img/17_1908-10-04_pagina.png"><img src="docs/img/17_1908-10-04_pagina.png" width="420" alt="Page 6 of El Liberal, 4 October 1908, with the notice in a red box"></a><br><sub><b>The whole page</b>, page 6 of that day. The notice is in the red box. Click to enlarge.</sub></td>
</tr>
</table>

<sub>Images: Biblioteca Nacional de España, Hemeroteca Digital, *El Liberal*, 4 October 1908, p. 6, CC BY 4.0. The red box is ours.</sub>

From what they say, the writers could not meet or talk freely. They had one way out: to place a classified notice and disguise it a little. This page gathers the **{len(A)} notices in cipher** we have found in the Spanish press before the Civil War: {amor} read and {len(sinleer)} unread. We have searched up to July 1936, but all those found date from 1907 to 1913. For each one we give the copy, the reading and whatever is not understood.

**Why they are hard to find.** The notice takes up less than 0.3% of the page, among dozens of classified ads and shop advertisements. Nothing marks it out. And the text that the National Library's machine has read on that page says «Arucol noc oroda t i . Edecus t4 ql4 ol 43cr3b4m4;»: it mixes up letters and numbers, so searching by words often fails. One has to find the page, look at it and copy the notice by hand.

**Go to:** [How they are written](#clave) · [All the notices](#todos) · [By type of message](#amor) · [One by one, by date](#uno) · [After 1913](#despues) · [The newspapers and their politics](#periodicos) · [Reliability and limits](#limites) · [During the war →](guerra.md)

**The study, in three stages.** This page is the first. The second [has been started](guerra.md) and the third is still to be done.

1. **Before the war**, up to 17 July 1936: what you find here. We have found none yet between 1914 and 1936: see [what we have searched](#despues).
2. **[During the war](guerra.md)**, from 18 July 1936 to 1 April 1939: a first look at the press, with no message in cipher so far. Military messages in cipher will go in a separate chapter.
3. **After the war.**

> **How reliable they are.** We have looked at {vistos} of the {len(A)} notices on the digitised page, enlarged; the one in *ABC* we know only from a fragment. The readings are by a Claude model and **have yet to be reviewed by an expert**. No attempt is made to find out who the writers were; they use initials or nicknames.

<a id="clave"></a>

## How they are written

The keys are very simple. They would not hold out against a patient reader. We suppose it was enough that a relative or a neighbour should pass them by. In *El Liberal* and *El Gran Bufón* there are two tricks, used alone or together: **turning the vowels into numbers** and **writing backwards**. In *Nuevo Mundo* **each letter is replaced by another**, by shifting the alphabet or turning it round; and in one letter the vowels are numbers, **padded with other numbers**. At the end of 1909, in *El Liberal*, someone puts **some consonants into numbers as well** and sets the spaces in the wrong places. In April 1910 he adds **digits in brackets** for four more consonants, and in May the bare 6 becomes b. In August 1910, in the same paper, another advertiser, “F. B.”, uses **other numbers for the vowels** and writes the n as an x.

| Key | How it works | Example | Notices |
|:---:|:---|:---:|:---:|
| **Just backwards** | The letters of each word, from last to first. In 1 and 3 the order of the words is reversed too. | `noisap noc` → con pasión | 1, 2, 3 and 26 |
| **Numbers 54321, backwards** | 5 = a, 4 = e, 3 = i, 2 = o, 1 = u. Words with numbers run forwards; words without numbers run backwards. And the message is read starting from the end. | `c2m2 erpmeis` → siempre como | 4 to 24 |
| **Numbers 12345** | 1 = a, 2 = e, 3 = i, 4 = o, 5 = u. Only in some words; the rest is in clear. | `c1r3ñ4` → cariño | 27 and 28 |
| **Numbers 12345 and 7890** | As above, plus 7 = r, 8 = s, 9 = t, 0 = n. | `0202` → nene | 25 |
| **Vowels and consonants shifted** | Each vowel is written with the one two places further on (a → i, e → o, i → u, o → a, u → e). Each consonant, with the one three places earlier in b c d f g h j k l ll m n ñ p q r s t v x y z, where “ll” is one letter. Only in some words. | `zui` → día | 33 to 48 and 50 to 56 |
| **Reversed alphabet** | a = z, b = y, c = x…, in a 25-letter alphabet without k or w. Almost the whole notice. | `zoñz` → alma | 29, 30 and 57 |
| **Numbers 56789, padded** | 5 = a, 6 = e, 7 = i, 8 = o, 9 = u. The numbers 1, 2, 3 and 4 stand for nothing: they are slipped between the letters to throw the reader off. Only in some words. | `42v6r1t6` → verte | 49 |
| **Numbers 54321 and 6789** | The vowels as in 54321 (5 = a, 4 = e, 3 = i, 2 = o, 1 = u), plus 6 = c, 7 = r, 8 = l and 9 = m. Two odd signs: (1) = n and 1¦2 (the printer's fraction ½) = t. The spaces fall anywhere. Mixed with plain text. From September to 4 October, many words are also written backwards. | `9294 (1) 1¦2 2` → momento | 58 to 76 |
| **Numbers 54321 and 6789, with brackets** | The same, with single digits in brackets for four consonants: (9) = n, (7) = s, (2) = d and (6) = c. The n is no longer (1). | `(6) 2 (9)` → con | 77 to 82 |
| **Numbers 54321 and 6789, with brackets and 6 = b** | The April key, but the 6 without brackets is b, which also stands for v: in Spanish they sound the same. The c is always (6). | `1¦2 75 (9) 635 (7)` → tranvías | 83 to 92 |
| **Numbers 9876, 1, 0 and x** | 9 = a, 8 = e, 7 = i, 6 = o (and also u), 1 = s, 0 = d and x = n. The other letters are in clear, inside the same word. | `tr71t8` → triste | 93 |
| **Not found** | Groups of letters that do not come out with any of these keys or with other simple ones we tried. | — | 31 and 32 |

### An example, step by step

Notice [17](#a17) begins in clear and ends with this: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`

1. **Numbers into vowels:** t4 → te, q14 → que, 4scr3b4m4 → escríbeme.
2. **Turn round the words that have no numbers:** Arucol → locura, noc → con, oroda → adoro, Edecus → sucede, ol → lo.
3. **Read from the end:** «Escríbeme lo que te sucede; te adoro con locura.» (Write to me what is happening to you; I adore you madly.)

### Curious details

- **“Ch” was a single letter.** Turning *noche* round gives `echón`, and *dichosos* gives `sosochid`: the *ch* stays whole, as in the Spanish alphabet of the time. He does not always keep to it: *echas* comes out as `sahce`.
- **3 also stands for “y”** (“and”), and some numbers are real numbers: “3 days”, “8 1/2”.
- **“Ll” was a letter too.** In Radamés's key “ñ” is written `ll` and “ll” is written `j`: *señalitas* comes out as `pollihuqip` and *llegaré* as `jociño`.
- **Single letters.** S is a place where they met: in notice [21](#a21) he asks her “to go to S today”. C and H seem to be other places or houses; that is a deduction. We do not know what “2nd”, “3rd”, “first” and “second” are.
- **Spaces to mislead.** In H. de A.'s series the spaces fall anywhere: `s4p5757 1¦2 41 (1) 9294 (1) 1¦2 2` reads *separarte un momento* (get away for a moment). And one notice corrects the one before: “Misprint in the last one, instead of *oandera*, *bandera*” ([61](#a61)). The sign for t looks like the printer's fraction ½: in October it follows the hours (“hoy 4 1¦2”, today at 4½, [64](#a64)) and in December it stands for t. That is a deduction.

<a id="todos"></a>

## All the notices

They are in date order. Each notice keeps its number when others are added: 1 to 28 are the first ones we found, 29 to 57 are those in *Nuevo Mundo*, which came later, 58 to 92 are H. de A.'s series, 93 is by “F. B.”, and 94 to 98, five more by H. de A., are the latest to turn up.

{tabla("en")}

The complete copy is also in [datos/transcripciones.md](datos/transcripciones.md) (in Spanish), and the list for a spreadsheet in [datos/anuncios.csv](datos/anuncios.csv).

<a id="amor"></a>

## By type of message

**Love letters: {amor}.** We have not forced the sorting: every one that can be read is a love message. The one in *ABC* is placed here because of the fragment that is known. Five stories run on from one notice to the next:

- **The sweetheart of *El Liberal*, 1908-1909** ([3](#a3) to [24](#a24)). These are 22 notices in fifteen months. Read one after another they tell a story: a man walks past a house hoping that she will look out, they meet at a place he calls S, she falls ill, then he does, there is a serious quarrel, and months later he asks her for a letter that he will pick up at midnight in the middle of the street. We believe it is always the same couple, but that is a deduction: the key, the newspaper, the places (S, C, H) and the phrases all match. Only {firmados} of the 22 are signed, and all {firmados} by “H. de S.”.
- **H. de A., in *El Liberal*, September 1909 to October 1910** ([67](#a67) to [70](#a70), [65](#a65), [64](#a64), [66](#a66), [71](#a71), [72](#a72), [58](#a58), [73](#a73), [74](#a74), [59](#a59) to [62](#a62), [75](#a75), [63](#a63), [76](#a76), [77](#a77) to [82](#a82), [83](#a83) to [87](#a87), [88](#a88) to [92](#a92), [94](#a94) to [98](#a98)). {len(hda)} notices: nineteen from 14 September to 31 December 1909, the first five weeks after the last one by “H. de S.”, six from April 1910, five from May, five from June, one from September and four from October. The BNE has no open copies of *El Liberal* for January to March 1910. He writes without the h (*asta*, *oi*, *elado*, *ambriento*) and twice names a place in clear, *plagran*, which we cannot identify. He is ill and desperate. They speak of a funeral, of some *dichos* (a formal promise of marriage), of a niece's wedding, of going to the theatre if H wears “a cape” and not “an overcoat”, of a signal with a flag, of a letter he wants to give her and of the moustache he burnt while curling it. The one of 31 December calls her “grandma”, speaks of a *rorro* (a baby) and calls him “step-grandfather”. In April 1910 the key changes a little, but the phrases are the same (“I adore you to distraction”, “madly”, “Always”): he goes off to the country, asks whether she is playing hard to get and tells her she shows herself too much. In May he says the concierge has seen no one, asks her not to go out on “Friday the 13th” and to beware of “trams, crushes and fellows”; twice he says he went “by motorbike”. In June he tells her that so much shifting of the “net curtains” drove him mad and that he has taken a room “while the work lasts”, in a place where “nobody will see you”. In September, after two and a half months without a notice from him, he says he is “a little better” and sends her “a thousand kisses”. In October: “Two nights without seeing you; is that enough now? Do you forget me?”, and the next day, “just when I most long to see you, luck makes sport of me”. On the 19th he warns her that mats are being laid (*se estera*) at “ese” (perhaps the place S) in the morning, “I warn you so that you don't go”, and that it is free in the afternoon. On the 27th, almost all in clear: “another day your absence would not have mattered to me as much as yesterday”, and in cipher, “as wretched as ever”. Only one is signed, “H. de A.”. He may be the same sweetheart as in 1908-1909: the same newspaper, the same numbers for the vowels and similar phrases (“do not forget me for a moment”, “delirium”), the place S and, in the first ones, words written backwards. That is a deduction.
- **The letter to Micape, 1913** ([27](#a27) and [28](#a28)). A man who signs “C.” writes “Micape” long letters split into seven or eight notices in a row. Almost everything is in clear, in telegram style. He puts into numbers only what compromises or hurts him most.
- **C., in *Nuevo Mundo*, 1907** ([29](#a29), [30](#a30) and [57](#a57)). Notices almost wholly in cipher, signed “C.” and written in the feminine. The June and July ones sit just below a letter from Radamés; the August one does not. She may be the one answering him, but that is a deduction. Nothing links her to the C. of Micape, who writes in another newspaper five years later. There are at least three notices in the same key in *ABC*, August and September 1907; the BNE search engine gives snippets that read (*volver*, *ilusión*, *verte*, *te quiero con verdadero…*), but those pages can only be seen at the BNE and **we have not seen them**.
- **Radamés, in *Nuevo Mundo*, 1908-1911** ([33](#a33) to [48](#a48) and [50](#a50) to [56](#a56)). {len(rad)} letters, almost all in clear, with a few words in cipher: the day he will arrive, a sickbed, some treads on the foot and, above all, the *señalitas* (little signals) she must put in her notices, such as “a dot after the María of the signature”. The search engine finds about 33 letters signed Radamés between June 1907 and December 1909, and at least ten more from 1910 and 1911; the last ones speak of a “season” and a theatre box. Here are only the {len(rad)} that have words in cipher and that we have seen on the page.
- **The other six stand alone:** [1](#a1), [2](#a2), [25](#a25), [26](#a26), [49](#a49) and [93](#a93). Number 49 is a letter signed “Zaragoza” in *Nuevo Mundo*, 1907, in a key found in no other notice. Number 93 is signed “F. B.” in *El Liberal* on 16 August 1910, also in a key of its own: it asks “M. G.” to say where they are and says it is “sad without news”. It does not say it is a love message; that is a deduction.

**Unread: {len(sinleer)}.** One from C. in 1908 ([31](#a31)), which only ends in clear (“conseguiremos. Siempre”, we shall manage it. Always), and fifteen unsigned groups of letters ([32](#a32)).

**Other messages: none.** There is only a [news item of 1896](#otros) showing that they existed.

<a id="uno"></a>

## One by one, from the oldest to the most recent

How to read the entries: in the copy, (?) marks what is hard to see or doubtful. In the reading, [word] is supplied by us, [?word] is doubtful, [...] cannot be read and [... 3] means three unread words. The punctuation is ours. The word count of each notice includes the signature. In Radamés's letters, which are almost all in clear, the words in cipher are in bold.

<a id="otros"></a>

### Before, in 1896 · A news item about swindlers

**La Correspondencia de España** and **El Nacional**, Madrid, 21 August 1896, p. 3  
*Not a notice: a news item about notices*

[*La Correspondencia de España*]({N_COR}) told how some Madrid swindlers kept in touch with their accomplices, prisoners in England: they placed in Madrid newspapers “notices agreed between them”, and were answered with others in *The Times*. Another ring used lottery numbers that really stood for people's names. [*El Nacional*]({N_NAC}) carried the same news that day. We have not located the notices.

[↑ All the notices](#todos)

---

{ano("1907", "en")}
{ano("1908", "en")}
{ano("1909", "en")}
{ano("1910", "en")}
{ano("1911", "en")}
{ano("1913", "en")}
<a id="despues"></a>

## After 1913: what we have searched up to the war

**We have found no notice in cipher between 1914 and July 1936.** We have looked at 100 issues of five Madrid dailies, very few for twenty-two years. We were most interested in the months before the war, in case someone was using the notices to pass hidden messages.

| Newspaper | Dates | Issues | Seen on the image | Automatic text only |
|:---:|:---:|:---:|:---:|:---:|
| *El Liberal* | 1914‑1935 | 66 | 36 | 30 |
| *El Liberal* | January to July 1936 | 11 | 11 | 0 |
| *La Voz* | March and July 1936 | 14 | 2 | 12 |
| *Ahora* | July 1936 | 6 | 1 | 5 |
| *La Libertad* | March 1936 | 2 | 0 | 2 |
| *Heraldo de Madrid* | March 1936 | 1 | 1 | 0 |
| **Total** | | **100** | **51** | **49** |

**How we looked.** “On the image” means that we enlarged part of the page, almost always the part with the personal messages, not the whole newspaper. For the other issues we read only, and sometimes only in part, the text produced by the machine, which has many errors: there the result is unchecked. In *El Liberal* from 1914 to 1935 we also used a program to look for numbers inside words and words written backwards. We first tried it on two pages of 1908 and 1913 that do have notices in cipher, and it recognised them on both.

**What can be seen.** People went on sending each other messages through the newspaper, but in clear. In *El Liberal* from 1914 to 1918 they are mixed in with the other notices. Later they have a section of their own, “Correspondencia” (correspondence): the first we have seen is of 23 May 1920, and it is still there on 18 July 1936. In the 1930s they seem fewer and shorter. That is an impression from a few days, not a count.

**Other magazines (30 December 2026).** Personal messages also went on in *Mundo Gráfico* (from 1912 to 1928 at least) and in *La Tribuna* (from 1916 to 1921). We ran a program over the machine-read text of 8 pages with personal messages from 1914 to 1922 (*Mundo Gráfico*, *La Tribuna*, *La Nación* and *Nuevo Mundo*): no word in cipher came up, only the machine's errors. And we made 6 more searches with common words written in the number keys (for example `m5ñ5n5`, *mañana*): they gave letter [49](#a49), from 1907, and nothing after 1913. Then we ran the program, with a list of Spanish words and our keys, over the 82 pages with personal messages from 1914 to 1935 that the search engine gives: none has a text in cipher that the program can see. It does not see new keys, nor pages that the machine reads very badly, so this does not prove there are none.

**What cannot be said.** We have seen nothing that proves messages of conspiracy, but we cannot rule them out either. An ordinary sentence, agreed beforehand, looks just like any other notice. There may be notices in cipher on the days we have not looked at, or of a kind we failed to see.

[↑ All the notices](#todos)

<a id="periodicos"></a>

## The newspapers and their politics

There are no portraits of the writers and nothing is known about them. We do know which newspapers they used. “Left” and “right” are meant here **for the time**: in 1908 Spain was a monarchy in which conservatives and liberals took turns in government. To ask for a republic, even moderately, was to be on the left. They follow the order in which they appear on this page.

| Newspaper | Notices | Years published | Line at that time | In a word |
|:---:|:---:|:---:|:---|:---:|
| *La Correspondencia de España* | News item of 1896 | 1859‑1925 | News, monarchist, no party | Centre |
| *El Nacional* | News item of 1896 | 1894‑1934 | We have found no source | No data |
| *Nuevo Mundo* | {nm} | 1895‑1933 | Illustrated news and entertainment weekly; the record gives it no political line | No data |
| *El Liberal* | {lib} | 1879‑1939 | Moderate republican, against Maura's conservatives | Moderate left |
| *ABC* | 1 | Since&nbsp;1903 | Monarchist and conservative | Right |
| *El Gran Bufón* | 2 | 1912‑1913 | Humour and satire against those in power, no declared party | Critical, no party |

**La Correspondencia de España.** The great news daily of the nineteenth century, founded by Manuel María de Santa Ana. It prided itself on belonging to no party; the BNE speaks of “monarchist neutrality”. In 1896 its editor was Andrés Mellado. It disappeared in 1925. [Source: BNE record]({F_COR}).

**El Nacional.** According to its BNE record it was published from 1894 to 1934. The [record]({F_NAC}) says nothing about its politics, and two searches turned up no other source. We prefer to leave it unclassified.

**Nuevo Mundo.** An illustrated Madrid weekly, founded in 1894 by José del Perojo. The BNE places it among general-interest magazines: current affairs with photographs, meant to entertain more than to instruct. It reached 266,000 copies in 1909, with a report on the Barranco del Lobo, and in 1913 it was bought by *Mundo Gráfico*. It had a “Sección de anuncios telegráficos” (telegraphic notices) mixing shops and personal messages in alphabetical order. The record gives it no political line and we have found no other source that does, so we leave it unclassified. [Source: BNE record]({F_NM}).

**El Liberal.** It first appeared on 31 May 1879, founded by journalists who left *El Imparcial*. The Spanish national library (BNE) describes it as moderate republican, read above all by the working classes, and says that it introduced classified notices to Spain and made them take root. That helps to explain why almost all the notices in cipher are there. From 1906 it belonged to the Sociedad Editorial de España, the so-called “Trust”, chaired by Miguel Moya. From 1907 its editor was Alfredo Vicenti. It opposed Maura and looked kindly on the Liberal Party of Moret and Canalejas. It was sold to the Busquets brothers in 1923 and ceased in March 1939, when it was seized. [Source: BNE record]({F_LIB}).

**ABC.** Founded by Torcuato Luca de Tena in 1903 and a daily since 1905. The BNE calls it “monárquico-conservador” (monarchist and conservative). In 1908, the year of our notice, it was therefore the right-wing daily of this list. The record of *ABC* itself has no profile; the description is in that of its sister magazine. Sources: [record of *Blanco y Negro*]({F_BYN}) and [record of *ABC*]({F_ABC}), at the BNE; the date of 1905, in [Biografías y Vidas](https://www.biografiasyvidas.com/biografia/l/luca_de_tena_torcuato.htm).

**El Gran Bufón.** An illustrated humour weekly with a modernist air. It lasted 19 issues, from 22 December 1912 to 3 May 1913. It was founded, edited and published by the cartoonist Ricardo Marín, who went into exile in Mexico after the war. It attacked the conservative Maura as well as the liberal Romanones, the bureaucracy and the bourgeoisie. The BNE thinks it was probably closed by order of the ministry. We have not found that it declared itself for any party. [Source: BNE record]({F_BUF}).

<a id="limites"></a>

## Reliability and limits

- **Checked.** The {vistos} notices that have a copy were read on the page, enlarged. A [program](analisis/comprobar_lecturas.py) applies the key to the copy and confirms that the reading comes out, word by word. Of 4,119 printed words, 23 are unread and 57 are read as misprints or variant spellings. That proves that the reading follows from the copy, not that the copy is perfect.
- **The keys of *Nuevo Mundo*, tested apart.** Before looking for each key we set some words aside and did not use them to find it. With the key already fixed, Radamés's gave *punto*, *María*, *firma*, *reclamo* and *semanario*: all five fit their sentence. None of the other 109 keys of the same kind gets more than one right. Four more letters, which we looked at on the page only afterwards, gave *iré*, *anónimo* and *central* with the same key. C.'s gave *vuelvas*, *enfadarte*, *renacida* and *calma*. The fifth gives “litomio”; later, Cyphersolver suggested reading it as *Lito mío* ([issue 5199](https://github.com/dbourdeau/cyphersolver/issues/5199)), and we give it as doubtful. A third letter from C. ([57](#a57)), found later, reads in full with the same key: its nine words in cipher, letter for letter. This [program](analisis/leer_radames.py) repeats the tests; as its sample of Spanish it uses *Don Quixote* from Project Gutenberg.
- **Radamés in 1910 and 1911, with the key untouched.** These seven letters turned up later and were not used to find the key. Of their 18 words in cipher, 12 come out clean, such as *rayitas*, *fecha*, *cinco*, *llegaré* or *Aragón*. Four more come out one letter off, which we explain in each entry. Two remain doubtful: *Vejer*, which looks like a name, and “mimín”.
- **Zaragoza's key (49) is the least tested.** It is a single, short letter. We found the key from its first eight words in cipher and then read the next twelve without changing it. But we had seen those twelve while copying: they were not set aside beforehand. A [program](analisis/leer_zaragoza.py) repeats this. On the twelve, the key gives 8 words that are in *Don Quixote*; the best of the other 119 ways of sharing out the vowels gives 7. The keys 54321 and 12345 give none of the 20. The margin is small because short words, such as *el*, *ella* or *ven*, also come out with other keys.
- **H. de A.'s key (58 to 92 and 94 to 98), tested apart.** We found it from four December notices ([59](#a59) to [62](#a62)) and wrote it down. Then we tested it, untouched, on two more: the one of 30 December ([63](#a63)), copied before we had the key and not used to obtain any sign, and the one of 26 November ([58](#a58)), which we found with the key already written down. Out come *entierro* (funeral), *dichos*, *va con capa* (wears a cape), *con gabán* (with an overcoat), *con locura* (madly), *o más que tú* (or more than you) and *la niebla* (the fog). A [program](analisis/leer_hda.py) repeats this: in those two notices, 71% of the letters form words of three letters or more found in *Don Quixote*; with 1000 random keys over the same signs, the average is 5% and the best 28%. There are printing errors, explained in each entry: four times a 6 where an a is needed, and a few stray signs. After we published, three more turned up. Those of 20 October ([64](#a64)) and 23 October ([66](#a66)) come out with the key untouched (*cure*, *con locura*, *salir cuando*, *estoi desesperado*); none of 1000 random keys matches them. The one of 4 October ([65](#a65)) also has words written backwards: with the key, letting each word run either way, 85% of the letters form words (46% if not); with 1000 random keys and the same freedom, the best reaches 49%. In the other notices of the series, letting words run backwards adds at most 11 points; in this one, 39. We then tested the turning round, with the test written down first, on four September notices not used to formulate it ([67](#a67) to [70](#a70)): with the key, 75% of their letters form words (46% without turning round); with 1000 random keys and the same freedom, the best reaches 47%. Turning words round passes the test. The readings of 65 and of the September notices are still partial: some groups are unread and some signs do not fit. When November and December were swept again with a new detector, six more turned up ([71](#a71) to [76](#a76)), not used for anything: with the key untouched, 66% of their letters form words; with 1000 random keys, the mean is 5% and the best 26%. They carry the same printing misprints, explained in each entry. In April 1910 six more turned up with four new signs: single digits in brackets. We worked them out from one notice only, that of 3 April ([77](#a77)): (9) = n, (7) = s, (2) = d and (6) = c. We copied the other five ([78](#a78) to [82](#a82)) after writing the key down: with it, 57% of their letters form words; with 1000 random keys, the mean is 6% and the best 30%. Reading the brackets as the 1909 digit inside them brings it down to 35%. The test was written down before measuring. In May 1910 the detector found five more ([83](#a83) to [87](#a87)). With the April key untouched, 64% of their letters form words; with 1000 random keys, the mean is 6% and the best 28%. In the one of 7 May ([84](#a84)) three words need the 6 without brackets to be b, not c: “tranbía” (tram), *abiertos* (open) and *buenos* (good). April already had two such 6s, recorded as misprints ([80](#a80) and [82](#a82)). We tested it, with the test written down first, on the three notices found afterwards ([85](#a85) to [87](#a87)): of the 25 letters, the one that gives most words for the bare 6 is v, with 72%; c, the 1909 value, gives 61%. The b ranks lower because *Don Quixote* spells *tranvía*, *olvides* or *veamos* with a v. For H. de A. they are the same letter: he writes “abisto” for *ha visto* (has seen). In June 1910 the detector found five more ([88](#a88) to [92](#a92)), which we copied from the page before measuring. With the May key untouched, 66% of their letters form words; with 1000 random keys, the mean is 6% and the best 31%. The test was written down before measuring. In September 1910 one more turned up ([94](#a94)), copied from the page before measuring (some words were already recognisable while copying). With the May key untouched, and the copy as it stands, with its misprints and unread groups, 35% of its letters form words; with 1000 random keys, the mean is 4% and the best 32%. None matches it, but the margin is narrow: a third of the notice is unread. In October four more turned up, each with its test written down before measuring. The one of 3 October ([95](#a95)) reads in full with the May key untouched: 68% of its letters form words; with 1000 random keys, the mean is 6% and the best 46%. The one of the 4th ([96](#a96)) is half in clear and has only 27 cipher signs: 44% form words, but 9 of 1000 random keys reach that. With so little the test cannot decide; its reading rests on the key tested on the others. Those of the 19th ([97](#a97)) and the 27th ([98](#a98)) are also half in clear: 67% and 84% of their cipher letters form words; of 1000 random keys, one reaches 67% and none 84%.
- **F. B.'s key (93), partly tested.** It is a single notice, so we tested it within itself. We wrote the key down from line 3 and the start of line 4 only (*enseguida*, *triste*, *sin*, *noticias*) and applied it untouched to the rest. The rest was not hidden: we had seen it while copying. A [program](analisis/leer_fb.py) measures it: in the rest, 44% of the letters form words of three letters or more found in *Don Quixote*; with 1000 random keys over the same signs, the mean is 5% and the best 32%. The test was written down before measuring. Out come *paradero* (whereabouts), *darse* and *de*; *noticia*, *importante* and *dime* carry misprints. Three digits, 2, 3 and 4, appear only in untested or unread words. Later, at Cyphersolver's suggestion ([issue 5651](https://github.com/dbourdeau/cyphersolver/issues/5651)), we looked at six signs on the page again: we corrected three in the copy and give *darte*, *detalles* and *besos* as doubtful; they are not part of this test.
- **All or almost.** {enteros} notices are read in full. The others have some gap or one of the {dud} doubtful words, marked with [?].
- **Deduced.** That the 22 notices of 1908-1909 are by the same couple, and what S, C and H mean. That H. de A. is the same sweetheart, and what the *dichos* are. In *Nuevo Mundo*, that C. is answering Radamés, and what the *señalitas* and “la general” are.
- **Not seen.** The one in *ABC* can only be consulted on the computers inside the BNE. We copied it from the fragment shown by the search engine.
- **Notices are missing, almost certainly.** The BNE search engine finds only what the machine read correctly, and it reads these notices badly. We have found none between 1914 and 1939; that does not prove there were none ([what we have searched up to the war](#despues) and [during it](guerra.md#mirado)). Few keys were tried, all of them simple.
- **Published before.** In three web searches and one in [Cyphersolver](https://cyphersolver.com/) we did not find these notices. Those in *Nuevo Mundo* we have looked for only in Cyphersolver. There may be studies we do not know of.
- **The keys were easy.** What is interesting here is not the key but the messages: what was hidden, and from whom.

## Where they come from

The newspapers can be consulted in the [Hemeroteca Digital](https://hemerotecadigital.bne.es/) of the Biblioteca Nacional de España (BNE). Each entry links to its page. {FOTO["en"]}

The text may be reused under the [CC BY 4.0](LICENSE-CC-BY-4.0.md) licence, and the code under the [MIT](LICENSE) licence. If you find another notice, or a better reading, open an issue in this repository.

Sister page: [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas).
'''

(raiz / "README.es.md").write_text(ES, encoding="utf-8")
(raiz / "README.md").write_text(EN, encoding="utf-8")
for t in (ES, EN):                                     # todos los enlaces internos llevan a algún sitio
    faltan = {x for x in re.findall(r"\]\(#([^)]+)\)", t)} - set(re.findall(r'<a id="([^"]+)"', t))
    assert not faltan, faltan
assert re.findall(r"^#+", ES, re.M) == re.findall(r"^#+", EN, re.M)
print("README escritos:", len(ES), "y", len(EN), "letras;", enteros, "anuncios enteros;", dud, "palabras dudosas")
