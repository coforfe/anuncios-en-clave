"""Escribe el capítulo «Durante la guerra» en español (guerra.es.md) y en inglés (guerra.md).

Uso: python3 -I analisis/crear_guerra.py .   Los recuentos salen de datos/guerra_ejemplares.csv.
"""
import csv, pathlib, re, sys

R = pathlib.Path(sys.argv[1])
V = "https://hemerotecadigital.bne.es/hd/es/viewer?id={}&page={}"
C = "https://hemerotecadigital.bne.es/hd/es/card?sid="
with open(R / "datos/guerra_ejemplares.csv", encoding="utf-8") as f:
    E = list(csv.DictReader(f))
def n(p, a, c=False):
    return sum(e["periodico"] == p and e["fecha"][:4] in a and (not c or e["mensajes_personales"] == "sí") for e in E)
def filas(y):
    T = [("El Liberal", "1936"), ("El Liberal", "1937"), ("El Liberal", "1938‑1939"), ("La Libertad", f"1936 {y} 1938"), ("La Voz", f"1936 {y} 1937"), ("Ahora", "1936"), ("La Unión (Sevilla)", "1936")]
    A = [(p, t, re.findall(r"\d{4}", t)) for p, t in T]
    assert sum(n(p, a) for p, _, a in A) == len(E)
    return "\n".join(f"| *{p}* | {t} | {n(p, a)} | {n(p, a, True)} |" for p, t, a in A)
tarde = sum(e["fecha"] >= "1938" for e in E)
total, con = len(E), sum(e["mensajes_personales"] == "sí" for e in E)
AH, LB = V.format("74e241e0-6670-4741-b7aa-b3ba10d6a583", 21), V.format("d93cccee-6744-475c-bce4-8bc97b56e12e", 8)
M1, M2 = V.format("c1e9a309-1a3d-46c4-afa9-c0d03d5de208", 8), V.format("e4f2551e-6cc1-4a0e-a228-a963d2a9b701", 8)
M3, M4 = V.format("4dce3238-46dc-44de-9772-2273ba882842", 4), V.format("d725e2ab-4a81-49a9-81c7-d7a20bc01d05", 8)
M5 = V.format("d40ad9a4-e47e-4d5a-a0ba-9da458efb8d2", 4)
VZ, V2 = V.format("028fd204-10dd-42f1-b424-dc2be3be6814", 2), V.format("c9c29662-fbf2-4fc1-ae05-76296388c0f6", 2)
CR, NO = V.format("e93da37f-ba01-430c-be45-5c3c4378d882", 4), V.format("8c3634aa-1798-4d56-be8d-a1d7b4a45ec5", 2)
G = [V.format("055db433-8f79-4fd2-a1f4-e4b0a55e0622", 8), V.format("b3941eec-c419-48e2-956e-d75989e0e61c", 8), V.format("a912a840-b679-46b8-902e-4fd62c8a7cf1", 4)]
P1, P2, P3 = V.format("ad0bee81-bf74-42f2-8608-eba81b6d62f8", 8), V.format("62bb1083-5e4c-4b2a-a2a3-8feb146adbc5", 8), V.format("54ccc4ef-1b94-4e77-821f-05760aa02dd8", 10)
FA, FL, FV, FC, FN = (C + x for x in ("16ab251c-7eca-416c-9244-3428d55cc3fb", "3d6409e9-5d21-48ec-9239-f9c134dda9a1",
    "476b6379-60ba-4e36-a472-de364fd10d49", "0b7bf6d3-2a7f-411c-971e-067d2887ea55", "65a25dde-bb9e-4e08-9fb7-4df24b2a6625"))
UN = C + "5d136b1a-6884-40f1-9ad1-25f918ab3893"
LI = C + "ffc97910-eb5d-4002-a605-568b9a18499f"

