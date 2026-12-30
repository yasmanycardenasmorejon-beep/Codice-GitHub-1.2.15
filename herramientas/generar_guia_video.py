#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera una guia practical para grabar cursos de programacion en Codice."""
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, PageBreak, Preformatted, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    "~/Desktop/Guia-Cursos-Video-Codice.pdf")

AZUL = "#007acc"
TEXTO = "#d4d4d4"


class Doc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, **kw)
        frame = Frame(18 * mm, 18 * mm, A4[0] - 36 * mm, A4[1] - 38 * mm,
                      id="normal")
        self.addPageTemplates([PageTemplate(id="principal", frames=[frame],
                                           onPage=self._encabezado)])

    def _encabezado(self, canv, doc):
        canv.saveState()
        canv.setFillColor(colors.HexColor("#252526"))
        canv.rect(0, A4[1] - 13 * mm, A4[0], 13 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor(TEXTO))
        canv.setFont("Helvetica", 8)
        canv.drawString(18 * mm, A4[1] - 8.5 * mm,
                        "Guia para cursos de programacion en Codice")
        canv.drawRightString(A4[0] - 18 * mm, A4[1] - 8.5 * mm,
                             "Guion, temas y explicaciones")
        canv.setStrokeColor(colors.HexColor("#3c3c3c"))
        canv.line(18 * mm, 15 * mm, A4[0] - 18 * mm, 15 * mm)
        canv.setFillColor(colors.HexColor("#858585"))
        canv.setFont("Helvetica", 8)
        canv.drawString(18 * mm, 10 * mm, "Codice 1.2.15 · material didactico")
        canv.drawRightString(A4[0] - 18 * mm, 10 * mm, "Pagina %d" % doc.page)
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            name = flowable.style.name
            if name in ("H1", "H2"):
                self.notify("TOCEntry", (1 if name == "H1" else 2,
                                        flowable.getPlainText(), self.page))


styles = getSampleStyleSheet()
H1S = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                    fontSize=20, leading=24, textColor=colors.HexColor("#0b5cad"),
                    spaceBefore=6, spaceAfter=10)
H2S = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                    fontSize=14.5, leading=18, textColor=colors.HexColor("#1f4e79"),
                    spaceBefore=10, spaceAfter=5)
H3S = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold",
                    fontSize=11.5, leading=14, textColor=colors.HexColor("#333333"),
                    spaceBefore=7, spaceAfter=3)
BODY = ParagraphStyle("Body", parent=styles["BodyText"], fontName="Helvetica",
                     fontSize=9.3, leading=12.2, alignment=TA_LEFT,
                     spaceAfter=4)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.1, leading=10.4,
                      textColor=colors.HexColor("#444444"))
CODE = ParagraphStyle("Code", parent=BODY, fontName="Courier", fontSize=7.7,
                     leading=9.6, leftIndent=8, rightIndent=8,
                     backColor=colors.HexColor("#f4f4f4"),
                     borderColor=colors.HexColor("#d0d0d0"), borderWidth=0.4,
                     borderPadding=4, spaceBefore=2, spaceAfter=5)
LABEL = ParagraphStyle("Label", parent=BODY, fontName="Helvetica-Bold",
                      fontSize=8.8, textColor=colors.HexColor("#1f4e79"),
                      spaceBefore=3, spaceAfter=1)


def P(texto):
    story.append(Paragraph(escape(texto), BODY))


def SMALL_TEXT(texto):
    story.append(Paragraph(escape(texto), SMALL))


def H1(texto):
    story.append(PageBreak())
    story.append(Paragraph(escape(texto), H1S))


def H2(texto):
    story.append(Paragraph(escape(texto), H2S))


def H3(texto):
    story.append(Paragraph(escape(texto), H3S))


def bullets(items):
    for item in items:
        story.append(Paragraph("• " + escape(item), BODY))


def numbered(items):
    for i, item in enumerate(items, start=1):
        story.append(Paragraph(f"{i}. " + escape(item), BODY))


def codigo(texto, salida=None):
    story.append(Paragraph("Codigo", LABEL))
    story.append(Preformatted(texto.rstrip("\n"), CODE, maxLineLength=95))
    if salida:
        SMALL_TEXT("Salida esperada: " + salida)


def tabla(datos, anchos=None):
    if anchos is None:
        n = len(datos[0]) if datos else 2
        anchos = [(A4[0] - 36 * mm) / max(1, n)] * n
    total = sum(anchos)
    anchos = [w * (A4[0] - 36 * mm) / total for w in anchos]
    filas = []
    for r, fila in enumerate(datos):
        filas.append([Paragraph(escape(str(c)),
                               H3S if r == 0 else BODY) for c in fila])
    t = Table(filas, colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#1f3b63")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEADING", (0, 0), (-1, -1), 9.5),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#a6a6a6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white,
                                              colors.HexColor("#f2f6fa")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t)
    story.append(Spacer(1, 5))


def guion(blocks):
    for etiqueta, texto in blocks:
        story.append(Paragraph(f"<b>{escape(etiqueta)}.</b> " + escape(texto),
                              BODY))


def video(d):
    H1(f"Video {d['n']:02d}. {d['titulo']}")
    tabla([
        ["Duracion", d["duracion"], "Nivel", d["nivel"]],
        ["Objetivo", d["objetivo"], "Material previo", d["material"]],
    ], [100, 250, 100, 250])
    H2("Temas a abordar")
    bullets(d["temas"])
    H2("Guion para decir en voz alta")
    guion(d["guion"])
    if d.get("demos"):
        H2("Demostraciones para la pantalla")
        for titulo, codigo_txt, salida in d["demos"]:
            H3(titulo)
            codigo(codigo_txt, salida)
    H2("Explicacion para el instructor")
    for texto in d["explicacion"]:
        P(texto)
    H2("Que mostrar en pantalla")
    bullets(d["pantalla"])
    H2("Ejercicio del alumno")
    P(d["ejercicio"])
    H2("Errores comunes")
    bullets(d["errores"])
    H2("Cierre y siguiente video")
    P(d["cierre"])


def modulo(num, titulo, descripcion, videos):
    H1(f"Modulo {num}. {titulo}")
    P(descripcion)
    H2("Videos de este modulo")
    tabla([["Video", "Tema", "Duracion", "Nivel"]] +
          [[str(n), titulo, duracion, nivel] for n, titulo, duracion, nivel in videos],
          [70, 340, 100, 140])


story = []

# Portada
story.append(Spacer(1, 35))
story.append(Paragraph("Guia para crear videos de cursos de programacion",
                      ParagraphStyle("Portada", parent=H1S, fontSize=26,
                                     leading=31, textColor=colors.HexColor("#0b5cad"))))
story.append(Paragraph("en Codice", ParagraphStyle("Portada2", parent=H1S,
                                                   fontSize=26, leading=31,
                                                   textColor=colors.HexColor("#0b5cad"))))
story.append(Spacer(1, 12))
story.append(Paragraph("Como planear, grabar, editar y publicar cada video: temas, guion, explicaciones y practica",
                      ParagraphStyle("Sub", parent=BODY, fontSize=14, leading=18,
                                     textColor=colors.HexColor("#333333"))))
story.append(Spacer(1, 20))
story.append(Paragraph("Proyecto Codice 1.2.15 · material didactico en español",
                      ParagraphStyle("Ficha", parent=BODY, fontSize=10.5,
                                     textColor=colors.HexColor("#555555"))))
story.append(Spacer(1, 30))
tabla([
    ["Para quien es", "Profesores, creadores de contenido y estudiantes que quieren explicar Codice por video."],
    ["Que incluye", "Un plan de 16 videos, guiones listos para leer, explicaciones, demos, ejercicios y errores comunes."],
    ["Como usarla", "Elige un modulo, escribe tu guion con la plantilla, graba en segmentos y revisa con la checklist final."],
], [140, 420])
story.append(PageBreak())

story.append(Paragraph("Indice", H1S))
story.append(TableOfContents())
story.append(PageBreak())

