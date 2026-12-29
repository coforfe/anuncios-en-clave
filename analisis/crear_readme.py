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
MES = {"es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
       "en": "January February March April May June July August September October November December".split()}
CORTA = {"es": "ene feb mar abr may jun jul ago sep oct nov dic".split(), "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()}
CLAVE = {"es": {"B": "54321 y revés", "A": "12345", "A+": "12345 y 7890", "reves": "Solo al revés"},
         "en": {"B": "54321, backwards", "A": "12345", "A+": "12345 and 7890", "reves": "Just backwards"}}

def fecha(a, i, corta=False):
    d = datetime.date.fromisoformat(a["fecha"])
    if corta:
        return f"{d.day}&nbsp;{CORTA[i][d.month-1]}&nbsp;{d.year}"
    return f"{d.day} de {MES['es'][d.month-1]} de {d.year}" if i == "es" else f"{d.day} {MES['en'][d.month-1]} {d.year}"

def estado(a, i):
    if not a["texto"]:
        return ("Un trozo", "A fragment")[i == "en"]
    mal = re.search(r"\[\?|\[\.\.\.", a["lectura"])
    return (("Casi entero", "Almost all") if mal else ("Entero", "All"))[i == "en"]

def impreso(t):
    return re.sub(r"\s+/\s+", "\n", re.sub(r"<<|>>|[{}]", "", t).replace("~", "(?)"))

def cita(t):
    return "> " + t.replace(" // ", "\n>\n> ")

def tabla(i):
    cab = ("| N.º | Fecha | Periódico | Firma | De qué trata | Clave | Qué se lee |" if i == "es" else
           "| No. | Date | Newspaper | Signed | What it says | Key | How much is read |")
    f = [cab, "|:---:|:---:|:---:|:---:|:---|:---:|:---:|"]
    for a in A:
        f.append(f"| {a['n']} | {fecha(a, i, True)} | *{a['periodico'].replace(' ', '&nbsp;')}* | {a['firma'].replace(' ', '&nbsp;') or '—'} | [{a['asunto_'+i]}](#a{a['n']}) | {CLAVE[i][a['sistema']]} | {estado(a, i).replace(' ', '&nbsp;')} |")
    return "\n".join(f)

def ficha(a, i):
    es = i == "es"
    o = [f'<a id="a{a["n"]}"></a>', "", f"#### {a['n']} · {a['asunto_'+i]}", ""]
    num = (f", n.º {a['numero']}" if es else f", no. {a['numero']}") if "numero" in a else ""
    l = f"*{fecha(a, i)}* · *{a['periodico']}*{num}, p. {a['pagina']}"
    l += f" · {'firma' if es else 'signed'} {a['firma']}" if a["firma"] else (" · sin firma" if es else " · unsigned")
    if a["id"]:
        l += f" · [{'ver la página en la BNE' if es else 'see the page at the BNE'}]({V.format(a['id'], a['pagina'])})"
    o += [l, ""]
    largo = a["grupo"] == "micape" or a["modo"] == "palabra"      # casi todo en claro: la copia va plegada
    if a["texto"] and largo:
        o += [f"<details><summary>{'Texto impreso' if es else 'Text as printed'}</summary>", "", cita(impreso(a["texto"])), "", "</details>", ""]
    elif a["texto"]:
        o += ["```text", impreso(a["texto"]), "```", ""]
    if es:
        o += [cita(a["lectura"]), ""]
    else:
        ing = cita(" // ".join(f"*{x}*" for x in a["lectura_en"].replace("*", "").split(" // ")))
        o += [cita(a["lectura"]), "", "**In English:**", "", ing, ""] if largo else [cita(a["lectura"]), ">", ing, ""]
    if a.get("nota_"+i):
        o += [a["nota_"+i], ""]
    return "\n".join(o)

def fichas(grupo, i):
    return "\n".join(ficha(a, i) for a in A if a["grupo"] == grupo)

vistos = sum(bool(a["texto"]) for a in A)
enteros = sum(estado(a, "es") == "Entero" for a in A)
dud = sum(len(re.findall(r"\[\?", a["lectura"])) for a in A)
serie = [a for a in A if a["grupo"] == "serie"]
firmados = sum(bool(a["firma"]) for a in serie)
lib = sum(a["periodico"] == "El Liberal" for a in A)
assert (len(A), vistos, len(serie)) == (28, 27, 22)

ES = f'''# Anuncios en clave en la prensa española, 1908-1913

[English](README.md) · **Español**

«Escríbeme lo que te sucede; te adoro con locura.» El 4 de octubre de 1908 esa frase salió impresa en *El Liberal* de Madrid, a la vista de todo el mundo. Pero salió así: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`.

Por lo que cuentan, sus autores no podían verse ni hablar con libertad. Les quedaba un recurso: poner un anuncio por palabras y disfrazarlo un poco. Aquí están reunidos los **28 anuncios en clave** que hemos encontrado en la prensa española anterior al 1 de abril de 1939. Todos son de entre 1908 y 1913. De cada uno se da la copia, la lectura y lo que no se entiende.

**Ir a:** [Cómo están escritos](#clave) · [Todos los anuncios](#todos) · [Cartas de amor](#amor) · [Otros mensajes](#otros) · [Los periódicos y su línea política](#periodicos) · [Fiabilidad y límites](#limites)

> **Qué fiabilidad tienen.** Hemos mirado {vistos} de los 28 anuncios en la página digitalizada, ampliada; el de *ABC* solo lo conocemos por un trozo. Las lecturas son de un modelo de Claude y **falta que las revise una persona experta**. No se intenta averiguar quiénes eran los firmantes, que usan iniciales o apodos.

<a id="clave"></a>

## Cómo están escritos

Son claves muy sencillas. No resistían a un lector con paciencia. Suponemos que bastaba con que un familiar o un vecino pasara de largo. Hay dos trucos, solos o juntos: **cambiar las vocales por números** y **escribir al revés**.

| Clave | Cómo funciona | Ejemplo | Anuncios |
|:---:|:---|:---:|:---:|
| **Solo al revés** | Las letras de cada palabra, de la última a la primera. En el 1 y el 3 va también al revés el orden de las palabras. | `noisap noc` → con pasión | 1, 2, 3 y 26 |
| **Números 54321, y al revés** | 5 = a, 4 = e, 3 = i, 2 = o, 1 = u. Las palabras con números van hacia delante; las que no llevan números, al revés. Y el mensaje se lee empezando por el final. | `c2m2 erpmeis` → siempre como | 4 a 24 |
| **Números 12345** | 1 = a, 2 = e, 3 = i, 4 = o, 5 = u. Solo en algunas palabras; el resto va en claro. | `c1r3ñ4` → cariño | 27 y 28 |
| **Números 12345 y 7890** | Como la anterior, y además 7 = r, 8 = s, 9 = t, 0 = n. | `0202` → nene | 25 |

### Un ejemplo, paso a paso

El anuncio [17](#a17) empieza en claro y termina con esto: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`

1. **Números por vocales:** t4 → te, q14 → que, 4scr3b4m4 → escríbeme.
2. **Dar la vuelta a las palabras que no llevan números:** Arucol → locura, noc → con, oroda → adoro, Edecus → sucede, ol → lo.
3. **Leer desde el final:** «Escríbeme lo que te sucede; te adoro con locura.»

### Detalles curiosos

- **La «ch» era una sola letra.** Al dar la vuelta a «noche» sale `echón`, y a «dichosos», `sosochid`: la *ch* queda entera, como en el alfabeto de entonces. No siempre lo cumple: «echas» sale `sahce`.
- **El 3 vale también por «y»**, y hay números que son números de verdad: «3 días», «8 1/2».
- **Letras sueltas.** S es un lugar donde se veían: en el anuncio [21](#a21) le pide «que fueras hoy a S». C y H parecen otros lugares o casas; eso es una deducción. No sabemos qué son «2.ª», «3.ª», «primera» y «segunda».

<a id="todos"></a>

## Todos los anuncios

{tabla("es")}

La copia completa está también en [datos/transcripciones.md](datos/transcripciones.md), y la lista para hoja de cálculo, en [datos/anuncios.csv](datos/anuncios.csv).

<a id="amor"></a>

## Cartas de amor

Aquí están los 28. No hemos forzado el reparto: todos los que se leen son mensajes de amor. El de *ABC* se pone en este grupo por el trozo que se conoce.

Cómo leer las fichas: en la copia, (?) marca lo que se ve mal o es dudoso. En la lectura, [palabra] la ponemos nosotros, [?palabra] es dudosa, [...] no se puede leer y [... 3] son tres palabras sin leer. La puntuación es nuestra.

<a id="serie"></a>

### El novio de *El Liberal*, 1908-1909

Son 22 anuncios en quince meses, del 16 de mayo de 1908 al 8 de agosto de 1909. Leídos seguidos cuentan una historia: un hombre pasa por delante de una casa esperando que ella se asome, se citan en un sitio que llama S, ella cae enferma, luego él, hay un disgusto serio, y meses después le pide una carta que irá a recoger a medianoche en mitad de la calle.

**¿Es siempre la misma pareja?** Es lo que creemos, pero es una deducción. A favor están la misma clave, el mismo periódico, los mismos lugares (S, C, H) y las mismas frases. Solo {firmados} de los 22 van firmados, y los {firmados}, por «H. de S.».

{fichas("serie", "es")}
[↑ Todos los anuncios](#todos)

<a id="micape"></a>

### La carta a Micape, 1913

Un hombre que firma «C.» escribe a «Micape» largas cartas en *El Liberal*, partidas en siete u ocho anuncios seguidos. Casi todo va en claro, en estilo de telegrama. Solo pone en números lo que más le compromete o le duele.

{fichas("micape", "es")}
[↑ Todos los anuncios](#todos)

<a id="sueltos"></a>

### Anuncios sueltos

{fichas("suelto", "es")}
**Uno que no contamos.** En el mismo número de *El Gran Bufón* que Pepillo (22 de febrero de 1913, p. 15) se lee: «CAPAZ soy de no volver si estuviera seguro de 38910. Nez.» El 38910 **está sin leer**: con la clave de Pepillo daría «istan», que no dice nada. No fuimos los únicos. Dos semanas después ([n.º 12]({N_NEZ}), 8 de marzo, p. 11) le contestaron en el mismo periódico: «NEZ. Tu anuncio del Gran Bufón del día 22 Febrero no lo pude entender. ¡Ni nadie! Te espera… sentada, tu Oreille.» *Nez* y *oreille* son «nariz» y «oreja» en francés.

[↑ Todos los anuncios](#todos)

<a id="otros"></a>

## Otros mensajes

**En este grupo no hay ningún anuncio**, solo una noticia que prueba que existieron.

El 21 de agosto de 1896, [*La Correspondencia de España*]({N_COR}) (p. 3) contó cómo se entendían unos estafadores de Madrid con sus cómplices, presos en Inglaterra: ponían en periódicos madrileños «anuncios convenidos entre ellos», y les contestaban con otros en *The Times*. Otra trama usaba números de lotería que en realidad eran nombres propios. [*El Nacional*]({N_NAC}) dio la misma noticia ese día. No hemos localizado los anuncios.

<a id="periodicos"></a>

## Los periódicos y su línea política

De los firmantes no hay retratos ni datos. Sí se sabe en qué periódicos publicaban. «Izquierda» y «derecha» se dicen aquí **para la época**: en 1908 España era una monarquía en la que se turnaban en el gobierno conservadores y liberales. Pedir una república, aunque fuera con moderación, era estar a la izquierda.

| Periódico | Anuncios | Años de vida | Línea en esas fechas | En una palabra |
|:---:|:---:|:---:|:---|:---:|
| *El Liberal* | {lib} | 1879‑1939 | Republicana moderada, contra los conservadores de Maura | Izquierda moderada |
| *El Gran Bufón* | 2 | 1912‑1913 | Humor y sátira contra el poder, sin partido declarado | Crítico, sin partido |
| *ABC* | 1 | Desde&nbsp;1903 | Monárquica y conservadora | Derecha |
| *La Correspondencia de España* | Noticia de 1896 | 1859‑1925 | Informativa, monárquica, sin partido | Centro |
| *El Nacional* | Noticia de 1896 | 1894‑1934 | No hemos encontrado fuente | Sin datos |

**El Liberal.** Salió el 31 de mayo de 1879, fundado por redactores que dejaron *El Imparcial*. La BNE lo describe como republicano moderado, leído sobre todo por las capas obreras, y dice que fue el que introdujo y afianzó en España los anuncios por palabras. Eso ayuda a entender por qué casi todos los anuncios en clave están ahí. Desde 1906 era de la Sociedad Editorial de España, el llamado «Trust», que presidía Miguel Moya. Desde 1907 lo dirigía Alfredo Vicenti. Hacía oposición a Maura y veía bien al Partido Liberal de Moret y Canalejas. Se vendió a los hermanos Busquets en 1923 y dejó de salir en marzo de 1939, incautado. [Fuente: ficha de la BNE]({F_LIB}).

**El Gran Bufón.** Fue un semanario ilustrado de humor, de aire modernista. Duró 19 números, del 22 de diciembre de 1912 al 3 de mayo de 1913. Lo fundó, dirigió y editó el dibujante Ricardo Marín, que después de la guerra se exilió en México. Atacaba tanto al conservador Maura como al liberal Romanones, a la burocracia y a la burguesía. La BNE cree probable que lo cerrara una orden del ministerio. No encontramos que se declarara de ningún partido. [Fuente: ficha de la BNE]({F_BUF}).

**ABC.** Lo fundó Torcuato Luca de Tena en 1903 y era diario desde 1905. La BNE lo llama «monárquico-conservador». En 1908, el año de nuestro anuncio, era por tanto el diario de derechas de esta lista. La ficha del propio *ABC* no trae perfil; la descripción está en la de su revista hermana. Fuentes: [ficha de *Blanco y Negro*]({F_BYN}) y [ficha de *ABC*]({F_ABC}), en la BNE; la fecha de 1905, en [Biografías y Vidas](https://www.biografiasyvidas.com/biografia/l/luca_de_tena_torcuato.htm).

**La Correspondencia de España.** Fue el gran diario de noticias del siglo XIX, fundado por Manuel María de Santa Ana. Presumía de no ser de ningún partido; la BNE habla de «neutralidad monárquica». En 1896 lo dirigía Andrés Mellado. Desapareció en 1925. [Fuente: ficha de la BNE]({F_COR}).

**El Nacional.** Según su ficha en la BNE, salió de 1894 a 1934. La [ficha]({F_NAC}) no dice nada de su línea política y en dos búsquedas no hemos encontrado otra fuente. Preferimos dejarlo sin clasificar.

<a id="limites"></a>

## Fiabilidad y límites

- **Comprobado.** Los {vistos} anuncios que tienen copia se han leído en la página, ampliada. Un [programa](analisis/comprobar_lecturas.py) aplica la clave a la copia y confirma que sale la lectura, palabra por palabra. De 1.438 palabras impresas, 17 están sin leer y 19 se leen como errata o con otra grafía. Eso prueba que la lectura sale de la copia, no que la copia sea perfecta.
- **Entero o casi.** {enteros} anuncios se leen enteros. En los demás hay algún hueco o alguna de las {dud} palabras dudosas, marcadas con [?].
- **Deducido.** Que los 22 anuncios de 1908-1909 sean de la misma pareja, y qué significan S, C y H.
- **Sin ver.** El de *ABC* solo se puede consultar en los ordenadores de la BNE. Lo copiamos del trozo que enseña el buscador.
- **Faltan anuncios, casi seguro.** El buscador de la BNE solo encuentra lo que la máquina leyó bien, y estos anuncios los lee mal. No hemos encontrado ninguno entre 1914 y 1939; eso no prueba que no los hubiera. Se probaron pocas claves, todas sencillas.
- **Publicados antes.** En tres búsquedas en la web y una en [Cyphersolver](https://cyphersolver.com/) no hemos encontrado estos anuncios. Puede haber estudios que no conozcamos.
- **Las claves eran fáciles.** Lo que tiene interés aquí no es la clave, sino los mensajes: qué se escondía y de quién.

## De dónde salen

Los periódicos se consultan en la [Hemeroteca Digital](https://hemerotecadigital.bne.es/) de la Biblioteca Nacional de España (BNE). Cada ficha enlaza su página. Aquí no se reproduce ninguna imagen.

El texto se puede reutilizar con la licencia [CC BY 4.0](LICENSE-CC-BY-4.0.md), y el código, con la [MIT](LICENSE). Si encuentras otro anuncio, o una lectura mejor, abre un aviso en este repositorio.

Página hermana: [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas).
'''

EN = f'''# Notices in cipher in the Spanish press, 1908-1913

**English** · [Español](README.es.md)

“Write to me what is happening to you; I adore you madly.” On 4 October 1908 that sentence was printed in the Madrid daily *El Liberal*, for everyone to see. But it was printed like this: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`.

From what they say, the writers could not meet or talk freely. They had one way out: to place a classified notice and disguise it a little. This page gathers the **28 notices in cipher** we have found in the Spanish press before 1 April 1939. All of them date from 1908 to 1913. For each one we give the copy, the reading and whatever is not understood.

**Go to:** [How they are written](#clave) · [All the notices](#todos) · [Love letters](#amor) · [Other messages](#otros) · [The newspapers and their politics](#periodicos) · [Reliability and limits](#limites)

> **How reliable they are.** We have looked at {vistos} of the 28 notices on the digitised page, enlarged; the one in *ABC* we know only from a fragment. The readings are by a Claude model and **have yet to be reviewed by an expert**. No attempt is made to find out who the writers were; they use initials or nicknames.

<a id="clave"></a>

## How they are written

The keys are very simple. They would not hold out against a patient reader. We suppose it was enough that a relative or a neighbour should pass them by. There are two tricks, used alone or together: **turning the vowels into numbers** and **writing backwards**.

| Key | How it works | Example | Notices |
|:---:|:---|:---:|:---:|
| **Just backwards** | The letters of each word, from last to first. In 1 and 3 the order of the words is reversed too. | `noisap noc` → con pasión | 1, 2, 3 and 26 |
| **Numbers 54321, backwards** | 5 = a, 4 = e, 3 = i, 2 = o, 1 = u. Words with numbers run forwards; words without numbers run backwards. And the message is read starting from the end. | `c2m2 erpmeis` → siempre como | 4 to 24 |
| **Numbers 12345** | 1 = a, 2 = e, 3 = i, 4 = o, 5 = u. Only in some words; the rest is in clear. | `c1r3ñ4` → cariño | 27 and 28 |
| **Numbers 12345 and 7890** | As above, plus 7 = r, 8 = s, 9 = t, 0 = n. | `0202` → nene | 25 |

### An example, step by step

Notice [17](#a17) begins in clear and ends with this: `Arucol noc oroda t4. Edecus t4 q14 ol 4scr3b4m4`

1. **Numbers into vowels:** t4 → te, q14 → que, 4scr3b4m4 → escríbeme.
2. **Turn round the words that have no numbers:** Arucol → locura, noc → con, oroda → adoro, Edecus → sucede, ol → lo.
3. **Read from the end:** «Escríbeme lo que te sucede; te adoro con locura.» (Write to me what is happening to you; I adore you madly.)

### Curious details

- **“Ch” was a single letter.** Turning *noche* round gives `echón`, and *dichosos* gives `sosochid`: the *ch* stays whole, as in the Spanish alphabet of the time. He does not always keep to it: *echas* comes out as `sahce`.
- **3 also stands for “y”** (“and”), and some numbers are real numbers: “3 days”, “8 1/2”.
- **Single letters.** S is a place where they met: in notice [21](#a21) he asks her “to go to S today”. C and H seem to be other places or houses; that is a deduction. We do not know what “2nd”, “3rd”, “first” and “second” are.

<a id="todos"></a>

## All the notices

{tabla("en")}

The complete copy is also in [datos/transcripciones.md](datos/transcripciones.md) (in Spanish), and the list for a spreadsheet in [datos/anuncios.csv](datos/anuncios.csv).

<a id="amor"></a>

## Love letters

All 28 are here. We have not forced the sorting: every one that can be read is a love message. The one in *ABC* is placed in this group because of the fragment that is known.

How to read the entries: in the copy, (?) marks what is hard to see or doubtful. In the reading, [word] is supplied by us, [?word] is doubtful, [...] cannot be read and [... 3] means three unread words. The punctuation is ours.

<a id="serie"></a>

### The sweetheart of *El Liberal*, 1908-1909

These are 22 notices in fifteen months, from 16 May 1908 to 8 August 1909. Read one after another they tell a story: a man walks past a house hoping that she will look out, they meet at a place he calls S, she falls ill, then he does, there is a serious quarrel, and months later he asks her for a letter that he will pick up at midnight in the middle of the street.

**Is it always the same couple?** We believe so, but it is a deduction. In favour are the same key, the same newspaper, the same places (S, C, H) and the same phrases. Only {firmados} of the 22 are signed, and all {firmados} by “H. de S.”.

{fichas("serie", "en")}
[↑ All the notices](#todos)

<a id="micape"></a>

### The letter to Micape, 1913

A man who signs “C.” writes “Micape” long letters in *El Liberal*, split into seven or eight notices in a row. Almost everything is in clear, in telegram style. He puts into numbers only what compromises or hurts him most.

{fichas("micape", "en")}
[↑ All the notices](#todos)

<a id="sueltos"></a>

### Single notices

{fichas("suelto", "en")}
**One we do not count.** The same issue of *El Gran Bufón* that carries Pepillo (22 February 1913, p. 15) says: «CAPAZ soy de no volver si estuviera seguro de 38910. Nez.» (I am capable of not coming back if I were sure of 38910.) The 38910 **remains unread**: with Pepillo's key it would give “istan”, which means nothing. We were not the only ones. Two weeks later ([no. 12]({N_NEZ}), 8 March, p. 11) came a reply in the same paper: «NEZ. Tu anuncio del Gran Bufón del día 22 Febrero no lo pude entender. ¡Ni nadie! Te espera… sentada, tu Oreille.» (I could not understand your notice of 22 February. Nor could anyone! Waiting for you… sitting down, your Oreille.) *Nez* and *oreille* are French for “nose” and “ear”.

[↑ All the notices](#todos)

<a id="otros"></a>

## Other messages

**There is no notice in this group**, only a news item showing that they existed.

On 21 August 1896 [*La Correspondencia de España*]({N_COR}) (p. 3) told how some Madrid swindlers kept in touch with their accomplices, prisoners in England: they placed in Madrid newspapers “notices agreed between them”, and were answered with others in *The Times*. Another ring used lottery numbers that really stood for people's names. [*El Nacional*]({N_NAC}) carried the same news that day. We have not located the notices.

<a id="periodicos"></a>

## The newspapers and their politics

There are no portraits of the writers and nothing is known about them. We do know which newspapers they used. “Left” and “right” are meant here **for the time**: in 1908 Spain was a monarchy in which conservatives and liberals took turns in government. To ask for a republic, even moderately, was to be on the left.

| Newspaper | Notices | Years published | Line at that time | In a word |
|:---:|:---:|:---:|:---|:---:|
| *El Liberal* | {lib} | 1879‑1939 | Moderate republican, against Maura's conservatives | Moderate left |
| *El Gran Bufón* | 2 | 1912‑1913 | Humour and satire against those in power, no declared party | Critical, no party |
| *ABC* | 1 | Since&nbsp;1903 | Monarchist and conservative | Right |
| *La Correspondencia de España* | News item of 1896 | 1859‑1925 | News, monarchist, no party | Centre |
| *El Nacional* | News item of 1896 | 1894‑1934 | We have found no source | No data |

**El Liberal.** It first appeared on 31 May 1879, founded by journalists who left *El Imparcial*. The Spanish national library (BNE) describes it as moderate republican, read above all by the working classes, and says that it introduced classified notices to Spain and made them take root. That helps to explain why almost all the notices in cipher are there. From 1906 it belonged to the Sociedad Editorial de España, the so-called “Trust”, chaired by Miguel Moya. From 1907 its editor was Alfredo Vicenti. It opposed Maura and looked kindly on the Liberal Party of Moret and Canalejas. It was sold to the Busquets brothers in 1923 and ceased in March 1939, when it was seized. [Source: BNE record]({F_LIB}).

**El Gran Bufón.** An illustrated humour weekly with a modernist air. It lasted 19 issues, from 22 December 1912 to 3 May 1913. It was founded, edited and published by the cartoonist Ricardo Marín, who went into exile in Mexico after the war. It attacked the conservative Maura as well as the liberal Romanones, the bureaucracy and the bourgeoisie. The BNE thinks it was probably closed by order of the ministry. We have not found that it declared itself for any party. [Source: BNE record]({F_BUF}).

**ABC.** Founded by Torcuato Luca de Tena in 1903 and a daily since 1905. The BNE calls it “monárquico-conservador” (monarchist and conservative). In 1908, the year of our notice, it was therefore the right-wing daily of this list. The record of *ABC* itself has no profile; the description is in that of its sister magazine. Sources: [record of *Blanco y Negro*]({F_BYN}) and [record of *ABC*]({F_ABC}), at the BNE; the date of 1905, in [Biografías y Vidas](https://www.biografiasyvidas.com/biografia/l/luca_de_tena_torcuato.htm).

**La Correspondencia de España.** The great news daily of the nineteenth century, founded by Manuel María de Santa Ana. It prided itself on belonging to no party; the BNE speaks of “monarchist neutrality”. In 1896 its editor was Andrés Mellado. It disappeared in 1925. [Source: BNE record]({F_COR}).

**El Nacional.** According to its BNE record it was published from 1894 to 1934. The [record]({F_NAC}) says nothing about its politics, and two searches turned up no other source. We prefer to leave it unclassified.

<a id="limites"></a>

## Reliability and limits

- **Checked.** The {vistos} notices that have a copy were read on the page, enlarged. A [program](analisis/comprobar_lecturas.py) applies the key to the copy and confirms that the reading comes out, word by word. Of 1,438 printed words, 17 are unread and 19 are read as misprints or variant spellings. That proves that the reading follows from the copy, not that the copy is perfect.
- **All or almost.** {enteros} notices are read in full. The others have some gap or one of the {dud} doubtful words, marked with [?].
- **Deduced.** That the 22 notices of 1908-1909 are by the same couple, and what S, C and H mean.
- **Not seen.** The one in *ABC* can only be consulted on the computers inside the BNE. We copied it from the fragment shown by the search engine.
- **Notices are missing, almost certainly.** The BNE search engine finds only what the machine read correctly, and it reads these notices badly. We have found none between 1914 and 1939; that does not prove there were none. Few keys were tried, all of them simple.
- **Published before.** In three web searches and one in [Cyphersolver](https://cyphersolver.com/) we did not find these notices. There may be studies we do not know of.
- **The keys were easy.** What is interesting here is not the key but the messages: what was hidden, and from whom.

## Where they come from

The newspapers can be consulted in the [Hemeroteca Digital](https://hemerotecadigital.bne.es/) of the Biblioteca Nacional de España (BNE). Each entry links to its page. No image is reproduced here.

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