ES = f'''# Mensajes en la prensa durante la Guerra Civil (1936-1939)

[English](guerra.md) · **Español** · [← Antes de la guerra](README.es.md)

Segunda etapa del [estudio](README.es.md), del 18 de julio de 1936 al 1 de abril de 1939.

> **Mensajes cifrados encontrados: ninguno.**
>
> Hemos mirado {total} ejemplares y no ha salido ningún anuncio en clave como [los 28 de 1908-1913](README.es.md#todos).

Lo que hay en esta página es otra cosa, en dos partes:

1. **[Mensajes personales sin cifrar](#mensajes)**, que cualquiera podía leer.
2. **[Noticias que hablan de cifra](#noticias)**, pero que no traen el texto cifrado.

**Ir a:** [Mensajes sin cifrar](#mensajes) · [Noticias sobre cifra](#noticias) · [Qué hemos mirado](#mirado) · [Los periódicos](#periodicos) · [Límites](#limites)

<a id="mensajes"></a>

## 1. Mensajes personales, sin cifrar

Casi todos salieron en el apartado «Correspondencia» de *El Liberal*. Cualquiera podía leerlos: no están en clave.

### De octubre de 1936 a mayo de 1937 · «Rafael Bilbao» y «Matilde Zaragoza»

**El Liberal**, Madrid, apartado «Correspondencia»  
*Mensajes en claro · Los nombres parecen supuestos*

![Recorte del 11 de octubre de 1936: Matilde Zaragoza](docs/img/guerra_1936-10-11_liberal.png)

| Fecha | Lo que dice |
|:---:|:---|
| [11&nbsp;oct&nbsp;1936]({M1}) | «Matilde Zaragoza. Suspendida entrevista lunes. Recoge carta sitio costumbre. Rafael.» |
| [16&nbsp;oct&nbsp;1936]({M2}) | «Matilde Zaragoza. Viernes siete cuarto sitio costumbre. Rafael.» |
| [15&nbsp;nov&nbsp;1936]({M3}) | «Rafael Bilbao. Escribí jueves; recoge carta. Zaragoza.» |
| [4&nbsp;may&nbsp;1937]({M4}) | «Rafael Bilbao; recoge carta. Zaragoza.» |
| [9&nbsp;may&nbsp;1937]({M5}) | «Bilbao Zaragoza; agradeceré cambien de nombre para comunicarse por coincidir con mi nombre y apellido. — R. B.» |

![Recorte del 9 de mayo de 1937: la queja de R. B.](docs/img/guerra_1937-05-09_liberal.png)

Cinco días después del cuarto mensaje, alguien que firma R. B. les pide que cambien de nombre, porque coincide con el suyo.

**Qué se deduce, y no está probado:** que «Bilbao» y «Zaragoza» eran nombres convenidos y que los cuatro mensajes son de las mismas dos personas. Por el tono parecen una pareja. Nada indica que hablaran de la guerra ni de política. No intentamos averiguar quiénes eran.

---

### Otros mensajes: cortos y en claro

La gente siguió escribiéndose por el periódico. Lo nuevo es que ahora muchos dicen, antes que nada, que siguen bien:

- [4 de agosto de 1936]({P1}): «Ayer aguardé. Espérote mañana seis tarde. Estoy bien. Deseo estéis sin novedad. Plata.»
- [18 de octubre de 1936]({P2}): «Gloria. Estoy bien. Espero dos y cinco, a las tres y media si puedes. Te quiere, Tu vida.» Lo de «dos y cinco» quizá sean días; no está claro.
- «Rubito» escribe tres veces a «Cotorra» o «Cotorrita»: el [30 de agosto]({G[0]}), el [20 de septiembre]({G[1]}) y el [14 de noviembre de 1936]({G[2]}). La última: «Cotorra, recoje carta y déjame la tuya en continental.»

En [*Ahora*]({P3}), el 1 de septiembre de 1936, varios soldados «solicitan madrina de guerra», una mujer que les escribiera al frente.

<a id="noticias"></a>

## 2. Noticias que hablan de cifra

Son contexto, no hallazgos: **ninguna trae impreso el texto cifrado**. Van por fecha.

### 25 de julio de 1936 · Un telegrama cifrado, publicado ya traducido

**Ahora**, Madrid, p. 21, y **La Libertad**, Madrid, p. 8  
*Noticia, no anuncio · El texto cifrado no se publicó*

![Recorte de Ahora: la nota sobre el dinero para la revuelta](docs/img/guerra_1936-07-25_ahora.png)

![Recorte de La Libertad con la misma nota](docs/img/guerra_1936-07-25_libertad.png)

Una semana después del golpe, el Ministerio de la Gobernación dio por radio una nota contra el banquero Juan March, a quien acusaba de pagar la sublevación. Decía haber captado «un radio del general Franco al jefe de la Comandancia de Baleares»:

> «Preguntad a Palma de Mallorca a la Banca March las señas de Juan March en Biarritz y comunicarlas urgentemente.»

Y añadía: «El telegrama va cifrado, y ha sido traducido en Madrid por elementos técnicos afectos hace unos minutos.»

**Qué se puede decir.** Es la versión de un Gobierno en guerra. Como no se publicó el texto cifrado, no podemos comprobar la traducción. Se envió ya empezada la guerra, así que tampoco prueba que antes hubiera mensajes ocultos en los anuncios.

[Ver *Ahora* en la BNE]({AH}) · [Ver *La Libertad* en la BNE]({LB})

---

### 12 de enero de 1937 · Prohibido repetir en claro un mensaje cifrado

**La Voz**, Madrid, p. 2  
*Orden del Ministerio de la Guerra*

![Recorte de La Voz: el párrafo 64 del reglamento de transmisiones](docs/img/guerra_1937-01-12_voz.png)

La orden recuerda a los militares que no pueden «repetir íntegro ni en extracto un mensaje cifrado anteriormente expedido o recibido», ni dar explicaciones sobre él en lenguaje corriente. Tiene sentido: quien tiene el mismo mensaje cifrado y en claro puede sacar la clave.

[Ver la página en la BNE]({VZ})

---

### 3 de abril de 1937 · Una clave por radio

**La Voz**, Madrid, p. 2  
*Noticia, no anuncio · Sin recorte, porque da nombres de detenidos*

Cuenta la detención en Asturias de un grupo que quería pasar por mar a la otra zona. Según la policía, pensaban hablar con sus familias «mediante una clave» desde la emisora de Grado, en manos de los sublevados. Es la versión de un solo lado.

[Ver la página en la BNE]({V2})

---

### 10 de octubre de 1937 · Los espías y los anuncios por palabras

**Crónica**, Madrid, p. 4, «La lucha contra los espías»  
*Reportaje, con el sello «Visado por la Censura»*

![Recorte de Crónica: los anuncios por palabras como sistema de los espías](docs/img/guerra_1937-10-10_cronica.png)

> «Otro sistema, clásico también, de transmisión es el de los anuncios por palabras en periódicos de gran tirada y de rápido envío a los países neutrales. Un anuncio de éstos, en el que se pide una habitación de determinadas condiciones, o se ofrece colocación de capitales, o se solicita empleo, puede contener, mediante una clave convenida, informes de espionaje que, al pasar el periódico la frontera, son recogidos y transmitidos rápidamente […]»

El reportaje habla sobre todo de la Primera Guerra Mundial y no cita ningún caso español. Trae también una lista de palabras convenidas («Villa» quería decir regimiento; «Aldea», artillería; «Barco», puente) y esta clave hecha con notas de música:

![Dibujo de Crónica: un abecedario con notas de música](docs/img/guerra_1937-10-10_cronica_musica.png)

**Por qué importa aquí.** Un anuncio así se lee como uno corriente. Sin saber lo pactado, nadie puede distinguirlo: ni a ojo ni con un programa.

[Ver la página en la BNE]({CR})

---

### 12 de noviembre de 1937 · Los que trabajaban con la cifra

**La Noche**, Barcelona, p. 2  
*Normas del Ejército republicano sobre quién se libraba de ir a filas*

![Recorte de La Noche: los Gabinetes de Cifra y Clave](docs/img/guerra_1937-11-12_noche.png)

Había «Gabinetes de Cifra y Clave». Se libraba de ir a filas su «personal técnico en cifrado, descifrado y creación de clave, cuya especialización requiera más de tres meses de aprendizaje».

[Ver la página en la BNE]({NO})

<a id="mirado"></a>

## Qué hemos mirado

| Periódico | Años | Ejemplares | Con mensajes personales |
|:---:|:---:|:---:|:---:|
{filas("y")}
| **Total** | | **{total}** | **{con}** |

Todos se han visto en la imagen; en algunos, solo una parte de la página de anuncios. «Con mensajes personales» quiere decir que se vio el apartado «Correspondencia». En lo visto de 1938 y 1939 ese apartado ya no aparece. De *La Unión* se vio una página de cada número, y en ninguna había anuncios por palabras. Las noticias de más arriba salieron buscando «cifrado», «clave» y palabras parecidas.

A 15 de los mensajes, copiados a mano de la página, les pasamos además un programa que prueba claves sencillas. No encontró ninguna: están en claro.

[Lista de los {total} ejemplares, con su página e identificador en la BNE](datos/guerra_ejemplares.csv).

<a id="periodicos"></a>

## Los periódicos

Todos son de la zona republicana menos *La Unión*, que salía en la zona sublevada.

| Periódico | Ciudad | Años de vida | Línea política |
|:---:|:---:|:---:|:---|
| [*El Liberal*]({LI}) | Madrid | 1879‑1939 | Republicana moderada |
| [*La Libertad*]({FL}) | Madrid | 1919‑1939 | Republicana de izquierdas. Juan March la controló de 1924 a 1934 |
| [*La Voz*]({FV}) | Madrid | 1920‑1939 | Republicana, próxima a Azaña desde 1932 |
| [*Crónica*]({FC}) | Madrid | 1929‑1938 | Revista gráfica, liberal y republicana |
| [*Ahora*]({FA}) | Madrid | 1930‑1938 | La ficha no la describe; cita como colaboradoras a las Juventudes Socialistas Unificadas |
| [*La Noche*]({FN}) | Barcelona | 1929‑1937, lo digitalizado | La ficha no la describe |
| [*La Unión*]({UN}) | Sevilla | Desde 1918; la BNE tiene de julio a diciembre de 1936 | Carlista, de la derecha tradicionalista |

Fuente: la ficha de cada uno en la Biblioteca Nacional de España.

<a id="limites"></a>

## Límites

- **Es una primera cala.** Son {total} ejemplares para casi tres años. Que no haya salido ninguna clave no prueba que no las hubiera.
- **De la otra zona hay muy poco.** Solo cuatro páginas de *La Unión*, de octubre de 1936. Casi toda la prensa sublevada solo se consulta en los ordenadores de la BNE.
- **De 1938 y 1939 hay poco**: {tarde} ejemplares, y varios vistos solo en parte.
- **Las noticias son de parte.** La prensa pasaba censura y cada lado contaba su versión.
- **Sin revisar.** Las copias son de un modelo de Claude y falta que las mire una persona experta.
- **Los mensajes militares cifrados** irán en un capítulo aparte.

Los recortes son «Imágenes procedentes de los fondos de la Biblioteca Nacional de España», con licencia CC BY 4.0; solo se han recortado y ampliado. El de *Ahora* lleva también texto de otras noticias, porque la nota pasa de una columna a la siguiente.
'''