H1("Como usar esta guia")
P("Esta guia esta pensada para que puedas grabar un curso de programacion en Codice sin improvisar cada dia. No es un curso de Codice: es una guia de produccion de videos. Te dice que temas abordar, que decir, que demostrar, que ejercicio proponer y que errores evitar.")
P("Cada video sigue la misma estructura: una idea central, una explicacion breve, una demo en Codice, un ejercicio y un cierre. Si grabas sin este esquema, el espectador pierde el hilo y tu edicion se vuelve mas dificil.")
H2("La unidad minimo: una idea por video")
P("Un video debe responder una sola pregunta. Si necesitas dos demos para explicar dos ideas, haz dos videos. Una duracion practica es de 4 a 10 minutos; los temas muy visuales pueden llegar a 12, pero no conviene pasar de 15 sin cortar.")
P("Antes de grabar escribe la pregunta del video en una linea. Si no puedes escribirla, el tema todavia esta ambiguo.")
H2("Plantilla de guion")
tabla([
    ["Bloque", "Duracion", "Que hacer"],
    ["Gancho", "10-20 s", "Muestra el resultado final o el problema."],
    ["Objetivo", "15-30 s", "Di que va a aprender y por que sirve."],
    ["Explicacion", "1-3 min", "Ideas, analogias y errores."],
    ["Demo", "2-5 min", "Escribe y ejecuta codigo real, poco a poco."],
    ["Ejercicio", "30-60 s", "Propone una tarea y su criterio de acierto."],
    ["Cierre", "20-30 s", "Resume y anuncia el siguiente video."],
], [100, 100, 460])
P("Usa frases cortas. Cuando algo se puede mostrar, muestralo; cuando se puede explicar, explicalo. No leas la guion palabra por palabra si te naturalizas: sirve para no perder el orden, no para actuar.")
H2("Errores frecuentes al grabar")
bullets([
    "Grabar un tema demasiado grande y dividirlo mal.",
    "Memorizar un script y perder la logica cuando algo falla.",
    "Mostrar el codigo completo antes de explicar la idea.",
    "No explicar por que se elige una sintaxis o una funcion.",
    "Grabar con ruido de fondo o micfono lejos.",
    "No revisar el audio antes de la grabacion larga.",
    "Saltarse el ejercicio y el cierre.",
    "Publicar sin subtitulos ni revision de errores.",
])

H1("Kit y entorno para grabar Codice")
H2("Lo minimo")
bullets([
    "Una computadora con Codice instalado y la version 1.2.15 o mas reciente.",
    "El IDE CodiceIDE para editar y la terminal `codice` para probar rapido.",
    "Un micfono de mesa o condenser, una pared o pared suave y cero rufo.",
    "Un programa de grabacion de pantalla (OBS Studio es opcional y gratuito).",
    "Un editor de video y, si quieres, subtitulos automaticos revisados a mano.",
])
H2("Codice en la pantalla")
P("Para explicar el lenguaje, la terminal interactiva es muy clara: muestra el prompt, la respuesta y los errores. Para editar un archivo, usa el IDE. No mezcles demasiadas ventanas: cierra lo que no se use y deja visible el codigo, el resultado y, si hace falta, la terminal.")
P("Una configuracion util:")
bullets([
    "Codice en dark theme con fuente grande (18-24 puntos) y zoom al 125-150%.",
    "Ventana de 1920x1080 o mayor; graba a 1920x1080 y 30 fps como base.",
    "Terminal con fondo oscuro y texto claro; contraste alto.",
    "Proyecto de practica separado, con carpetas `src`, `docs` y `out`.",
    "Usa `limpiar` y `reiniciar` para arrancar cada demo desde un estado conocido.",
    "No muestres rutas absolutas con tu nombre ni datos sensibles.",
])
H2("Audio y luz")
P("El audio importa mas que la imagen. Graba cerca del micfono, usa una pared o una cortina para absorber eco, y prueba 10 segundos antes de grabar. Si hay ventilador o ventana, apagalos. La luz frontal mejor que la luz de fondo; si puedes, usa una ventana al frente.")
H2("Grabacion por segmentos")
P("Graba en bloques cortos: intro, explicacion, demo y cierre. Si un error aparece, para, corrige y repite el bloque. No intentes arreglar en vivo lo que se puede editar. Marca con una pausa audible o visual donde cortaras.")
P("Para cada video ten a mano: el guion, el archivo de Codice, la salida esperada y una lista de los 3 puntos que no pueden faltar.")

H1("Flujo de produccion")
H2("1. Planear")
P("Define el publico, el nivel y el resultado del curso. Haz un indice de 16 videos; cada uno con una pregunta, una demo y un ejercicio. Asigna duracion y orden de dependencias: primero lo basico, luego terminal, luego librerias, luego proyectos.")
H2("2. Guionar")
P("Usa la plantilla. Escribe el guion con frases completas, pero marca solo las ideas clave. Incluye el codigo exacto que vas a escribir y la salida esperada. Si el codigo es largo, muestralo por partes.")
H2("3. Preparar la pantalla")
P("Crea un proyecto de demo, abre solo lo necesario, aumenta la fuente y graba una prueba de 30 segundos. Comprueba que se ve el prompt, el codigo y la salida. Cierra notificaciones y apps que ensucian la pantalla.")
H2("4. Grabar")
P("Graba audio y video juntos o por separado. Si grabas por separado, sincroniza con un golpe de mano o un flash. Respira, mira la camara cuando hables y no te disculpes por cada error: corrige y sigue.")
H2("5. Editar")
P("Recorta introducciones largas y errores. Ajusta audio, añade subtitulos, subraya o amplia el codigo cuando sea necesario. Usa zooms breves para señalar lineas; no satures con efectos. Manten un ritmo constante.")
H2("6. Revisar y publicar")
P("Revisa el video completo sin pausas, escuchando el audio. Verifica que el codigo funcione, que las salidas coincidan y que no haya datos privados. Escribe un titulo claro, una descripcion con capitulos y una miniatura legible.")

H1("Como explicar Codice en video")
H2("Muestra, cuenta y conecta")
P("Primero muestra el resultado o el problema; despues explica la idea; despues escribe el codigo; y al final vuelve al resultado. Esta secuencia evita que el espectador espere a ver algo.")
H2("Explica las decisiones")
P("No basta con decir `imprimir`. Di que muestra texto en la pantalla, que `variable` guarda un valor y por que usas un nombre descriptivo. Explica el por que de `si`, `para cada`, `funcion` y `retornar`.")
H2("Usa analogias y ejemplos pequenos")
P("Una variable es como una caja con nombre; una funcion es como una receta con ingredientes y una respuesta; una lista es como una fila de casillas. Usa ejemplos de 2-5 lineas y amplia solo cuando sea necesario.")
H2("Comunica errores")
P("Los errores son material didacticico. Muestra un ejemplo erroneo, lee el mensaje, explica la causa y corrige. Ensena a leer el mensaje, no solo a acertar.")
H2("Haz preguntas y pausa")
P("Despues de una idea, pregunta: que crees que imprime? Deja 2-3 segundos. Esto mejora la comprension y la retencion.")
H2("Resume con precision")
P("Al final, di en dos o tres frases lo que se hizo y una consecuencia practica. Evita resumenes memoristicos; conecta con el ejercicio y el siguiente video.")

H1("Publicacion y metricas")
H2("Titulo y miniatura")
P("El titulo debe decir el resultado, no el tema interno: \"Hola mundo en Codice: variables y primer programa\" funciona mejor que \"Video 2\". La miniatura debe ser legible en movil: texto corto, fondo contrastado y una captura real de Codice.")
H2("Descripcion y capitulos")
P("Incluye que veras, que necesitas, el indice con marcas de tiempo y el enlace al ejercicio. Agrega capitulos para cada bloque; ayuda a que el espectador salte a lo que necesita.")
H2("Accesibilidad")
P("Subtitulos revisados, buen contraste, voz clara y sin texto muy pequeno. Si usas acronymos, explicalos. Ofrece transcripcion cuando sea posible.")
H2("Metricas utiles")
P("Mira retencion en los primeros 30 segundos, abandono por capitulo, preguntas y ejercicios resueltos. No optimices solo por clics: ajusta el guion donde la gente se abandona y refuerza lo que preguntan.")
H2("Plan semanal sugerido")
tabla([
    ["Dia", "Tarea"],
    ["Lunes", "Elegir video y escribir guion."],
    ["Martes", "Preparar proyecto y grabar intro/explicacion."],
    ["Miercoles", "Grabar demo y corregir segmentos."],
    ["Jueves", "Editar, subtitular y revisar."],
    ["Viernes", "Publicar, responder y planear el siguiente."],
], [120, 440])

H1("Checklist final por video")
bullets([
    "Una idea central y una pregunta clara.",
    "Guion con gancho, objetivo, demo, ejercicio y cierre.",
    "Codigo probado y salida esperada verificada.",
    "Audio limpio, luz adecuada y pantalla sin distracciones.",
    "Subtitulos y revision de errores.",
    "Ejercicio concreto y criterio de acierto.",
    "Titulo, descripcion, capitulos y miniatura.",
    "Siguiente video anunciado y enlace necesario.",
])
modulo(1, "Primeros pasos", "Instalacion, primer programa, variables, decisiones, bucles y funciones.", [
    (1, "Que es Codice y como empezar", "6 min", "Principiante"),
    (2, "Hola mundo, variables y tipos", "6 min", "Principiante"),
    (3, "Decisiones y repeticiones", "7 min", "Principiante"),
    (4, "Funciones y retorno", "7 min", "Principiante"),
])

video({
    "n": 1,
    "titulo": "Que es Codice y como empezar",
    "duracion": "6 min",
    "nivel": "Principiante",
    "objetivo": "Entender que Codice es un lenguaje de programacion en espanol y abrir su entorno para el primer programa.",
    "material": "Computadora con Codice 1.2.15 instalado; IDE o terminal.",
    "temas": [
        "Que es Codice y para que sirve.",
        "Diferencia entre IDE, terminal y archivo .codice.",
        "Instalacion o ubicacion del programa.",
        "Primer programa y como ver la salida.",
        "Que hacer cuando aparece un error.",
    ],
    "guion": [
        ("Gancho", "Hoy vamos a abrir Codice y escribir nuestro primer programa. Al final tendras una salida visible y sabras donde investigar cuando algo falle."),
        ("Objetivo", "Esta guia es para quien nunca ha programado o esta empezando. Vamos a ver el lenguaje como una forma de dar instrucciones a la computadora, con palabras del espanol."),
        ("Explicacion", "Codice es un lenguaje de programacion escrito en espanol. No cambia la idea basica: le das instrucciones, la computadora las ejecuta y devuelve una respuesta. El IDE sirve para editar y organizar archivos; la terminal interactiva sirve para probar codigo rapido."),
        ("Demo", "Abre Codice, escribe `imprimir(\"Hola desde Codice\")` y ejecuta. Luego crea un archivo `hola.codice`, escribe la misma linea y ejecuta el archivo. Compara la terminal con el archivo."),
        ("Ejercicio", "Escribe un programa que muestre tu nombre y una frase de presentacion. Ejecutalo en terminal y como archivo."),
        ("Cierre", "Ya tienes un programa. En el proximo video veremos variables y tipos de datos para guardar valores."),
    ],
    "demos": [
        ("Primer programa en terminal", 'codice --ejecutar "imprimir(\\"Hola desde Codice\\")"', "Hola desde Codice"),
        ("Programa en archivo", 'imprimir("Hola desde Codice")', "Hola desde Codice"),
    ],
    "explicacion": [
        "Codice no es solo una sintaxis bonita: su objetivo es que la programacion sea mas accesible. El espanol reduce la barrera inicial, pero las ideas (variables, condiciones, bucles, funciones) siguen siendo las mismas.",
        "El IDE y la terminal no compiten: el IDE ayuda a editar y navegar; la terminal permite probar una linea o ejecutar un archivo. Para un principiante, la terminal es mas rapida para experimentos.",
        "Si el programa no arranca, revisa la ruta del archivo, la sintaxis y la version. Si hay un error, lee la primera linea que mencione el problema y corrige lo mas simple primero.",
    ],
    "pantalla": [
        "Ventana de Codice con el prompt visible.",
        "El codigo en una sola linea y la salida debajo.",
        "La terminal con el comando y el archivo, si usas ambos.",
        "Un cartel pequeno con la version de Codice.",
    ],
    "ejercicio": "Crea `presentacion.codice` que muestre tu nombre, un curso y una meta. Ejecutalo y compara con la version de terminal.",
    "errores": [
        "Confundir la terminal con el archivo abierto en el IDE.",
        "Faltar comillas o parentesis en `imprimir`.",
        "Ejecutar el archivo desde una carpeta distinta de la esperada.",
    ],
    "cierre": "Ya no necesitas memorizar todo para empezar. En el proximo video guardaremos valores en variables y veremos los tipos basicos.",
})

video({
    "n": 2,
    "titulo": "Hola mundo, variables y tipos",
    "duracion": "6 min",
    "nivel": "Principiante",
    "objetivo": "Usar `imprimir`, variables y tipos basicos para almacenar y mostrar informacion.",
    "material": "Codice abierto; un archivo `hola.codice`.",
    "temas": [
        "`imprimir` y texto.",
        "`variable` y nombres.",
        "Texto, numero y verdadero/falso.",
        "Operaciones basicas y conversiones.",
        "Concatenacion y comillas.",
    ],
    "guion": [
        ("Gancho", "Hasta ahora hemos mostrado texto. Ahora vamos a guardar datos en variables para reutilizarlos y combinarlos."),
        ("Objetivo", "Al final podras crear variables de texto, numero y logica, y mostrar un mensaje que use esos valores."),
        ("Explicacion", "Una variable es un nombre que apunta a un valor. `variable nombre = \"Ana\"` crea una etiqueta para el texto. Los numeros se escriben sin comillas; `verdadero` y `falso` son valores logicos. No mezcles comillas y numeros sin pensar en el tipo."),
        ("Demo", "Crea `variable nombre = \"Ana\"`, `variable edad = 25`, `variable activo = verdadero` e imprime cada uno. Luego muestra una frase usando `nombre` y `edad`."),
        ("Ejercicio", "Crea tres variables: ciudad, anio y estudioso. Imprime una frase con las tres y calcula una suma simple."),
        ("Cierre", "Con variables ya no repetimos todo. Proxima vez: decisiones y repeticiones."),
    ],
    "demos": [
        ("Variables basicas", 'variable nombre = "Ana"\nvariable edad = 25\nvariable activo = verdadero\nimprimir(nombre)\nimprimir(edad)\nimprimir(activo)', "Ana\n25\nverdadero"),
        ("Frase con variables", 'variable ciudad = "Bogota"\nvariable anio = 2026\nimprimir("Vivo en " + ciudad + " en " + anio)', "Vivo en Bogota en 2026"),
    ],
    "explicacion": [
        "El nombre de la variable debe ser descriptivo. `edad_total` se entiende mejor que `x`. Evita nombres vacios o que empiecen con digitos; sigue la convencion del lenguaje y del equipo.",
        "Los tipos importan cuando combinamos texto y numeros. En Codice, el texto va entre comillas; un numero se usa en calculos. Si necesitas convertir, usa la funcion de conversion adecuada y valida el dato.",
        "Los errores comunes son comillas desbalanceadas, comas de mas o nombres repetidos. Si la salida no es la esperada, imprime cada variable por separado para aislar el problema.",
    ],
    "pantalla": [
        "Un bloque de codigo con 3-4 variables.",
        "La salida por linea, bien legible.",
        "Un zoom breve sobre la creacion de la variable.",
        "Un recordatorio de que el texto lleva comillas.",
    ],
    "ejercicio": "Crea `perfil.codice` con nombre, ciudad, anio y un calculo de edad futura. Imprime dos lineas: una de presentacion y otra del calculo.",
    "errores": [
        "Usar comillas alrededor de un numero que quieres calcular.",
        "Olvidar el signo de igual o el `variable`.",
        "Combinar texto y numero sin una conversion o concatenacion clara.",
    ],
    "cierre": "Ya tienes datos guardados. El siguiente video trata de tomar decisiones con `si` y repetir tareas con bucles.",
})

video({
    "n": 3,
    "titulo": "Decisiones y repeticiones",
    "duracion": "7 min",
    "nivel": "Principiante",
    "objetivo": "Usar `si`, `sino`, `sino si`, `para cada` y `mientras` para tomar caminos y repetir tareas.",
    "material": "Codice y un archivo `condiciones.codice`.",
    "temas": [
        "Condiciones basicas.",
        "`si`, `sino` y `sino si`.",
        "Bucles `para cada` y `mientras`.",
        "Indentacion/logica de bloques.",
        "Bucles infinitos y como cortarlos.",
    ],
    "guion": [
        ("Gancho", "Una computadora no decide por si sola. Nosotros escribimos condiciones y reglas; aqui veremos como Codice toma caminos y repite tareas."),
        ("Objetivo", "Que puedas escribir un programa que muestre un mensaje segun una condicion y recorra una lista o un rango."),
        ("Explicacion", "`si` evalua una condicion; si es verdadera ejecuta su bloque; `sino` cubre el caso contrario. `sino si` permite probar varias condiciones. `para cada` recorre elementos; `mientras` repite mientras una condicion sea verdadera. El bloque se cierra con `fin`."),
        ("Demo", "Crea `variable nota = 75` y muestra si aprueba o no. Luego recorre una lista de nombres con `para cada` e imprime cada uno. Finalmente cuenta de 1 a 5 con `mientras`."),
        ("Ejercicio", "Crea un programa que clasifique una nota como baja, media o alta, y luego imprima los nombres de una lista que empiecen con una letra."),
        ("Cierre", "Con decisiones y bucles ya hay logica. Proxima vez: funciones para reutilizar codigo."),
    ],
    "demos": [
        ("Condicion", 'variable nota = 75\nsi nota >= 60 entonces\n    imprimir("Aprobado")\nsino\n    imprimir("Reprobado")\nfin', "Aprobado"),
        ("Recorrer lista", 'variable nombres = ["Ana", "Luis", "Ema"]\npara cada nombre en nombres\n    imprimir(nombre)\nfin', "Ana\nLuis\nEma"),
        ("Contar con mientras", 'variable i = 1\nmientras i <= 5\n    imprimir(i)\n    i = i + 1\nfin', "1\n2\n3\n4\n5"),
    ],
    "explicacion": [
        "Una condicion debe evaluar a verdadero o falso. Evita comparaciones confusas como `=` para igual si el lenguaje usa `==`; usa la sintaxis oficial de Codice y prueba.",
        "En `para cada`, la variable del bucle toma cada valor de la coleccion. No la cambies dentro del bucle si no quieres alterar el recorrido. En `mientras`, asegura que la condicion cambie; si no, el programa no termina.",
        "El cierre `fin` es obligatorio para cerrar bloques. Si hay un error de sintaxis, revisa que cada `si` tenga su `fin` y que los bloques esten bien ordenados.",
    ],
    "pantalla": [
        "El codigo completo del ejemplo, con el bloque visible.",
        "La salida de la condicion y del bucle.",
        "Un zoom en la linea de la condicion.",
        "Una nota sobre el `fin` que cierra el bloque.",
    ],
    "ejercicio": "Crea `clasificacion.codice` con una lista de notas y clasifica cada una. Imprime al final cuantas aprobaron.",
    "errores": [
        "Olvidar el `fin` de un `si` o bucle.",
        "Usar una variable antes de crearla.",
        "Hacer un `mientras` que nunca cambia su condicion.",
    ],
    "cierre": "Ya puedes tomar caminos y repetir tareas. El siguiente video crea funciones para no repetir codigo.",
})