EN = f'''# Messages in the press during the Spanish Civil War (1936-1939)

**English** · [Español](guerra.es.md) · [← Before the war](README.md)

Second stage of the [study](README.md), from 18 July 1936 to 1 April 1939.

> **Messages in cipher found: none.**
>
> We have looked at {total} issues and no notice in cipher has turned up like [the 28 of 1908-1913](README.md#todos).

What this page holds is something else, in two parts:

1. **[Personal messages, not in cipher](#mensajes)**, which anyone could read.
2. **[News items about ciphers](#noticias)**, which do not give the enciphered text.

**Go to:** [Messages not in cipher](#mensajes) · [News about ciphers](#noticias) · [What we have searched](#mirado) · [The newspapers](#periodicos) · [Limits](#limites)

<a id="mensajes"></a>

## 1. Personal messages, not in cipher

Nearly all came out in the “Correspondencia” section of *El Liberal*. Anyone could read them: they are not in cipher.

### October 1936 to May 1937 · “Rafael Bilbao” and “Matilde Zaragoza”

**El Liberal**, Madrid, “Correspondencia” section  
*Messages in plain Spanish · The names look assumed*

![Clipping of 11 October 1936: Matilde Zaragoza](docs/img/guerra_1936-10-11_liberal.png)

| Date | What it says |
|:---:|:---|
| [11&nbsp;Oct&nbsp;1936]({M1}) | «Matilde Zaragoza. Suspendida entrevista lunes. Recoge carta sitio costumbre. Rafael.» (Monday's meeting is off. Collect letter at the usual place.) |
| [16&nbsp;Oct&nbsp;1936]({M2}) | «Matilde Zaragoza. Viernes siete cuarto sitio costumbre. Rafael.» (Friday, quarter past seven, usual place.) |
| [15&nbsp;Nov&nbsp;1936]({M3}) | «Rafael Bilbao. Escribí jueves; recoge carta. Zaragoza.» (I wrote on Thursday; collect letter.) |
| [4&nbsp;May&nbsp;1937]({M4}) | «Rafael Bilbao; recoge carta. Zaragoza.» (Collect letter.) |
| [9&nbsp;May&nbsp;1937]({M5}) | «Bilbao Zaragoza; agradeceré cambien de nombre para comunicarse por coincidir con mi nombre y apellido. — R. B.» (I would be grateful if you changed the name you use to communicate, as it is the same as my first name and surname.) |

![Clipping of 9 May 1937: R. B.'s complaint](docs/img/guerra_1937-05-09_liberal.png)

Five days after the fourth message, someone signing R. B. asks them to change names, because one of them is the same as their own.

**What we infer, and is not proven:** that “Bilbao” and “Zaragoza” were agreed names and that the four messages are by the same two people. From the tone they seem to be a couple. Nothing suggests that they were talking about the war or politics. We make no attempt to find out who they were.

---

### Other messages: short and in plain Spanish

People went on writing to each other through the newspaper. What is new is that many now say, before anything else, that they are still well:

- [4 August 1936]({P1}): «Ayer aguardé. Espérote mañana seis tarde. Estoy bien. Deseo estéis sin novedad. Plata.» (I waited yesterday. I expect you tomorrow at six. I am well. I hope you are all safe.)
- [18 October 1936]({P2}): «Gloria. Estoy bien. Espero dos y cinco, a las tres y media si puedes. Te quiere, Tu vida.» (I am well. I wait “two and five”, at half past three if you can. Loves you, Your life. The “two and five” may be dates; it is not clear.)
- “Rubito” (Blondie) writes three times to “Cotorra” or “Cotorrita” (Parrot): on [30 August]({G[0]}), [20 September]({G[1]}) and [14 November 1936]({G[2]}). The last one: «Cotorra, recoje carta y déjame la tuya en continental.» (Collect letter and leave me yours at the «continental», probably a messenger office.)

In [*Ahora*]({P3}), on 1 September 1936, several soldiers «solicitan madrina de guerra»: they ask for a “war godmother”, a woman who would write to them at the front.

<a id="noticias"></a>

## 2. News items about ciphers

They are background, not finds: **none of them prints the enciphered text**. In date order.

### 25 July 1936 · An enciphered telegram, printed already translated

**Ahora**, Madrid, p. 21, and **La Libertad**, Madrid, p. 8  
*News item, not a notice · The enciphered text was not printed*

![Clipping from Ahora: the statement on the money for the revolt](docs/img/guerra_1936-07-25_ahora.png)

![Clipping from La Libertad with the same statement](docs/img/guerra_1936-07-25_libertad.png)

A week after the coup, the Ministry of the Interior broadcast a statement against the banker Juan March, whom it accused of paying for the rising. It claimed to have intercepted «un radio del general Franco al jefe de la Comandancia de Baleares» (a radio message from General Franco to the head of the Balearic command):

> «Preguntad a Palma de Mallorca a la Banca March las señas de Juan March en Biarritz y comunicarlas urgentemente.»
>
> *Ask the Banca March in Palma de Mallorca for Juan March's address in Biarritz and send it urgently.*

It added: «El telegrama va cifrado, y ha sido traducido en Madrid por elementos técnicos afectos hace unos minutos.» (The telegram is in cipher and was translated in Madrid a few minutes ago by loyal technical staff.)

**What can be said.** This is the version of a government at war. As the enciphered text was not printed, we cannot check the translation. It was sent once the war had begun, so it does not prove either that there had been hidden messages in the notices before.

[See *Ahora* at the BNE]({AH}) · [See *La Libertad* at the BNE]({LB})

---

### 12 January 1937 · No repeating an enciphered message in plain language

**La Voz**, Madrid, p. 2  
*Order of the Ministry of War*

![Clipping from La Voz: paragraph 64 of the signals regulations](docs/img/guerra_1937-01-12_voz.png)

The order reminds the military that they may not «repetir íntegro ni en extracto un mensaje cifrado anteriormente expedido o recibido» (repeat, in full or in summary, an enciphered message already sent or received), nor explain it in ordinary language. It makes sense: anyone who has the same message both enciphered and in plain language can work out the key.

[See the page at the BNE]({VZ})

---

### 3 April 1937 · A key over the radio

**La Voz**, Madrid, p. 2  
*News item, not a notice · No clipping, because it names people under arrest*

It reports the arrest in Asturias of a group who wanted to cross by sea to the other zone. According to the police, they planned to talk to their families «mediante una clave» (by means of a key) from the radio station at Grado, held by the rebels. It is one side's version.

[See the page at the BNE]({V2})

---

### 10 October 1937 · Spies and classified notices

**Crónica**, Madrid, p. 4, «La lucha contra los espías» (The fight against spies)  
*Feature, stamped «Visado por la Censura» (passed by the censor)*

![Clipping from Crónica: classified notices as a spies' method](docs/img/guerra_1937-10-10_cronica.png)

> «Otro sistema, clásico también, de transmisión es el de los anuncios por palabras en periódicos de gran tirada y de rápido envío a los países neutrales. Un anuncio de éstos, en el que se pide una habitación de determinadas condiciones, o se ofrece colocación de capitales, o se solicita empleo, puede contener, mediante una clave convenida, informes de espionaje que, al pasar el periódico la frontera, son recogidos y transmitidos rápidamente […]»
>
> *Another method of transmission, also a classic, is that of classified notices in newspapers with a large circulation that quickly reach neutral countries. A notice of this kind, asking for a room of a certain type, offering to invest capital or seeking work, may contain, by means of an agreed key, spies' reports which, once the newspaper crosses the border, are collected and quickly passed on […]*

The feature is mostly about the First World War and cites no Spanish case. It also gives a list of agreed words («Villa», town, meant regiment; «Aldea», village, artillery; «Barco», ship, bridge) and this key made with musical notes:

![Drawing from Crónica: an alphabet in musical notes](docs/img/guerra_1937-10-10_cronica_musica.png)

**Why it matters here.** A notice like that reads like any other. Without knowing what was agreed, no one can tell it apart, either by eye or with a program.

[See the page at the BNE]({CR})

---

### 12 November 1937 · Those who worked with ciphers

**La Noche**, Barcelona, p. 2  
*Republican Army rules on who was exempt from call-up*

![Clipping from La Noche: the Cipher and Key Offices](docs/img/guerra_1937-11-12_noche.png)

There were «Gabinetes de Cifra y Clave» (Cipher and Key Offices). Exemption from call-up covered their «personal técnico en cifrado, descifrado y creación de clave, cuya especialización requiera más de tres meses de aprendizaje» (technical staff in enciphering, deciphering and key-making whose specialty takes more than three months to learn).

[See the page at the BNE]({NO})

<a id="mirado"></a>

## What we have searched

| Newspaper | Years | Issues | With personal messages |
|:---:|:---:|:---:|:---:|
{filas("and")}
| **Total** | | **{total}** | **{con}** |

All were seen on the image; in some, only part of the page of notices. “With personal messages” means that the “Correspondencia” section was seen. In what we saw of 1938 and 1939 that section no longer appears. Of *La Unión* we saw one page of each issue, and none had classified notices. The news items above came from searching for «cifrado», «clave» and similar words.

We also ran 15 of the messages, copied by hand from the page, through a program that tries simple keys. It found none: they are in plain Spanish.

[List of the {total} issues](datos/guerra_ejemplares.csv) (in Spanish).

<a id="periodicos"></a>

## The newspapers

All are from the Republican zone except *La Unión*, which was published in the rebel zone.

| Newspaper | City | Years | Politics |
|:---:|:---:|:---:|:---|
| [*El Liberal*]({LI}) | Madrid | 1879‑1939 | Moderate republican |
| [*La Libertad*]({FL}) | Madrid | 1919‑1939 | Left-wing republican. Juan March controlled it from 1924 to 1934 |
| [*La Voz*]({FV}) | Madrid | 1920‑1939 | Republican, close to Azaña from 1932 |
| [*Crónica*]({FC}) | Madrid | 1929‑1938 | Illustrated magazine, liberal and republican |
| [*Ahora*]({FA}) | Madrid | 1930‑1938 | Not described in its entry, which lists the Juventudes Socialistas Unificadas (Unified Socialist Youth) as a contributor |
| [*La Noche*]({FN}) | Barcelona | 1929‑1937, as digitised | Not described in its entry |
| [*La Unión*]({UN}) | Seville | From 1918; the BNE holds July to December 1936 | Carlist, of the traditionalist right |

Source: the entry for each one at the Biblioteca Nacional de España.

<a id="limites"></a>

## Limits

- **It is a first sample.** {total} issues for almost three years. That no key has turned up does not prove there were none.
- **There is very little from the other zone.** Only four pages of *La Unión*, from October 1936. Almost all of the rebel press can only be consulted on the BNE's own computers.
- **There is little from 1938 and 1939**: {tarde} issues, several of them seen only in part.
- **The news items take sides.** The press was censored and each side told its own version.
- **Not reviewed.** The copies are by a Claude model and have yet to be checked by an expert.
- **Enciphered military messages** will go in a separate chapter.

The clippings are “Imágenes procedentes de los fondos de la Biblioteca Nacional de España”, under CC BY 4.0; they have only been cropped and enlarged. The one from *Ahora* also shows text from other items, because the statement runs from one column to the next.
'''
for t, f in ((ES, "guerra.es.md"), (EN, "guerra.md")):
    faltan = {x for x in re.findall(r"\]\(#([^)]+)\)", t)} - set(re.findall(r'<a id="([^"]+)"', t))
    assert not faltan, faltan
    for i in re.findall(r"\((docs/img/[^)]+)\)", t):
        assert (R / i).exists(), i
    (R / f).write_text(t, encoding="utf-8")
L = r"\((https?://[^)]+|docs/img/[^)]+)\)"            # los dos idiomas llevan los mismos títulos, enlaces y recortes
assert re.findall(r"^#+", ES, re.M) == re.findall(r"^#+", EN, re.M)
assert re.findall(L, ES) == re.findall(L, EN)
print("guerra.es.md y guerra.md escritos:", total, "ejemplares,", con, "con mensajes personales")