video({
    "n": 4,
    "titulo": "Funciones y retorno",
    "duracion": "7 min",
    "nivel": "Principiante",
    "objetivo": "Definir funciones con parametros y devolver resultados para reutilizar logica.",
    "material": "Codice y un archivo `funciones.codice`.",
    "temas": [
        "`funcion`, parametros y cuerpo.",
        "`retornar` y `fin`.",
        "Llamar una funcion.",
        "Parametros por defecto y ambito basico.",
        "Por que funciones reducen errores.",
    ],
    "guion": [
        ("Gancho", "Si escribes la misma logica varias veces, hay un riesgo de equivocarte. Las funciones nos permiten escribir una vez y reutilizar."),
        ("Objetivo", "Que puedas crear una funcion que reciba datos, haga una tarea y devuelva un resultado."),
        ("Explicacion", "`funcion nombre(parametros)` abre un bloque; `retornar` envia un valor al llamador; `fin` cierra la funcion. La funcion no ejecuta nada hasta que la llamas. Los parametros son las entradas; el retorno es la salida."),
        ("Demo", "Crea `funcion saludar(nombre)` que imprima un mensaje y `funcion suma(a, b)` que retorne `a + b`. Llama `saludar(\"Ana\")` y muestra `suma(2, 3)`."),
        ("Ejercicio", "Crea `funcion promedio(a, b, c)` que retorne la media y imprime el resultado con dos decimales si es posible."),
        ("Cierre", "Con funciones tu codigo se organiza. Proxima vista: la terminal y sus comandos."),
    ],
    "demos": [
        ("Funcion con retorno", 'funcion suma(a, b)\n    retornar a + b\nfin\nimprimir(suma(2, 3))', "5"),
        ("Funcion con texto", 'funcion saludar(nombre)\n    imprimir("Hola, " + nombre)\nfin\nsaludar("Ana")', "Hola, Ana"),
    ],
    "explicacion": [
        "Una funcion bien nomeada dice que hace. `calcular_importe` se entiende mejor que `proceso1`. Si una funcion hace demasiadas cosas, dividila.",
        "El retorno no es lo mismo que imprimir: `retornar` entrega un valor para usar; `imprimir` muestra en pantalla. Una funcion puede retornar un valor y el llamador decidir que hacer con el.",
        "Revisa los parametros: si falta uno, puede haber un error o un comportamiento inesperado. Prueba casos normales y limites (cero, negativos, texto vacio).",
    ],
    "pantalla": [
        "La definicion de la funcion y su llamada separadas.",
        "La salida del retorno.",
        "Un zoom en la palabra `retornar`.",
        "Una nota sobre la diferencia entre imprimir y retornar.",
    ],
    "ejercicio": "Crea `operaciones.codice` con `funcion multiplicar(a, b)` y `funcion es_mayor(a, b)`. Imprime resultados de tres llamadas.",
    "errores": [
        "Olvidar `fin` al cerrar la funcion.",
        "Esperar que `retornar` imprima automaticamente.",
        "Llamar a una funcion antes de definirla.",
    ],
    "cierre": "Ya tienes bloques reutilizables. A continuacion entramos a la terminal y a sus comandos.",
})
modulo(2, "Terminal y comandos", "La terminal de Codice, sus comandos, la referencia de Bash y los archivos.", [
    (5, "La terminal de Codice y ayuda", "6 min", "Principiante"),
    (6, "Comandos de la terminal", "7 min", "Principiante"),
    (7, "Los 62 comandos de Bash y 82 en espanol", "8 min", "Intermedio"),
    (8, "Archivos y rutas en Codice", "7 min", "Principiante"),
])

video({
    "n": 5,
    "titulo": "La terminal de Codice y ayuda",
    "duracion": "6 min",
    "nivel": "Principiante",
    "objetivo": "Usar la terminal interactiva, interpretar `ayuda` y `ayuda bash` y salir o reiniciar con seguridad.",
    "material": "Terminal `codice`; proyecto de practica.",
    "temas": [
        "Prompt `codice>` y codigo directo.",
        "`ayuda` y `ayuda bash`.",
        "Los 82 nombres de shell en espanol.",
        "`reiniciar`, `limpiar` y `salir`.",
        "Errores comunes de sesion.",
    ],
    "guion": [
        ("Gancho", "La terminal de Codice es tu laboratorio: puedes probar una linea sin crear un archivo y ver la respuesta al instante."),
        ("Objetivo", "Que sepas abrir la terminal, pedir ayuda, ejecutar codigo directo y salir sin perder el orden de tu trabajo."),
        ("Explicacion", "El prompt `codice>` indica que espera una instruccion. `ayuda` muestra los comandos de la terminal; `ayuda bash` muestra la referencia de comandos y temas de shell, ahora en espanol. `reiniciar` limpia la memoria del REPL, `limpiar` borra la pantalla y `salir` cierra la sesion."),
        ("Demo", "Abre la terminal, escribe `ayuda`, luego `ayuda bash`. Muestra que la lista incluye los 82 nombres y los 20 comandos utiles. Prueba `reiniciar`, `limpiar` y `salir`."),
        ("Ejercicio", "Abre la terminal, escribe `ayuda`, busca un comando y ejecutalo. Cierra con `salir` y vuelve a abrir."),
        ("Cierre", "La terminal es un punto de partida. Proxima vista: los comandos concretos de archivos y directorios."),
    ],
    "demos": [
        ("Ayuda general", "ayuda", "Comandos de la terminal de Codice"),
        ("Ayuda de shell", "ayuda bash", "82 entradas en espanol (62 originales mas 20 utiles)"),
    ],
    "explicacion": [
        "`ayuda` no es el mismo que `ayuda bash`. La primera describe los comandos de la terminal de Codice; la segunda muestra la referencia de shell y los nombres en espanol. No las confundas.",
        "Los comandos internos de Bash se documentan, pero Codice no los emula como un shell completo. Para ejecutar equivalentes, usa la libreria `comandos` y `ejecutar_bash`; para un shell real, usa la terminal del sistema.",
        "Si la terminal se comporta raro, `reiniciar` limpia el estado del REPL; `limpiar` solo afecta la pantalla. No uses `salir` si aun tienes trabajo sin guardar.",
    ],
    "pantalla": [
        "El prompt y la escritura de `ayuda`.",
        "La lista general y luego la lista de shell.",
        "Un zoom en el numero de entradas.",
        "La salida de `reiniciar` y `limpiar`.",
    ],
    "ejercicio": "Abre la terminal, ejecuta `ayuda`, `ayuda bash`, `limpiar` y `salir`. Anota dos comandos que usarias en un proyecto.",
    "errores": [
        "Esperar que `ayuda` muestre todos los comandos de Bash.",
        "Usar `reiniciar` para guardar trabajo.",
        "Cerrar la sesion sin revisar el archivo de salida.",
    ],
    "cierre": "Ya conoces la terminal y su ayuda. El siguiente video usa comandos para moverte por archivos y carpetas.",
})

video({
    "n": 6,
    "titulo": "Comandos de la terminal",
    "duracion": "7 min",
    "nivel": "Principiante",
    "objetivo": "Usar `ruta`, `cambiar`, `listar`, `buscar`, `ver`, `copiar`, `mover`, `crear_carpeta`, `eliminar`, `limpiar` y `reiniciar` con criterio.",
    "material": "Carpeta de practica con archivos y subcarpetas.",
    "temas": [
        "Directorio actual y cambio de carpeta.",
        "Listar y buscar por nombre.",
        "Ver contenido.",
        "Copiar, mover y crear/eliminar.",
        "Seguridad y respaldos.",
    ],
    "guion": [
        ("Gancho", "Los comandos de la terminal permiten moverte por archivos y hacer tareas sin salir de Codice. Pero cada comando que elimina o mueve merece atencion."),
        ("Objetivo", "Que puedas explorar una carpeta, encontrar archivos, ver su contenido y hacer copias o movimientos con precaucion."),
        ("Explicacion", "`ruta` muestra donde estoy; `cambiar` me lleva a otra carpeta; `listar` enumera; `buscar` localiza por nombre; `ver` muestra contenido. `copiar` y `mover` operan sobre rutas; `crear_carpeta` crea rutas; `eliminar` borra. Antes de borrar, verifica la ruta y guarda lo importante."),
        ("Demo", "Crea `practica/docs` y `practica/back`. Coloca un archivo en `docs`, lista, busca `*.txt`, ver el archivo, copialo a `back`, mueve otro y crea una carpeta. No elimines todavia; al final muestra la estructura."),
        ("Ejercicio", "Crea una carpeta `prueba`, tres archivos y una subcarpeta. Lista, busca, copia un archivo y elimina uno que hayas creado solo para practicar."),
        ("Cierre", "Los comandos basicos ya sirven para explorar. Proxima vista: la referencia de Bash y los comandos en espanol."),
    ],
    "demos": [
        ("Explorar", 'ruta\nlistar(".")\nbuscar("*.codice", ".")', "Ruta, lista y resultados"),
        ("Copiar y mover", 'copiar("a.txt", "back/a.txt")\nmover("b.txt", "back/b.txt")', "Operaciones completadas"),
    ],
    "explicacion": [
        "Las rutas relativas dependen del directorio actual. Usa `ruta` para confirmar. En proyectos, evita rutas absolutas con nombres personales.",
        "`eliminar` es destructivo. Antes de ejecutar, verifica que la ruta sea la correcta y considera mover a una carpeta de respaldo en lugar de borrar. `copiar` no debe sobrescribir sin que lo esperes.",
        "Si un comando devuelve un error, lee si dice que no existe, que no hay permiso o que la ruta esta mal. No repitas de fiado; corrige la causa.",
    ],
    "pantalla": [
        "La estructura de carpetas antes y despues.",
        "La salida de `listar` y `buscar`.",
        "Un zoom en la ruta de destino.",
        "Un aviso visual de que no se elimina nada importante.",
    ],
    "ejercicio": "Crea `practica2` con archivos y una subcarpeta. Usa `listar`, `buscar`, `copiar` y `crear_carpeta`; elimina solo un archivo de prueba.",
    "errores": [
        "Borrar una carpeta con archivos importantes.",
        "Copiar a una ruta que no existe sin crearla.",
        "Confundir `mover` con `copiar`.",
    ],
    "cierre": "Ya puedes explorar y manipular archivos con criterio. Proxima vista: la referencia de Bash y los comandos que no estan en la terminal.",
})

video({
    "n": 7,
    "titulo": "Los 62 comandos de Bash y 82 en espanol",
    "duracion": "8 min",
    "nivel": "Intermedio",
    "objetivo": "Entender `comandos_bash`, `comandos_espanol`, `comando_nativo` y `ejecutar_bash`, y sus limites.",
    "material": "Codice con la libreria `comandos`; terminal.",
    "temas": [
        "Por que existe la referencia de Bash.",
        "62 comandos originales y 20 extras.",
        "Nombres en espanol y equivalentes nativos.",
        "`ejecutar_bash` y su diccionario de resultado.",
        "Limites: sintaxis, internos y plataforma.",
    ],
    "guion": [
        ("Gancho", "Bash tiene muchos comandos internos. Codice no reemplaza un shell completo, pero puede documentarlos y usar equivalentes del sistema para los comunes."),
        ("Objetivo", "Que sepas diferenciar la lista de referencia de la ejecucion real y como usar `ejecutar_bash` sin esperar magia."),
        ("Explicacion", "`comandos_bash()` devuelve 62 nombres originales; `comandos_espanol()` devuelve 82 nombres, incluidos 20 utiles como `dormir`, `tocar`, `contar`, `buscar_texto`, `ubicar`, `enviar_ping` y `descargar_url`. `comando_nativo` busca el equivalente en Windows, Linux o macOS; `ejecutar_bash` lo ejecuta y devuelve un diccionario con codigo, salida y error."),
        ("Demo", "Ejecuta `len(comandos_bash())` y `len(comandos_espanol())`; luego `ejecutar_bash(\"echo\", [\"hola\"])` e imprime `r[\"salida\"]`. Prueba un comando sin equivalente para ver el mensaje."),
        ("Ejercicio", "Lista los 82 nombres, cuenta cuantos son utiles y ejecuta un equivalente seguro como `echo`."),
        ("Cierre", "La referencia es un mapa, no un shell. Proxima vista: archivos y rutas con las librerias."),
    ],
    "demos": [
        ("Conteo", 'importar "comandos" as cmd\nimprimir(len(cmd.comandos_bash()))\nimprimir(len(cmd.comandos_espanol()))', "62\n82"),
        ("Ejecutar equivalente", 'importar "comandos" as cmd\nvariable r = cmd.ejecutar_bash("echo", ["hola"])\nimprimir(r["codigo"])\nimprimir(r["salida"])', "0\nhola"),
    ],
    "explicacion": [
        "Los comandos internos de Bash como `bind`, `coproc`, `trap` o control de tareas son especificos del shell. Codice no los emula; se documentan para referencia. Los comunes tienen equivalentes nativos.",
        "`ejecutar_bash` concatena argumentos con espacios. Si un argumento contiene espacios o comillas, citalo o evita ese caso. El resultado es un diccionario; revisa `codigo` y `error`, no solo `salida`.",
        "En Windows, Linux y macOS las rutas y comandos no son identicos. La tabla de equivalencias intenta ayudar, pero no todo existe en todas las plataformas. Prueba en tu sistema.",
    ],
    "pantalla": [
        "Los resultados de `len(...)`.",
        "El codigo de `ejecutar_bash` y la salida.",
        "Un ejemplo de comando no mapeado.",
        "Una nota sobre plataformas.",
    ],
    "ejercicio": "Crea `bash_espanol.codice` que imprima la lista de `comandos_espanol()`, cuente los extras y ejecute `echo` con un argumento.",
    "errores": [
        "Esperar que `ejecutar_bash` ejecute todo lo que dice Bash.",
        "No revisar `codigo` o `error`.",
        "Pasar argumentos con espacios sin citar.",
    ],
    "cierre": "Ya tienes un mapa de comandos y sus limites. Proxima vista: archivos y rutas con las librerias de Codice.",
})

video({
    "n": 8,
    "titulo": "Archivos y rutas en Codice",
    "duracion": "7 min",
    "nivel": "Principiante",
    "objetivo": "Leer, escribir, anexar y listar archivos con `archivos`, y manejar rutas con `rutas`.",
    "material": "Carpeta de practica; Codice.",
    "temas": [
        "Escribir y leer texto.",
        "Anexar y leer lineas.",
        "Existencia, creacion y eliminacion.",
        "Rutas, nombres y extensiones.",
        "Errores de ruta y codificacion.",
    ],
    "guion": [
        ("Gancho", "Un programa que no guarda datos se olvida al cerrarse. Los archivos son el minimo para tener memoria."),
        ("Objetivo", "Que puedas crear, leer, anexar y listar archivos, y construir rutas sin confundirte."),
        ("Explicacion", "`archivos.escribir` sobrescribe; `archivos.anexar` agrega; `archivos.leer` devuelve texto; `leer_lineas` devuelve lineas. `rutas` ayuda a combinar, separar y obtener nombre/extension. Antes de escribir, decide si quieres sobrescribir."),
        ("Demo", "Crea `datos.txt` con dos lineas, leelo, anexa una tercera, leelo de nuevo y lista los archivos de la carpeta. Usa `rutas` para mostrar la extension."),
        ("Ejercicio", "Crea `log.txt` con tres entradas, leelas y guarda un resumen en `resumen.txt`."),
        ("Cierre", "Ya tienes persistencia basica. Proxima vista: listas, texto y calculos."),
    ],
    "demos": [
        ("Crear y leer", 'importar "archivos" as ar\nar.escribir("datos.txt", "linea 1")\nar.anexar("datos.txt", "linea 2")\nimprimir(ar.leer("datos.txt"))', "linea 1\nlinea 2"),
        ("Rutas y extension", 'importar "rutas" as r\nimprimir(r.nombre("datos.txt"))\nimprimir(r.extension("datos.txt"))', "datos.txt\ntxt"),
    ],
    "explicacion": [
        "Un archivo es una secuencia de bytes; un archivo de texto se lee como texto. Usa codificacion consistente y evita mezclar formatos sin saberlo.",
        "`escribir` sobrescribe; `anexar` agrega al final. Si el programa falla a mitad, el archivo puede quedar incompleto. Para datos importantes, escribe a un temporal y reemplaza.",
        "Las rutas relativas dependen del directorio de trabajo. Usa `ruta` o construye rutas con la biblioteca adecuada; no mixes separadores manuales.",
    ],
    "pantalla": [
        "El codigo de escritura/anexo.",
        "El contenido del archivo antes y despues.",
        "Una lista de archivos de la carpeta.",
        "Un zoom en la extension del nombre.",
    ],
    "ejercicio": "Crea `notas.txt` con tres notas, leelas y escribe `cantidad.txt` con el numero de lineas.",
    "errores": [
        "Sobrescribir un archivo sin querer.",
        "Anexar sin comprobar que el archivo existe.",
        "Usar rutas relativas desde otra carpeta.",
    ],
    "cierre": "Con archivos ya puedes conservar informacion. Proxima vista: las librerias de listas, texto y calculos.",
})
modulo(3, "Librerias y datos", "Listas, texto y calculos; bases de datos; formatos y redes; reportes, graficos e imagenes.", [
    (9, "Listas, texto y calculos", "8 min", "Principiante"),
    (10, "SQLite: base de datos", "9 min", "Intermedio"),
    (11, "JSON, CSV y HTTP", "9 min", "Intermedio"),
    (12, "PDF, graficos e imagenes", "8 min", "Intermedio"),
])

video({
    "n": 9,
    "titulo": "Listas, texto y calculos",
    "duracion": "8 min",
    "nivel": "Principiante",
    "objetivo": "Usar `listas`, `textos` y `calculos` para procesar datos y obtener resultados.",
    "material": "Codice con las librerias `listas`, `textos` y `calculos`.",
    "temas": [
        "Crear, recorrer y modificar listas.",
        "Texto: titulos, repetir, dividir y alinear.",
        "Estadisticas basicas y regresion.",
        "Errores con listas vacias o de longitudes distintas.",
        "Cuando conviene una funcion propia.",
    ],
    "guion": [
        ("Gancho", "Las listas y las calculos son donde aparece la informacion real: notas, precios, nombres o respuestas."),
        ("Objetivo", "Que puedas crear listas, recorrerlas, transformar texto y calcular estadisticas basicas sin perder el orden."),
        ("Explicacion", "`listas` ayuda a crear y manipular colecciones; `textos` ofrece funciones para titulos, repeticion, division y alineacion; `calculos` incluye media, mediana, desviacion y regresion. Los datos numericos deben ser numeros, no texto; las listas vacias pueden dar resultados ambiguos."),
        ("Demo", "Crea una lista de notas, calcula media y desviacion, crea un titulo centrado y repite una linea separadora. Muestra la salida."),
        ("Ejercicio", "Crea una lista de cinco precios, calcula total y promedio, y imprime un resumen con un titulo."),
        ("Cierre", "Ya procesas datos. Proxima vista: una base de datos para conservarlos."),
    ],
    "demos": [
        ("Lista y estadistica", 'importar "listas" as l\nimportar "calculos" as c\nvariable notas = [70, 80, 90]\nimprimir(c.media(notas))\nimprimir(c.desviacion(notas))', "80.0\n10.0"),
        ("Texto", 'importar "textos" as t\nimprimir(t.titulo("Resumen"))\nimprimir(t.centrar("Hola", 20))', "titulo\ntexto centrado"),
    ],
    "explicacion": [
        "Una lista mantiene un orden; si necesitas buscar o contar, usa las funciones adecuadas. No modifiques la lista mientras la recorres si no sabes el efecto.",
        "`calculos` espera datos numericos. Una lista con texto o vacia puede fallar o devolver algo inesperado; valida antes. La desviacion no es la misma que la varianza.",
        "Para texto, revisa si la funcion devuelve un nuevo texto o lo modifica. Casi siempre devuelve un nuevo valor; no esperes efectos secundarios.",
    ],
    "pantalla": [
        "La lista y el calculo en pantalla.",
        "La salida numericamente legible.",
        "Un zoom en la creacion de la lista.",
        "Una nota sobre listas vacias.",
    ],
    "ejercicio": "Crea `analisis.codice` con una lista de edades, calcula media y maximo, e imprime un titulo centrado.",
    "errores": [
        "Enviar listas vacias a calculos.",
        "Mezclar texto y numeros en una lista numerica.",
        "Confundir desviacion con varianza.",
    ],
    "cierre": "Con listas y calculos ya hay analisis. Proxima vista: guardarlos en una base de datos.",
})

video({
    "n": 10,
    "titulo": "SQLite: base de datos",
    "duracion": "9 min",
    "nivel": "Intermedio",
    "objetivo": "Crear tablas, insertar, consultar, actualizar, eliminar y cerrar una base SQLite.",
    "material": "Codice con `base_de_datos`; SQLite embebido.",
    "temas": [
        "Conexion y base en memoria o archivo.",
        "Crear tabla con tipos.",
        "Insertar y consultar.",
        "Actualizar y eliminar.",
        "Transacciones, errores y buenas practicas.",
    ],
    "guion": [
        ("Gancho", "Una lista se pierde cuando cierra el programa; una base de datos conserva los datos."),
        ("Objetivo", "Que puedas crear una tabla, insertar registros, consultarlos y modificarlos sin perder la conexion."),
        ("Explicacion", "`conectar(ruta)` abre un archivo; `en_memoria()` usa una base temporal. `crear_tabla` define columnas y tipos; `insertar` agrega; `consultar` devuelve resultados; `ejecutar_sql` sirve para cambios. Cierra la conexion cuando termines."),
        ("Demo", "Crea una tabla `personas`, inserta dos registros, consulta todos, actualiza uno, elimina uno y muestra el resultado final."),
        ("Ejercicio", "Crea una tabla `productos` con id, nombre y precio; inserta tres, lista los que cuiden mas de 100 y actualiza uno."),
        ("Cierre", "Ya tienes persistencia con SQL. Proxima vista: JSON, CSV y HTTP."),
    ],
    "demos": [
        ("Tabla y consulta", 'importar "base_de_datos" as bd\nvariable conn = bd.en_memoria()\nbd.crear_tabla(conn, "personas", {"id": "INTEGER PRIMARY KEY", "nombre": "TEXT"})\nbd.insertar(conn, "personas", {"nombre": "Ana"})\nimprimir(bd.consultar(conn, "SELECT * FROM personas"))', "[{'id': 1, 'nombre': 'Ana'}]"),
        ("Actualizar", 'bd.ejecutar_sql(conn, "UPDATE personas SET nombre = \\"Ana Maria\\" WHERE id = 1")\nimprimir(bd.consultar(conn, "SELECT nombre FROM personas"))', "['Ana Maria']"),
    ],
    "explicacion": [
        "SQL usa comillas simples para textos y comillas dobles para identificadores en muchos casos; sigue la documentacion de la libreria y la sintaxis SQLite. No construyas SQL con texto de usuario sin parametros.",
        "`consultar` devuelve una lista de diccionarios; revisa las claves. Si no hay resultados, la lista puede estar vacia. `ejecutar_sql` devuelve un resultado o codigo; no lo confundas con una consulta.",
        "Cierra la conexion y usa `intentar`/`atrapar` para errores. Para bases importantes, haz respaldos y evita cambios directos sin registro.",
    ],
    "pantalla": [
        "La creacion de la tabla y la insercion.",
        "La lista de resultados.",
        "Un zoom en la consulta SQL.",
        "Un aviso sobre cerrar la conexion.",
    ],
    "ejercicio": "Crea `agenda.codice` con tabla `contactos`; agrega dos, busca por nombre y elimina uno.",
    "errores": [
        "Consultar una tabla antes de crearla.",
        "Construir SQL con texto usuario sin parametros.",
        "No cerrar la conexion.",
    ],
    "cierre": "Ya conservas datos con SQL. Proxima vista: formatos de intercambio y peticiones HTTP.",
})

video({
    "n": 11,
    "titulo": "JSON, CSV y HTTP",
    "duracion": "9 min",
    "nivel": "Intermedio",
    "objetivo": "Leer/escribir JSON y CSV y hacer una peticion HTTP basica con `datos_json`, `datos_csv`, `http` y `red`.",
    "material": "Codice con las librerias de datos y red; internet.",
    "temas": [
        "JSON: objetos, listas y archivos.",
        "CSV: separadores y encabezados.",
        "HTTP: metodo, URL, cabeceras y respuesta.",
        "Errores de red y codigos.",
        "Validar antes de procesar.",
    ],
    "guion": [
        ("Gancho", "Los programas intercambian datos con archivos y con otros programas. JSON y CSV son formatos comunes; HTTP permite pedir servicios."),
        ("Objetivo", "Que puedas leer/escribir JSON y CSV y hacer una peticion simple, revisando el resultado y los errores."),
        ("Explicacion", "`datos_json` convierte entre texto/diccionarios y archivos; `datos_csv` maneja tablas con separadores; `http` ejecuta peticiones y `red` ayuda con utilidades de red. Una respuesta puede tener codigo de error; no todo 200 significa datos validos."),
        ("Demo", "Escribe un JSON con un nombre y una lista, lo lees, imprime un campo; escribe un CSV con dos filas y lo lee; luego haz una peticion HTTP a una URL segura y muestra el codigo/salida."),
        ("Ejercicio", "Crea `datos.json` con tres usuarios, lee la lista y imprime los nombres; guarda el mismo dato en CSV."),
        ("Cierre", "Ya trabajas con datos y red. Proxima vista: reportes, graficos e imagenes."),
    ],
    "demos": [
        ("JSON", 'importar "datos_json" as j\nvariable dato = {"nombre": "Ana", "edad": 25}\nimprimir(j.guardar(dato))\nimprimir(j.leer("datos.json")["nombre"])', "JSON y nombre"),
        ("CSV", 'importar "datos_csv" as csv\ncsv.guardar("datos.csv", [["nombre", "edad"], ["Ana", 25]])\nimprimir(csv.leer("datos.csv"))', "tabla CSV"),
    ],
    "explicacion": [
        "JSON es texto estructurado; CSV es texto con separador. Los csv pueden perder tipos (todo suele ser texto), conviértelos antes de calcular.",
        "HTTP depende de la red, la URL y el servidor. Usa HTTPS cuando sea posible; revisa codigo de estado y tiempo. No exposiciones claves o datos sensibles en la demo.",
        "Valida la respuesta antes de procesar: si el formato no es el esperado, el programa puede fallar. Usa `intentar`/`atrapar` y mensajes claros.",
    ],
    "pantalla": [
        "El JSON/CSV creado y leido.",
        "La peticion HTTP y el codigo de respuesta.",
        "Un manejo de error.",
        "Una nota de privacidad/red.",
    ],
    "ejercicio": "Crea `ventas.csv` con tres ventanas, leelas y suma los totales; guarda el resultado en JSON.",
    "errores": [
        "Asumir que un CSV tiene tipos numericos automaticamente.",
        "Usar una URL sin HTTPS o sin permisos.",
        "No revisar el codigo de respuesta.",
    ],
    "cierre": "Ya intercambias datos con archivos y red. Proxima vista: reportes, graficos e imagenes.",
})

video({
    "n": 12,
    "titulo": "PDF, graficos e imagenes",
    "duracion": "8 min",
    "nivel": "Intermedio",
    "objetivo": "Crear un PDF, una grafica y manipular imagenes con `reportes_pdf`, `graficas` e `imagenes`.",
    "material": "Codice con `reportes_pdf`, `graficas` e `imagenes`; carpeta de salida.",
    "temas": [
        "PDF: titulo, parrafos, tablas y guardado.",
        "Graficos: barras/lineas y datos.",
        "Imagenes: leer, crear/redimensionar (segun libreria).",
        "Rutas de salida y formatos.",
        "Errores de dependencias/archivos.",
    ],
    "guion": [
        ("Gancho", "Un curso o un informe se comunica mejor con un PDF, una grafica y una imagen."),
        ("Objetivo", "Que puedas generar un archivo PDF, una grafica y trabajar con imagenes en una carpeta de salida."),
        ("Explicacion", "`reportes_pdf` crea documentos con titulo, parrafos, tablas y guardado. `graficas` genera graficas a partir de datos. `imagenes` trabaja con archivos visuales. Verifica la ruta de salida y los formatos; no todas las librerias tienen las mismas funciones."),
        ("Demo", "Crea un PDF con titulo y un parrafo; genera una grafica de barras con dos categorias; lista la carpeta para mostrar los archivos creados."),
        ("Ejercicio", "Genera un PDF con un resumen de tres lineas y una grafica de ventas; guarda ambos en `out/`."),
        ("Cierre", "Ya puedes presentar resultados visualmente. Proxima vista: interfaces de escritorio."),
    ],
    "demos": [
        ("PDF", 'importar "reportes_pdf" as rep\nvariable pdf = rep.nuevo("reporte.pdf", "Resumen")\npdf.parrafo("Hola desde Codice")\npdf.guardar()', "reporte.pdf"),
        ("Grafica", 'importar "graficas" as g\nvariable pdf = g.nuevo("grafica.pdf", "Ventas")\ng.barras(pdf, ["Ene", "Feb"], [10, 20], "Ventas")\ng.guardar()', "grafica.pdf"),
    ],
    "explicacion": [
        "Los archivos de salida se crean en el directorio de trabajo o en una ruta explicita. Usa una carpeta `out/` para no mezclar con el codigo.",
        "Una grafica necesita datos ordenados y etiquetas claras. Un PDF necesita un flujo de contenido; si la libreria no tiene la funcion que esperas, revisa su documento.",
        "Si falla la generacion, revisa si la libreria esta instalada, si la ruta existe y si el formato es soportado. Los errores de dependencia no son errores de tu dato.",
    ],
    "pantalla": [
        "El codigo de generacion.",
        "El archivo creado y su tamanio.",
        "Una vista del PDF/grafica si es posible.",
        "Una nota de carpeta de salida.",
    ],
    "ejercicio": "Crea `informe.codice` que genere un PDF con un titulo y una tabla simple, y una grafica con tres valores.",
    "errores": [
        "Guardar en una carpeta que no existe.",
        "Usar nombres de archivo repetidos sin saberlo.",
        "Esperar una funciona que la libreria no tiene.",
    ],
    "cierre": "Ya presentas datos en PDF y graficos. Proxima vista: interfaces de escritorio.",
})
modulo(4, "Proyectos y publicacion", "Interfaz de escritorio, Android, traduccion y un proyecto integrador con publicacion.", [
    (13, "Interfaz de escritorio", "8 min", "Intermedio"),
    (14, "Android: generar y compilar", "9 min", "Intermedio"),
    (15, "Traduccion Codice y Python", "8 min", "Intermedio"),
    (16, "Proyecto integrador y publicacion", "10 min", "Avanzado"),
])

video({
    "n": 13,
    "titulo": "Interfaz de escritorio",
    "duracion": "8 min",
    "nivel": "Intermedio",
    "objetivo": "Crear una ventana simple con `escritorio`/`qt6`, un boton y una accion.",
    "material": "Codice con las librerias de escritorio/Qt; sistema con Qt.",
    "temas": [
        "Ventana, layout y widgets basicos.",
        "Botones y eventos.",
        "Etiquetas y entradas de texto.",
        "Ciclo de eventos y cierre.",
        "Errores de dependencias/tema.",
    ],
    "guion": [
        ("Gancho", "Una terminal sirve para calcular, pero una interfaz sirve para usar la herramienta con clic."),
        ("Objetivo", "Que puedas abrir una ventana, poner un boton y hacer que algo ocurra al pulsarlo."),
        ("Explicacion", "`escritorio`/`qt6` exponen ventana, layout, etiquetas, botones y eventos. Un evento es una accion del usuario; se conecta a una funcion. Mantene la logica separada de la interfaz."),
        ("Demo", "Crea una ventana con una etiqueta \"Hola\" y un boton que cambie la etiqueta al pulsarse. Ejecuta y prueba el boton."),
        ("Ejercicio", "Crea una app con dos botones: uno saluda y otro limpia la etiqueta."),
        ("Cierre", "Ya hay una interfaz basica. Proxima vista: Android."),
    ],
    "demos": [
        ("Ventana y boton", 'importar "escritorio" as e\nventana = e.ventana("Mi app")\n# crear etiqueta y boton; conectar el boton a una funcion', "Ventana abierta"),
    ],
    "explicacion": [
        "Una interfaz tiene un hilo/eventos; no hagas trabajo pesado en el manejador del boton o la ventana se congelara. Divide logica y presentacion.",
        "Los nombres de funciones pueden variar entre versiones; revisa la firma real en la libreria. Usa el minimo de widgets para el primer ejemplo.",
        "Si no aparece la ventana, revisa dependencias de Qt/tema y el error de consola. No silencies el error: lee que falta.",
    ],
    "pantalla": [
        "El codigo de la ventana.",
        "La ventana o la demo en ejecucion.",
        "Un zoom en la conexion del boton.",
        "Un mensaje de error simulado y su solucion.",
    ],
    "ejercicio": "Crea `saludo_gui.codice` con una entrada de texto y un boton que muestre un saludo.",
    "errores": [
        "Hacer demasiadas cosas en un evento.",
        "Usar una funcion que no existe en la version.",
        "No cerrar la aplicacion correctamente.",
    ],
    "cierre": "Ya tienes una interfaz de escritorio. Proxima vista: Android.",
})

video({
    "n": 14,
    "titulo": "Android: generar y compilar",
    "duracion": "9 min",
    "nivel": "Intermedio",
    "objetivo": "Generar un proyecto Android, cambiar la pantalla, compilar y entender la instalacion.",
    "material": "Codice con `android`; Android SDK, JDK 17, Gradle y adb (opcional para compilar/instalar).",
    "temas": [
        "`proyecto`, `pantalla`, `permiso`.",
        "Archivos generados y manifiesto.",
        "`compilar` y `instalar`.",
        "Requisitos y errores comunes.",
        "Limitaciones de la libreria.",
    ],
    "guion": [
        ("Gancho", "Puedes generar la base de una app Android desde Codice y luego usar Android Studio/Gradle para compilar."),
        ("Objetivo", "Que sepas crear un proyecto, cambiar el texto, agregar un permiso y compilar; y que entiendas que la compilacion la hace Gradle."),
        ("Explicacion", "`android.proyecto(nombre, paquete, min_sdk, target_sdk)` crea la estructura con Gradle, manifiesto, actividad y recursos. `pantalla(mensaje, paquete)` reemplaza la actividad/layout. `permiso` inserta una etiqueta en el manifiesto. `compilar(tipo)` ejecuta Gradle; `instalar()` usa adb. La libreria no crea emuladores ni abre Android Studio."),
        ("Demo", "Genera `MiApp`, cambia la pantalla, muestra los archivos clave, compila en debug e intenta instalar si hay dispositivo."),
        ("Ejercicio", "Genera una app, cambia el mensaje, agrega el permiso de internet y revisa el manifiesto."),
        ("Cierre", "Tienes una base Android. Proxima vista: traduccion Codice/Python."),
    ],
    "demos": [
        ("Generar y compilar", 'importar "android" as android\nandroid.proyecto("MiApp", "com.ejemplo.miapp")\nandroid.pantalla("Hola desde Codice")\nvariable build = android.compilar("debug")\nimprimir(build["codigo"])', "0 si Gradle termina bien"),
    ],
    "explicacion": [
        "El proyecto generado es un proyecto Android normal; abre Android Studio o ejecuta Gradle. Los archivos son el contrato entre Codice y el toolchain Android.",
        "Compilar requiere SDK, JDK 17, Gradle y red para dependencias. Instalar requiere un dispositivo/emulador y adb. Sin ellos, `compilar` o `instalar` devuelven un codigo/error.",
        "No esperes que la libreria genere toda la logica de la app: genera la base y la pantalla simple. Para funciones complejas, edita el proyecto generado.",
    ],
    "pantalla": [
        "El codigo de generacion.",
        "La estructura de archivos del proyecto.",
        "La salida de compilar.",
        "Un dispositivo/emulador solo si esta disponible.",
    ],
    "ejercicio": "Crea `android_demo.codice` que genere una app, cambie el mensaje y compila; imprime el codigo y la ruta del APK si existe.",
    "errores": [
        "Faltan SDK/JDK/Gradle/adb.",
        "Paquete Java invalido.",
        "Compilar sin permisos o espacio.",
        "Instalar sin dispositivo conectado.",
    ],
    "cierre": "Ya generas y compilas una base Android. Proxima vista: traduccion Codice/Python.",
})

video({
    "n": 15,
    "titulo": "Traduccion Codice y Python",
    "duracion": "8 min",
    "nivel": "Intermedio",
    "objetivo": "Usar `traduccion` para convertir texto/archivos y copiar binarios, entendiendo sus limites.",
    "material": "Codice con `traduccion`; archivos de prueba.",
    "temas": [
        "`convertir_texto` y `convertir_archivo`.",
        "`lenguaje` y `soportados`.",
        "Codice <-> Python.",
        "Binarios y copia segura.",
        "Limites del traductor y fallback.",
    ],
    "guion": [
        ("Gancho", "A veces necesitas llevar codigo entre Codice y Python, o copiar un archivo binario sin alterarlo."),
        ("Objetivo", "Que puedas convertir texto/archivos y entender que la conversion es parcial, no un compilador total."),
        ("Explicacion", "`convertir_texto` traduce texto; `convertir_archivo` lee/escribe y copia binarios; `lenguaje` detecta etiqueta; `soportados` dice que se puede. La implementacion usa solo la biblioteca estandar. Si la conversion de texto falla, `convertir_archivo` copia y anota el error."),
        ("Demo", "Convierte una linea Codice a Python, convierte un Python pequeno a Codice, y copia un `.zip` o imagen; muestra el resultado y `tipo`."),
        ("Ejercicio", "Crea `traduce_demo.codice` que convierta un texto, copie un binario y imprima `tipo`/`convertido`/`nota`."),
        ("Cierre", "Tienes una puerta de interopabilidad. Proxima vista: proyecto integrador y publicacion."),
    ],
    "demos": [
        ("Codice a Python", 'importar "traduccion" as t\nvariable codigo = "retornar 1 + 2"\nimprimir(t.convertir_texto(codigo, "codice", "python"))', "return 1 + 2"),
        ("Copiar binario", 'importar "traduccion" as t\nvariable r = t.convertir_archivo("ejemplo.zip", "copia.zip")\nimprimir(r["tipo"])', "binario"),
    ],
    "explicacion": [
        "La conversion es por reglas y etiquetas, no semantica total. Puede cambiar palabras, indentacion y algunas expresiones; no conserva todo el formato ni comentarios perfectamente.",
        "Los binarios se copian con `shutil.copy2`; no se interpretan. Si el destino existe, se sobrescribe; respalda lo importante.",
        "Si la conversion falla, `convertir_archivo` copia el original y devuelve `convertido=False` con una nota. Revisa la nota antes de confiar en el resultado.",
    ],
    "pantalla": [
        "El codigo de conversion.",
        "La salida Python/Codice.",
        "El archivo binario y su tamano.",
        "Un ejemplo de nota/fallback.",
    ],
    "ejercicio": "Crea `traduccion_demo.codice` que convierta un script y copie un `.zip`; verifica que la copia es identica.",
    "errores": [
        "Esperar traduccion total.",
        "Sobrescribir el destino sin respaldo.",
        "Usar extensiones no reconocidas.",
    ],
    "cierre": "Ya tienes una herramienta de interopabilidad. Proxima vista: proyecto integrador y publicacion.",
})

video({
    "n": 16,
    "titulo": "Proyecto integrador y publicacion",
    "duracion": "10 min",
    "nivel": "Avanzado",
    "objetivo": "Armar un proyecto pequeno con librerias, probarlo, revisarlo y preparar su publicacion/documentacion.",
    "material": "Proyecto de practica; Codice; opcional build/empaquetado.",
    "temas": [
        "Estructura de proyecto y librerias.",
        "Funciones, archivos y base de datos.",
        "Pruebas manuales y errores.",
        "Documentacion y versionado.",
        "Build/empaquetado y siguiente paso.",
    ],
    "guion": [
        ("Gancho", "Un proyecto no es solo un ejemplo: es codigo organizado, probado y explicable."),
        ("Objetivo", "Que puedas montar una app pequena, probarla, documentarla y prepararla para compartir o ejecutar."),
        ("Explicacion", "Divide el proyecto en carpetas y funciones. Usa librerias para tareas repetidas. Prueba casos normales y de error. Documenta como ejecutar, que hace y sus limites. Para publicar, revisa version, dependencias y empaquetado."),
        ("Demo", "Crea una app de tareas: lista en memoria, guarda en archivo o SQLite, muestra resultado y un comando para limpiar. Ejecuta, prueba un error y muestra la estructura."),
        ("Ejercicio", "Crea `proyecto_final` con una funcion de agregar, una de listar y una de guardar; documenta el uso en `README.md`."),
        ("Cierre", "Ya tienes un proceso: plan, codigo, prueba, documentacion. Siguiente paso: publica y pide feedback."),
    ],
    "demos": [
        ("Proyecto minimo", 'importar "archivos" as ar\nfuncion agregar(tarea)\n    ar.anexar("tareas.txt", tarea)\nfin\nfuncion listar()\n    imprimir(ar.leer_lineas("tareas.txt"))\nfin\nagregar("Estudiar Codice")\nlistar()', "tareas.txt\nEstudiar Codice"),
    ],
    "explicacion": [
        "Un proyecto pequeno con una funcionalidad clara es mejor que muchas a medias. Usa nombres claros y una carpeta de salidas.",
        "Prueba el codigo antes de documentarlo. Si un ejemplo falla, corrige o documenta por que no forma parte del alcance.",
        "Para publicar, revisa version, licencia, requisitos y instrucciones. No incluyas datos privados ni archivos grandes innecesarios.",
    ],
    "pantalla": [
        "La estructura de carpetas.",
        "El codigo y la ejecucion.",
        "Un caso de error y su correccion.",
        "El README o la documentacion.",
    ],
    "ejercicio": "Crea `proyecto_final` con agregar/listar/guardar, ejecutalo y escribe un README de 10 lineas.",
    "errores": [
        "Mezclar codigo y salidas en la misma carpeta.",
        "No probar casos de error.",
        "Documentar sin probar.",
    ],
    "cierre": "Con este ciclo puedes crear mas videos y proyectos. Pide feedback, corrige y repite.",
})
doc = Doc(OUT, pagesize=A4,
          leftMargin=18 * mm, rightMargin=18 * mm,
          topMargin=22 * mm, bottomMargin=22 * mm,
          title="Guia para crear cursos de programacion en Codice",
          author="Proyecto Codice",
          subject="Guion, temas y explicaciones para videos de cursos")
doc.multiBuild(story)
print("PDF generado:", OUT)
