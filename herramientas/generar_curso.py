#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el curso completo de Códice en PDF.

Contenido:
  - fundamentos del lenguaje;
  - un capitulo para cada biblioteca incluida en la version 1.2.1;
  - aplicaciones, redes, bases de datos, software y proyecto final.
"""
import os
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image, PageBreak,
                               PageTemplate, Paragraph, Preformatted, Spacer,
                               Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(BASE, "librerias")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    "~/Desktop/Curso-Completo-Codice-1.2.1.pdf")

AZUL = "#007acc"
FONDO = "#1e1e1e"
TEXTO = "#d4d4d4"
VERDE = "#4ec9b0"
AMARILLO = "#dcdcaa"
ROJO = "#f48771"
GRIS = "#858585"


class CursoDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, **kw)
        frame = Frame(20 * mm, 18 * mm, A4[0] - 40 * mm, A4[1] - 40 * mm,
                      id="normal")
        self.addPageTemplates([PageTemplate(id="principal", frames=[frame],
                                           onPage=self._encabezado)])

    def _encabezado(self, canv, doc):
        canv.saveState()
        canv.setFillColor(colors.HexColor("#252526"))
        canv.rect(0, A4[1] - 14 * mm, A4[0], 14 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#d4d4d4"))
        canv.setFont("Helvetica", 8)
        canv.drawString(20 * mm, A4[1] - 9 * mm, "Curso completo de Códice")
        canv.drawRightString(A4[0] - 20 * mm, A4[1] - 9 * mm,
                             "Del principiante al profesional")
        canv.setStrokeColor(colors.HexColor("#3c3c3c"))
        canv.line(20 * mm, 15 * mm, A4[0] - 20 * mm, 15 * mm)
        canv.setFillColor(colors.HexColor("#858585"))
        canv.setFont("Helvetica", 8)
        canv.drawString(20 * mm, 10 * mm, "Códice 1.2.1 · material didáctico")
        canv.drawRightString(A4[0] - 20 * mm, 10 * mm, "Página %d" % doc.page)
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            name = flowable.style.name
            if name in ("H1", "H2"):
                self.notify("TOCEntry", (1 if name == "H1" else 2,
                                        flowable.getPlainText(), self.page))


styles = getSampleStyleSheet()
STYLE_H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                   fontSize=21, leading=25, textColor=colors.HexColor("#0b5cad"),
                   spaceBefore=8, spaceAfter=12)
STYLE_H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                   fontSize=15, leading=19, textColor=colors.HexColor("#1f4e79"),
                   spaceBefore=12, spaceAfter=6)
STYLE_H3 = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold",
                   fontSize=12, leading=15, textColor=colors.HexColor("#333333"),
                   spaceBefore=8, spaceAfter=4)
BODY = ParagraphStyle("Body", parent=styles["BodyText"], fontName="Helvetica",
                     fontSize=9.7, leading=13, alignment=TA_LEFT,
                     spaceAfter=5)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.3, leading=11,
                      textColor=colors.HexColor("#444444"))
CODE = ParagraphStyle("Code", parent=BODY, fontName="Courier", fontSize=8.1,
                     leading=10.1, leftIndent=10, rightIndent=10,
                     backColor=colors.HexColor("#f4f4f4"),
                     borderColor=colors.HexColor("#d0d0d0"), borderWidth=0.4,
                     borderPadding=5, spaceBefore=3, spaceAfter=7)
LABEL = ParagraphStyle("Label", parent=BODY, fontName="Helvetica-Bold",
                      fontSize=9, textColor=colors.HexColor("#1f4e79"),
                      spaceBefore=4, spaceAfter=2)
TOC = ParagraphStyle("TOC", parent=styles["BodyText"], fontSize=9.5, leading=13)


def H1(texto):
    story.append(PageBreak())
    story.append(Paragraph(texto, STYLE_H1))


def H2(texto):
    story.append(Paragraph(texto, STYLE_H2))


def H3(texto):
    story.append(Paragraph(texto, STYLE_H3))


def P(texto):
    story.append(Paragraph(texto, BODY))


def SMALL_TEXT(texto):
    story.append(Paragraph(texto, SMALL))


def CODIGO(texto, salida=None):
    story.append(Paragraph("Código", LABEL))
    story.append(Preformatted(texto.rstrip("\n"), CODE,
                             maxLineLength=max(40,
                                               int((ANCHO_UTIL - 18) / 4.75))))
    if salida:
        SMALL_TEXT("Salida esperada: " + salida)


CELLA = ParagraphStyle("Cell", parent=BODY, fontSize=7.4, leading=9,
                      spaceBefore=0, spaceAfter=0)
CELLA_HEAD = ParagraphStyle("CellHead", parent=CELLA, fontName="Helvetica-Bold",
                           fontSize=7.8, leading=9.5)
ANCHO_UTIL = A4[0] - 40 * mm


def tabla(datos, anchos=None):
    """Tabla siempre dentro del margen, con texto que se ajusta a la celda."""
    if anchos is None:
        n = len(datos[0]) if datos else 2
        anchos = [ANCHO_UTIL / max(1, n)] * n
    total = sum(anchos)
    if total <= 0:
        anchos = [ANCHO_UTIL / max(1, len(datos[0]))] * len(datos[0])
        total = sum(anchos)
    anchos = [w * ANCHO_UTIL / total for w in anchos]
    filas = []
    for r, fila in enumerate(datos):
        filas.append([Paragraph(str(c), CELLA_HEAD if r == 0 else CELLA)
                      for c in fila])
    t = Table(filas, colWidths=anchos, repeatRows=1)
    t.hAlign = "LEFT"
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#1f3b63")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEADING", (0, 0), (-1, -1), 10),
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
    story.append(Spacer(1, 6))


def leccion(num, titulo, parrafos, codigos=None, ejercicios=None, practica=None):
    H2("Lección %d. %s" % (num, titulo))
    for texto in parrafos:
        P(texto)
    if codigos:
        for titulo_cod, codigo, salida in codigos:
            H3(titulo_cod)
            CODIGO(codigo, salida)
    if ejercicios:
        H3("Ejercicios")
        for i, e in enumerate(ejercicios, start=1):
            P("%d. %s" % (i, e))
    if practica:
        H3("Práctica")
        P(practica)


def leer_funciones(ruta):
    try:
        texto = open(ruta, encoding="utf-8").read()
    except OSError:
        return []
    return re.findall(r"^funcion\s+(\w+)\s*\(([^)]*)\)", texto, re.M)


def firma(funciones):
    return ["{%s} (%s)" % (n, p.strip() or "sin argumentos")
            for n, p in funciones]


# ---------------------------------------------------------------------------
# Metadatos de las bibliotecas.  La tabla de funciones se genera desde los
# archivos .codice reales para que el curso no se desincronice del lenguaje.
# ---------------------------------------------------------------------------
LIBROS = {
    "archivos": dict(
        titulo="Archivos, rutas y operaciones del sistema de archivos",
        descripcion="Permite leer, escribir, anexar y listar archivos; comprobar "
                    "existencia y crear o eliminar rutas. Es la biblioteca base "
                    "para programas que guardan datos o manipulan documentos.",
        detalle="La biblioteca trabaja con rutas de texto y devuelve texto. Para "
                "leer varios datos conviene usar leer_lineas y procesar cada línea; "
                "para añadir información usa anexar_archivo y no sobrescriba el "
                "archivo salvo que sea intencionado. Antes de escribir verifica la "
                "carpeta con existe_archivo o crear_carpeta. Los errores de ruta "
                "se reportan como excepciones, así que conviene envolver operaciones "
                "sensibles en intentar/atrapar.",
        ejemplos=[
            ("Leer y escribir un archivo", 'importar "archivos" as ar\n'
             'variable ruta = "datos.txt"\n'
             'ar.escribir(ruta, "Hola desde Códice")\n'
             'imprimir(ar.leer(ruta))',
             "Hola desde Códice"),
            ("Anexar y listar lineas", 'importar "archivos" as ar\n'
             'variable ruta = "log.txt"\n'
             'ar.anexar(ruta, "entrada 1")\n'
             'ar.anexar(ruta, "entrada 2")\n'
             'imprimir(ar.leer_lineas(ruta))',
             "['entrada 1', 'entrada 2']"),
        ],
        errores=["Usar una ruta relativa sin fijar el directorio de trabajo: el "
                 "programa puede crear el archivo en un lugar inesperado.",
                 "Sobrescribir un archivo existente con escribir sin saberlo.",
                 "Anexar sin abrir/cerrar correctamente si el programa falla a "
                 "medio camino; revisa el contenido después."],
        ejercicios=["Crea un archivo notas.txt con tres lineas y ordénalas.",
                    "Escribe un script que copie un archivo a una carpeta de respaldo.",
                    "Lee un .codice y cuenta cuantas lineas contienen la palabra funcion."],
        practica="Crea una utilidad de notas: agregar una entrada, listar entradas "
                 "y eliminar una por número. Guarda todo en notas.txt."),
    "argumentos": dict(
        titulo="Argumentos de programa y opciones de linea de comandos",
        descripcion="Lee los argumentos que llegan a un programa Codice y distingue "
                    "valores posicionales de opciones y banderas. Sirve para crear "
                    "herramientas de consola configurables sin codificar todo a mano.",
        detalle="Los argumentos se entregan como una lista; los nombres de opción "
                "se comparan con es_opcion y es_bandera. Las banderas no necesitan "
                "valor. Usa valor_opcion cuando se espera un dato y posicionales "
                "para la posición. Convierte siempre el texto a numero/decimal con "
                "las funciones de validación antes de calcular.",
        ejemplos=[
            ("Mensaje con opciones", 'importar "argumentos" as arg\n'
             'si arg.es_opcion("--nombre") entonces\n'
             '    imprimir("Hola, " + arg.valor_opcion("--nombre"))\n'
             'si arg.es_bandera("--ayuda") entonces\n'
             '    imprimir("Uso: programa --nombre=Ana")\n'
             'fin',
             "Hola, Ana"),
            ("Valor posicional", 'importar "argumentos" as arg\n'
             'imprimir(arg.posicionales[0])',
             "valor del primer posicional"),
        ],
        errores=["Confundir una bandera con una opción que requiere valor.",
                 "No validar que la opción existe antes de leer su valor.",
                 "Asumir que la primera posición del programa es el nombre del "
                 "programa; Revisa la documentacion de argumentos."],
        ejercicios=["Crea una calculadora con --a y --b y --operacion.",
                    "Implementa --help que muestre las opciones.",
                    "Valida que los valores numericos sean enteros antes de sumarlos."],
        practica="Haz una herramienta de formateo de texto con --texto, --mayusculas "
                 "y --salida. Documenta cada opcion en un comentario."),
    "base_de_datos": dict(
        titulo="Bases de datos SQLite: conexion, SQL y consultas",
        descripcion="Ofrece una base de datos embebida con SQLite. Permite crear "
                    "tablas, insertar, actualizar, eliminar, consultar y cerrar "
                    "conexiones sin instalar un servidor.",
        detalle="Se abre con conectar(ruta) o en_memoria(). Las consultas se "
                "ejecutan con ejecutar_sql para cambios y consultar para leer. "
                "Para muchos registros usa ejecutar_varios. Las transacciones y "
                "los errores se controlan con intentar/atrapar. No concatenes "
                "datos usuario en SQL; usa parametros cuando la biblioteca los "
                "aceptes y valida los nombres de tabla.",
        ejemplos=[
            ("Tabla y consulta", 'importar "base_de_datos" as bd\n'
             'variable conn = bd.conectar(":memory:")\n'
             'bd.crear_tabla(conn, "personas", {"id": "INTEGER PRIMARY KEY", '
             '"nombre": "TEXT", "edad": "INTEGER"})\n'
             'bd.insertar(conn, "personas", {"nombre": "Ana", "edad": 30})\n'
             'imprimir(bd.consultar(conn, "SELECT * FROM personas"))',
             "[{'id': 1, 'nombre': 'Ana', 'edad': 30}]"),
            ("Actualizar y eliminar", 'importar "base_de_datos" as bd\n'
             'variable conn = bd.en_memoria()\n'
             'bd.crear_tabla(conn, "numeros", {"id": "INTEGER PRIMARY KEY", '
             '"valor": "INTEGER"})\n'
             'bd.insertar(conn, "numeros", {"valor": 5})\n'
             'bd.ejecutar_sql(conn, "UPDATE numeros SET valor = valor + 1")\n'
             'imprimir(bd.consultar(conn, "SELECT valor FROM numeros"))',
             "[{'valor': 6}]"),
        ],
        errores=["Olvidar cerrar la conexion en programas largos.",
                 "Construir SQL con texto usuario sin parametros.",
                 "Consultar una tabla antes de crearla.",
                 "No revisar filas_afectadas para confirmar actualizaciones."],
        ejercicios=["Crea una tabla productos con id, nombre y precio.",
                    "Inserta cinco productos y lista los que cuiden mas de 100.",
                    "Actualiza el precio de un producto y elimina otro por id."],
        practica="Haz una agenda minimal: crear tabla contactos, agregar, buscar "
                 "por nombre y listar todo. Guarda la base en agenda.db."),
    "calculos": dict(
        titulo="Calculos estadisticos, matematicos y utilidades numericas",
        descripcion="Ofrece media, mediana, moda, varianza, desviacion, regresion, "
                    "matrices, integrales y conversiones de unidades.",
        detalle="Las listas numericas se pasan a las funciones estadisticas. "
                "Revisa que no haya listas vacias; varias calculos fallan o devuelven "
                "resultados ambiguos en ese caso. Para regresion asegura listas del "
                "mismo largo. Las unidades se resuelven con funciones especificas; "
                "documenta la unidad de entrada y salida para evitar errores.",
        ejemplos=[
            ("Estadistica basica", 'importar "calculos" as calc\n'
             'variable datos = [10, 20, 30, 40]\n'
             'imprimir(calc.media(datos))\n'
             'imprimir(calc.desviacion(datos))',
             "25.0\n..."),
            ("Regresion", 'importar "calculos" as calc\n'
             'variable x = [1, 2, 3, 4]\n'
             'variable y = [2, 4, 6, 8]\n'
             'imprimir(calc.regresion(x, y))',
             "pendiente e intercepto"),
        ],
        errores=["Enviar listas vacias o de longitudes distintas.",
                 "Interpretar la desviacion como varianza sin revisar la documentacion.",
                 "Usar datos no numericos en funciones estadisticas."],
        ejercicios=["Calcula media, mediana y desviacion de una nota clase.",
                    "Genera 20 numeros aleatorios y resume sus estadisticas.",
                    "Implementa una funcion que valide la entrada antes de calcular."],
        practica="Crea un panel de analisis de datos: leer una lista, mostrar "
                 "estadisticas y detectar valores atopicos."),
    "android": dict(
        titulo="Android: generar, compilar e instalar apps desde Codice",
        descripcion="Genera un proyecto Android Studio con una pantalla simple y "
                    "permite compilarlo e instalarlo en un dispositivo o emulador. "
                    "La libreria escribe el proyecto y ejecuta Gradle; la "
                    "compilacion real la hace el Android SDK y el JDK.",
        detalle="android.proyecto(nombre, paquete, min_sdk, target_sdk) crea "
                "proyectos/<nombre> con settings.gradle.kts, build.gradle.kts, "
                "gradle.properties, app/build.gradle.kts, AndroidManifest.xml, "
                "MainActivity.kt, layouts/activity_main.xml y recursos de "
                "colores/texto. Luego pantalla(mensaje, paquete) reemplaza la "
                "actividad y el layout. permiso(nombre) inserta una etiqueta "
                "<uses-permission> en el manifiesto. compilar(tipo) ejecuta "
                "./gradlew assemble<tipo> si existe gradlew, o gradle "
                "assemble<tipo>; devuelve un diccionario con codigo, salida y "
                "error. instalar() ejecuta adb install -r sobre el APK debug. "
                "Para compilar hace falta Android SDK, JDK 17, Gradle y adb; "
                "la primera sincronizacion puede descargar dependencias. La "
                "libreria no abre Android Studio, no crea emuladores y no "
                "automatiza el lanzamiento de la app.", 
        ejemplos=[
            ("Crear un proyecto Android", 'importar "android" as android\n'
             'variable app = android.proyecto("MiApp", "com.ejemplo.miapp")\n'
             'imprimir(app)',
             "proyectos/MiApp"),
            ("Cambiar la pantalla y compilar", 'importar "android" as android\n'
             'android.proyecto("MiApp", "com.ejemplo.miapp")\n'
             'android.pantalla("Hola desde Codice")\n'
             'variable build = android.compilar("debug")\n'
             'imprimir(build["codigo"])',
             "0 si Gradle termina bien"),
        ],
        errores=["Faltan Android SDK, JDK 17, Gradle o adb.",
                 "El paquete no es un nombre Java valido (empieza por letra, sin guiones).",
                 "Compilar en una carpeta sin permisos o con espacio insuficiente.",
                 "Instalar sin dispositivo/emulador conectado o sin permisos adb."],
        ejercicios=["Genera una app, cambia el mensaje y compila en debug.",
                    "Agrega un permiso de internet y revisa el manifiesto.",
                    "Instala el APK en un emulador y verifica la pantalla."],
        practica="Crea una app con dos pantallas o un boton que muestre un Toast, "
                 "compila el APK e instala el debug en un emulador o dispositivo."),
    "comandos": dict(
        titulo="Comandos del sistema, rutas y navegacion de archivos",
        descripcion="Ejecuta o inspira comandos del sistema, cambia directorios, "
                    "lista y busca archivos. Incluye la referencia de 62 comandos "
                    "de Bash y 82 nombres en espanol (62 originales mas 20 "
                    "comandos utiles); la terminal los muestra con \"ayuda\" y "
                    "\"ayuda bash\".",
        detalle="Usa ruta y cambiar para navegar; listar para enumerar; buscar "
                "para localizar archivos; ver para mostrar contenido. Antes de "
                "eliminar o mover, comprueba la ruta y guarda una copia si el "
                "dato es importante. La salida de comandos puede ser larga; "
                "procesala por lineas. comandos_bash() devuelve los 62 nombres "
                "originales de Bash; comandos_espanol() devuelve 82 nombres en "
                "espanol. comando_nativo() busca el equivalente en la tabla de "
                "plataformas y ejecutar_bash(comando, argumentos) lo ejecuta; "
                "si no hay equivalente devuelve un mensaje de error. Los "
                "comandos internos de Bash como bind, coproc o trap se documentan "
                "pero Codice no los emula como shell; los comunes se resuelven "
                "con el sistema nativo. Los argumentos se concatenan con espacios, "
                "así que evita espacios o comas sin citar correctamente.",
        ejemplos=[
            ("Listar y buscar", 'importar "comandos" as cmd\n'
             'variable archivos = cmd.listar(".")\n'
             'imprimir(archivos)\n'
             'imprimir(cmd.buscar("*.codice"))',
             "lista de archivos"),
            ("Listar en espanol y ejecutar un equivalente", 'importar "comandos" as cmd\n'
             'imprimir(len(cmd.comandos_espanol()))\n'
             'imprimir(len(cmd.comandos_bash()))\n'
             'variable r = cmd.ejecutar_bash("echo", ["hola"])\n'
             'imprimir(r["salida"])',
             "82\n62\nhola\n"),
            ("Ver contenido", 'importar "comandos" as cmd\n'
             'imprimir(cmd.ver("README.md"))',
             "contenido del archivo"),
        ],
        errores=["Borrar o mover sin confirmar la ruta.",
                 "Ejecutar comandos sensibles en el directorio equivocado.",
                 "No manejar fallos del comando cuando el sistema devuelve error."],
        ejercicios=["Crea una carpeta de trabajo, listala y busca archivos .txt.",
                    "Implementa una utilidad de copia con confirmacion.",
                    "Muestra la ruta actual y la de un script."],
        practica="Haz un explorador de consola: listar, entrar a carpetas, volver, "
                 "buscar y ver archivos, con comandos limitados y seguros."),
    "traduccion": dict(
        titulo="Traduccion Codice <-> Python y copia de archivos binarios",
        descripcion="Convierte codigo Codice a Python y Python a Codice, y copia "
                    "archivos binarios sin interpretarlos. Es una utilidad de "
                    "interoperabilidad, no un traductor completo de lenguajes.",
        detalle="La implementacion vive en interprete/traduccion.py y solo usa "
                "la biblioteca estandar de Python; la libreria traduccion.codice "
                "expone convertir_texto, convertir_archivo, lenguaje y soportados. "
                "El interprete registra traducir_texto, traducir_archivo y "
                "traduccion_lenguaje como funciones nativas. La conversion es "
                "por etiquetas y reglas basicas: cambia palabras estructurales, "
                "indentacion/fin y algunas expresiones; no resuelve todo el "
                "subconjunto ni conserva comentarios y formato perfectamente. "
                "Para archivos binarios (.iso, .zip, .pdf, imagenes, ejecutables) "
                "usa shutil.copy2 y devuelve convertido=False. Si la conversion "
                "de texto falla, convertir_archivo copia el archivo y anota el "
                "error en lugar de perder el original.",
        ejemplos=[
            ("Codice a Python", 'importar "traduccion" as t\n'
             'variable codigo = "retornar 1 + 2"\n'
             'imprimir(t.convertir_texto(codigo, "codice", "python"))',
             "return 1 + 2"),
            ("Copiar un binario", 'importar "traduccion" as t\n'
             'variable r = t.convertir_archivo("imagen.png", "copia.png")\n'
             'imprimir(r["tipo"])',
             "binario"),
        ],
        errores=["Esperar traduccion total o semantica perfecta.",
                 "Usar extensiones desconocidas: se tratan como texto/binario segun la regla.",
                 "Sobrescribir el destino sin respaldo.",
                 "Convertir codigo con sintaxis no soportada por el convertidor."],
        ejercicios=["Convierte un script Codice pequeno y revisa el Python resultante.",
                    "Convierte un Python pequeno a Codice y ejecutalo en Códice.",
                    "Copia un .zip y verifica que las dos versiones son identicas."],
        practica="Haz un mini CLI: pide origen, destino y extensiones; usa "
                 "convertir_archivo y muestra tipo/convertido/nota. Guarda un "
                 "log de conversiones."),
    "compresion": dict(
        titulo="Compresion y descompresion de ZIP",
        descripcion="Comprime carpetas o archivos en ZIP, descomprime y lista su "
                    "contenido. Es util para respaldos y transferencia de datos.",
        detalle="Comprime con comprimir_zip y descomprime con descomprimir_zip. "
                "Verifica que la ruta de origen exista y que la de destino sea "
                "distinta cuando corresponda. Para inspeccionar usa contenido_zip "
                "antes de extraer, especialmente con archivos de origen desconocido.",
        ejemplos=[
            ("Crear y listar un ZIP", 'importar "compresion" as zip\n'
             'zip.comprimir_zip("docs", "respaldo.zip")\n'
             'imprimir(zip.contenido_zip("respaldo.zip"))',
             "lista de archivos comprimidos"),
            ("Descomprimir", 'importar "compresion" as zip\n'
             'zip.descomprimir_zip("respaldo.zip", "restaurado")\n'
             'imprimir("listo")',
             "listo"),
        ],
        errores=["Usar rutas relativas sin fijar el directorio.",
                 "Sobrescribir una carpeta de destino existente.",
                 "Descomprimir archivos no confiables sin revisar rutas."],
        ejercicios=["Crea una carpeta con archivos y comprime la carpeta completa.",
                    "Lista el contenido del ZIP antes de descomprimirlo.",
                    "Compara el tamano original y comprimido."],
        practica="Haz una herramienta de respaldo: selecciona una carpeta, crea un "
                 "ZIP con fecha y listado de archivos."),
    "datos_csv": dict(
        titulo="Lectura y escritura de CSV",
        descripcion="Lee y escribe archivos CSV, obtiene columnas, busca valores "
                    "y cuenta registros. Es la forma comun de intercambiar tablas "
                    "con hojas de calculo y otras herramientas.",
        detalle="El formato CSV separa campos por comas (o el separador que la "
                "biblioteca use). Revisa cabeceras y tipos: CSV no guarda tipos, "
                "así que convierte antes de calcular. Para archivos grandes, "
                "procesa lineas por linea si la biblioteca lo permite.",
        ejemplos=[
            ("Escribir y leer CSV", 'importar "datos_csv" as csv\n'
             'variable filas = [["nombre", "edad"], ["Ana", "30"], ["Luis", "25"]]\n'
             'csv.escribir("personas.csv", filas)\n'
             'imprimir(csv.leer("personas.csv"))',
             "tabla CSV"),
            ("Columna y conteo", 'importar "datos_csv" as csv\n'
             'variable datos = csv.leer("personas.csv")\n'
             'imprimir(csv.columna(datos, "nombre"))\n'
             'imprimir(csv.contar(datos))',
             "['Ana', 'Luis']\n3"),
        ],
        errores=["Asumir que todos los valores son numericos.",
                 "No manejar comas dentro de texto sin entrecomillar.",
                 "Sobrescribir un CSV de trabajo sin respaldo."],
        ejercicios=["Crea un CSV de estudiantes y calcula el promedio por curso.",
                    "Busca un estudiante por nombre y muestra su fila.",
                    "Agrega una columna con una calificacion calculada."],
        practica="Haz un informe de ventas en CSV: leer, filtrar por mes, sumar "
                 "importes y escribir un resumen."),
    "datos_json": dict(
        titulo="JSON: codificacion, decodificacion y archivos",
        descripcion="Convierte valores a JSON y de vuelta, guarda/carga archivos y "
                    "valida texto JSON. Es el formato estandar para configuracion "
                    "y comunicacion con servicios web.",
        detalle="JSON representa objetos, arrays, strings, numeros, booleanos y "
                "null. Codifica con codificar o bonito y decodifica con decodificar. "
                "Para archivos usa guardar/cargar. Valida con es_valido antes de "
                "decodificar cuando el dato venga de fuera. Revisa que los nombres "
                "de clave sean consistentes.",
        ejemplos=[
            ("Codificar y decodificar", 'importar "datos_json" as json\n'
             'variable dato = {"nombre": "Ana", "edad": 30}\n'
             'variable texto = json.codificar(dato, verdadero)\n'
             'imprimir(texto)\n'
             'imprimir(json.decodificar(texto))',
             "JSON formateado\nobjeto original"),
            ("Guardar y cargar", 'importar "datos_json" as json\n'
             'json.guardar("config.json", {"tema": "oscuro", "version": 1})\n'
             'imprimir(json.cargar("config.json"))',
             "{'tema': 'oscuro', 'version': 1}"),
        ],
        errores=["Decodificar texto no JSON sin validar.",
                 "Usar claves no string o valores no serializables.",
                 "Confundir JSON con un diccionario en memoria al guardar."],
        ejercicios=["Guarda una lista de tareas en JSON y cícala.",
                    "Agrega una tarea y reescribe el archivo.",
                    "Valida una entrada JSON antes de procesarla."],
        practica="Crea un gestor de configuracion: cargar config.json, modificar "
                 "tema y volver a guardar, con validacion de errores."),
    "escritorio": dict(
        titulo="Aplicaciones de escritorio: ventanas, widgets y eventos",
        descripcion="Crea interfaces graficas con ventanas, etiquetas, botones, "
                    "campos y acciones. Permite construir aplicaciones de escritorio "
                    "sin aprender primero un framework externo.",
        detalle="Se crea una aplicacion con aplicacion(titulo, ancho, alto), se "
                "agregan widgets y se define una funcion para cada accion. Usa "
                "ejecutar(app) para arrancar el bucle de eventos. Organiza la "
                "interfaz con paneles y separadores; no mezcles logica de negocio "
                "con toda la tabla de widgets. Valida entradas antes de actuar.",
        ejemplos=[
            ("Ventana y boton", 'importar "escritorio" as esc\n'
             'variable app = esc.aplicacion("Mi app", 420, 240)\n'
             'esc.etiqueta(app, "Hola, mundo")\n'
             'esc.boton(app, "Salir", funcion() esc.mensaje("Adios", "Saludo") fin)\n'
             'esc.ejecutar(app)',
             "ventana con boton"),
            ("Campo y accion", 'importar "escritorio" as esc\n'
             'variable app = esc.aplicacion("Saludo", 420, 220)\n'
             'esc.etiqueta(app, "Nombre:")\n'
             'variable campo = esc.campo(app, "")\n'
             'esc.boton(app, "Saludar", funcion()\n'
             '    esc.mensaje("Hola, " + campo.texto, "Saludo")\n'
             'fin)\n'
             'esc.ejecutar(app)',
             "ventana con campo"),
        ],
        errores=["No asignar la funcion correcta al boton.",
                 "No validar campos vacios antes de usar su texto.",
                 "Cerrar la aplicacion sin liberar recursos."],
        ejercicios=["Crea una calculadora visual con dos campos y un boton.",
                    "Agrega un checkbox y un mensaje de estado.",
                    "Crea una ventana secundaria con un boton que la abra."],
        practica="Haz una aplicacion de notas: campo para texto, boton agregar, "
                 "lista de notas y boton borrar la seleccionada."),
    "fechas": dict(
        titulo="Fechas, horas y calculos de calendario",
        descripcion="Obtiene la fecha y hora actuales, crea fechas, las formatea y "
                    "realiza sumas, restas y diferencias. Es esencial para "
                    "programas con plazos, registros y reportes.",
        detalle="Usa fecha_actual/hora_actual para el momento, fecha para construir "
                "y formatear/formatear_fecha para mostrar. Sumar_dias, restar_dias "
                "y diferencia_dias trabajan con fechas. Valida formatos y zonas "
                "horarias cuando el dato venga de otro sistema.",
        ejemplos=[
            ("Fecha actual y formateo", 'importar "fechas" as f\n'
             'imprimir(f.fecha_actual())\n'
             'imprimir(f.formatear(f.fecha_actual(), "dd/mm/aaaa"))',
             "fecha actual\nfecha formateada"),
            ("Sumar dias", 'importar "fechas" as f\n'
             'variable hoy = f.fecha_actual()\n'
             'variable fin = f.sumar_dias(hoy, 10)\n'
             'imprimir(f.formatear(fin, "dd/mm/aaaa"))',
             "fecha diez dias despues"),
        ],
        errores=["Confundir formato de entrada y salida.",
                 "No validar fechas imposibles.",
                 "Ignorar la zona horaria en datos remotos."],
        ejercicios=["Calcula cuanto falta para una fecha limite.",
                    "Genera un calendario de tres semanas.",
                    "Formatea una fecha en dos formatos distintos."],
        practica="Crea un contador de plazos: guarda una fecha limite, calcula "
                 "dias restantes y muestra un aviso si ya paso."),
    "finanzas": dict(
        titulo="Calculos financieros: IVA, descuentos e intereses",
        descripcion="Calcula impuestos, precios con IVA, descuentos, incrementos "
                    "y otras operaciones comerciales frecuentes.",
        detalle="Revisa si el porcentaje se entrega como numero (por ejemplo 21) o "
                "fraccion (0.21); usa las funciones correspondientes. Para dinero, "
                "redondea al final y no acumules errores de redondeo en cada paso. "
                "Documenta si el IVA incluye o no el importe.",
        ejemplos=[
            ("Precio con IVA", 'importar "finanzas" as fin\n'
             'imprimir(fin.precio_con_iva(100, 21))',
             "121.0"),
            ("Descuento", 'importar "finanzas" as fin\n'
             'imprimir(fin.descuento(200, 15))',
             "30.0"),
        ],
        errores=["Usar el porcentaje como fraccion sin convertir.",
                 "Redondear en cada operacion y perder precision.",
                 "Aplicar descuentos e impuestos en el orden equivocado."],
        ejercicios=["Calcula el total de una compra con IVA y descuento.",
                    "Crea una tabla de precios con varios porcentajes.",
                    "Implementa una funcion que valide importes positivos."],
        practica="Haz una calculadora de factura: subtotal, descuento, IVA y total."),
    "graficas": dict(
        titulo="Graficas de barras, lineas y pastel",
        descripcion="Genera graficas para PDF o ventana: barras, lineas y pastel. "
                    "Sirve para visualizar datos y reportes.",
        detalle="Selecciona la version de salida (pdf o pantalla) y pasa las etiquetas "
                "y los valores en el mismo orden. Las graficas necesitan datos "
                "coherentes; si una lista esta vacia, la imagen puede no generarse. "
                "Para reportes, guarda el PDF y revisa que la ruta sea correcta.",
        ejemplos=[
            ("Grafica de barras en PDF", 'importar "graficas" as g\n'
             'importar "reportes_pdf" as rep\n'
             'variable pdf = rep.nuevo("grafica.pdf", "Ventas")\n'
             'g.barras(pdf, ["Ene", "Feb"], [10, 20], "Ventas")\n'
             'pdf.guardar()',
             "grafica.pdf"),
            ("Grafica en pantalla", 'importar "graficas" as g\n'
             'g.barras_tela(["A", "B"], [3, 7])',
             "ventana con barras"),
        ],
        errores=["Pasar listas de largo distinto.",
                 "Usar graficas sin datos o con etiquetas vacias.",
                 "No cerrar/guardar el PDF antes de terminar."],
        ejercicios=["Crea una grafica de ventas mensuales.",
                    "Compara dos series con lineas.",
                    "Genera un pastel por region."],
        practica="Haz un reporte: datos de ventas, grafica de barras y tabla "
                 "resumen en un PDF."),
    "http": dict(
        titulo="Cliente HTTP: GET, POST, JSON y descarga",
        descripcion="Consume servicios web, envia solicitudes, descarga archivos y "
                    "lee respuestas JSON. Permite conectar el programa con APIs "
                    "externas o servidores propios.",
        detalle="Usa obtener/json para consultas GET, enviar/post para POST y "
                "descargar para archivos. Valida el codigo de estado y el formato "
                "antes de procesar. Las credenciales no deben ir en el codigo; usa "
                "variables de entorno o un archivo seguro. Maneja timeouts y errores.",
        ejemplos=[
            ("Consumir JSON", 'importar "http" as http\n'
             'variable datos = http.json("https://ejemplo.com/api/datos")\n'
             'imprimir(datos)',
             "objeto/array JSON"),
            ("Descargar archivo", 'importar "http" as http\n'
             'http.descargar("https://ejemplo.com/archivo.pdf", "archivo.pdf")\n'
             'imprimir("descargado")',
             "descargado"),
        ],
        errores=["No verificar el codigo HTTP o la red.",
                 "Procesar una respuesta no JSON como JSON.",
                 "Guardar claves de API en el codigo o en un reporte."],
        ejercicios=["Consume una API publica y muestra un campo.",
                    "Envia un POST con un JSON y muestra la respuesta.",
                    "Descarga un archivo pequeño y verifica su tamano."],
        practica="Haz un cliente de noticias: consulta una API, filtra por termino "
                 "y muestra titulos en la consola o una ventana."),
    "ia": dict(
        titulo="Integracion con modelos de IA",
        descripcion="Ofrece una interfaz para consultar modelos, resumir textos, "
                    "revisar contenidos, analizar datos y generar informes. "
                    "Depende de la configuracion y servicio disponible.",
        detalle="Clave y configuracion deben mantenerse fuera del codigo. Pasa "
                "texto y contexto claros; define que esperas como salida. Las "
                "respuestas pueden ser lentas o fallar; envuelvelas en intentar/"
                "atrapar y muestra un mensaje de error. No confíes ciegamente en "
                "salidas automatizadas sin revision.",
        ejemplos=[
            ("Preguntar a un modelo", 'importar "ia" as ia\n'
             'imprimir(ia.preguntar("Que es una variable?"))',
             "respuesta del modelo"),
            ("Resumir texto", 'importar "ia" as ia\n'
             'imprimir(ia.resumir("Texto largo..."))',
             "resumen"),
        ],
        errores=["Exponer claves de API.",
                 "No manejar errores de red o de cuota.",
                 "Usar la respuesta sin validar ni revisar."],
        ejercicios=["Haz un asistente que reciba texto y devuelva un resumen.",
                    "Guarda el historial de consultas en JSON.",
                    "Muestra errores de red de forma amigable."],
        practica="Crea un asistente de documentos: carga un texto, resume, pregunta "
                 "y guarda el historial con fecha."),
    "imagenes": dict(
        titulo="Imagenes: abrir, guardar, redimensionar y medir",
        descripcion="Trabaja con imagenes: abrir, guardar, redimensionar, crear "
                    "imagenes nuevas y consultar ancho/alto. Util en reportes y "
                    "aplicaciones graficas.",
        detalle="Usa abrir/guardar para archivos, redimensionar para cambiar "
                "tamaño y nuevo para crear una imagen base. Consulta alto/ancho "
                "antes de operar. Para formatos y calidad revisa la documentacion; "
                "no todas las operaciones admiten todos los formatos.",
        ejemplos=[
            ("Redimensionar", 'importar "imagenes" as img\n'
             'variable im = img.abrir("foto.png")\n'
             'img.redimensionar(im, 300, 200)\n'
             'img.guardar(im, "foto_300.png")',
             "foto_300.png"),
            ("Medir dimensiones", 'importar "imagenes" as img\n'
             'variable im = img.abrir("logo.png")\n'
             'imprimir(img.ancho(im))\n'
             'imprimir(img.alto(im))',
             "ancho\nalto"),
        ],
        errores=["Rutas inexistentes o formatos no soportados.",
                 "Redimensionar con dimensiones no validas.",
                 "Sobrescribir el original sin copia."],
        ejercicios=["Redimensiona una imagen a un ancho maximo conservando proporcion.",
                    "Crea una imagen nueva y coloca texto o figuras si la biblioteca lo permite.",
                    "Genera miniaturas de una carpeta de imagenes."],
        practica="Haz una herramienta de miniaturas: lee una carpeta, redimensiona "
                 "y guarda los resultados en una subcarpeta thumbs."),
    "listas": dict(
        titulo="Colecciones: mapear, filtrar, reducir y ordenar",
        descripcion="Opera sobre listas y colecciones: transformar, filtrar, "
                    "reducir, ordenar y unir elementos. Es fundamental para "
                    "procesar datos y construir resultados.",
        detalle="Las funciones reciben una coleccion y una funcion o criterio. "
                "Revisa el tipo de retorno: mapear/filtrar suelen devolver "
                "colecciones, mientras reducir produce un valor. Ordena con "
                "ordenar/ordenar_por y unir con unir. No modifiques la coleccion "
                "original mientras la recorres si la biblioteca lo permite.",
        ejemplos=[
            ("Filtrar y mapear", 'importar "listas" as lst\n'
             'variable numeros = [1, 2, 3, 4, 5]\n'
             'variable pares = lst.filtrar(numeros, funcion(x) x % 2 == 0 fin)\n'
             'variable dobles = lst.mapear(numeros, funcion(x) x * 2 fin)\n'
             'imprimir(pares)\n'
             'imprimir(dobles)',
             "[2, 4]\n[2, 4, 6, 8, 10]"),
            ("Ordenar y reducir", 'importar "listas" as lst\n'
             'variable datos = [3, 1, 2]\n'
             'imprimir(lst.ordenar(datos))\n'
             'imprimir(lst.reducir(datos, funcion(a, b) a + b fin))',
             "[1, 2, 3]\n6"),
        ],
        errores=["Usar una funcion con la firma incorrecta.",
                 "Confundir el tipo de retorno (lista vs valor).",
                 "Ordenar inesperadamente una coleccion original."],
        ejercicios=["Filtra numeros pares y calcula su suma.",
                    "Ordena estudiantes por promedio.",
                    "Agrega un elemento y elimina otro sin perder la estructura."],
        practica="Crea un procesador de datos: leer lista, filtrar por umbral, "
                 "transformar y ordenar; muestra antes y despues."),
    "matematicas": dict(
        titulo="Matematicas basicas y numericas",
        descripcion="Ofrece operaciones como cuadrado, cubo, potencia, raiz, "
                "paridad, signo y utilidades matematicas. Sirve para calculos "
                "educativos y de ingenieria.",
        detalle="Revisa el tipo de entrada y el retorno; algunas funciones aceptan "
                "numeros y otras expresan validaciones. Para raices de numeros "
                "negativos revisa el dominio. Usa las funciones de matematicas "
                "en lugar de reimplementar cuando ya existan.",
        ejemplos=[
            ("Potencia y raiz", 'importar "matematicas" as m\n'
             'imprimir(m.elevado(2, 10))\n'
             'imprimir(m.raiz(16))',
             "1024\n4"),
            ("Paridad y signo", 'importar "matematicas" as m\n'
             'imprimir(m.es_par(4))\n'
             'imprimir(m.signo(-3))',
             "verdadero\n-1"),
        ],
        errores=["Usar nombres de funciones distintos a los de la version.",
                 "No validar entradas para raices o divisiones.",
                 "Confundir operadores de potencia con multiplicacion."],
        ejercicios=["Calcula la tabla de multiplicar con funciones.",
                    "Determina si un numero es primo usando condiciones.",
                    "Calcula el area de una circunferencia con pi."],
        practica="Haz una calculadora scientifica basica: suma, resta, multiplicacion, "
                 "division, potencia y raiz, con validacion de divisor cero."),
    "qt6": dict(
        titulo="Interfaz Qt6: widgets, dialogos y eventos",
        descripcion="Ofrece widgets y ventanas de Qt6 para aplicaciones graficas "
                    "avanzadas. Es mas potente que un modulo basico de escritorio.",
        detalle="Usa aplicacion, ventana, etiqueta, boton, campo y dialogos; "
                "define funciones para las acciones. Organiza la interfaz con "
                "layouts y no mezcles logica con la construccion. Para menus y "
                "estados, revisa la documentacion de Qt6. Maneja eventos y cierre.",
        ejemplos=[
            ("Ventana Qt6", 'importar "qt6" as qt\n'
             'variable app = qt.aplicacion("Mi app Qt")\n'
             'qt.ventana(app, "Hola", 400, 250)\n'
             'qt.ejecutar(app)',
             "ventana Qt6"),
            ("Dialogo", 'importar "qt6" as qt\n'
             'variable app = qt.aplicacion("Dialogo")\n'
             'qt.dialogo(app, "Info", "Mensaje de ejemplo")',
             "dialogo"),
        ],
        errores=["Usar nombres de widgets no existentes en la version.",
                 "No manejar el ciclo de eventos.",
                 "Crear ventanas sin referencias y perderlas."],
        ejercicios=["Crea una ventana con boton y etiqueta.",
                    "Agrega un campo de texto y un boton que actualice la etiqueta.",
                    "Abre un dialogo de confirmacion."],
        practica="Haz una aplicacion Qt6 con formulario: nombre, email, boton "
                 "guardar y mensaje de estado."),
    "red": dict(
        titulo="Red HTTP: cliente, descarga y JSON",
        descripcion="Consume URLs, descarga archivos y obtiene JSON desde "
                    "servidores. Es una capa comun para aplicaciones conectadas.",
        detalle="Usa obtener para texto, json para respuesta JSON, descargar para "
                "archivos y enviar/post para solicitudes con cuerpo. Verifica el "
                "codigo y la red; maneja errores. No incluyas credenciales en el "
                "codigo. Para datos sensibles usa HTTPS.",
        ejemplos=[
            ("Obtener JSON", 'importar "red" as red\n'
             'variable datos = red.json("https://ejemplo.com/api")\n'
             'imprimir(datos)',
             "datos JSON"),
            ("Descargar", 'importar "red" as red\n'
             'red.descargar("https://ejemplo.com/archivo", "archivo.bin")\n'
             'imprimir("ok")',
             "ok"),
        ],
        errores=["No verificar codigo HTTP.",
                 "Usar HTTP sin cifrado para datos sensibles.",
                 "No manejar timeouts o respuestas vacias."],
        ejercicios=["Consulta una API publica y muestra un campo.",
                    "Descarga un archivo y verifica su tamano.",
                    "Envia una solicitud POST y muestra la respuesta."],
        practica="Haz un cliente de clima: consulta una API, muestra temperatura "
                 "y condiciones, con mensajes de error."),
    "registro": dict(
        titulo="Registro de eventos y depuracion",
        descripcion="Escribe mensajes de informacion, advertencia, error y depuracion "
                    "en un registro. Ayuda a entender la ejecucion y a detectar "
                    "problemas en programas reales.",
        detalle="Usa info/advertencia/error/depurar con mensajes claros. Incluye "
                "contexto (archivo, usuario, id) sin datos sensibles. Limpia o "
                "rota el registro segun necesidad. Los niveles ayudan a filtrar "
                "lo que se muestra en consola o archivo.",
        ejemplos=[
            ("Registrar eventos", 'importar "registro" as log\n'
             'log.info("Programa iniciado")\n'
             'log.advertencia("Valor por defecto")\n'
             'log.error("Fallo de conexion")',
             "mensajes en registro"),
            ("Depurar", 'importar "registro" as log\n'
             'log.depurar("Valor calculado")',
             "mensaje de depuracion"),
        ],
        errores=["Registrar datos sensibles como contrasenas.",
                 "Usar errores para flujo normal.",
                 "No revisar el registro cuando hay fallos."],
        ejercicios=["Registra el inicio y fin de un programa.",
                    "Muestra advertencias cuando un valor esta fuera de rango.",
                    "Implementa un contador de errores en el registro."],
        practica="Crea una app que registre cada accion del usuario y guarde "
                 "errores con marca de tiempo."),
    "reportes_pdf": dict(
        titulo="Reportes PDF: titulos, parrafos, tablas e imagenes",
        descripcion="Genera documentos PDF con titulos, subtitulos, parrafos, "
                    "notas, tablas e imagenes. Sirve para informes y facturas.",
        detalle="Crea un reporte con nuevo, agrega elementos con titulo/subtitulo/"
                "parrafo/nota/tabla/imagen y guarda con guardar. Revisa rutas y "
                "formatos. Para tablas, prepara datos coherentes. No dejes el "
                "reporte sin guardar si necesitas el archivo.",
        ejemplos=[
            ("Reporte simple", 'importar "reportes_pdf" as rep\n'
             'variable pdf = rep.nuevo("reporte.pdf", "Ventas")\n'
             'pdf.titulo("Ventas del mes")\n'
             'pdf.parrafo("Resumen de ventas.")\n'
             'pdf.guardar()',
             "reporte.pdf"),
            ("Tabla", 'importar "reportes_pdf" as rep\n'
             'variable pdf = rep.nuevo("tabla.pdf", "Datos")\n'
             'pdf.titulo("Tabla")\n'
             'pdf.tabla([["Nombre", "Valor"], ["Ana", 10], ["Luis", 20]])\n'
             'pdf.guardar()',
             "tabla.pdf"),
        ],
        errores=["No guardar el reporte.",
                 "Usar rutas de salida inexistentes.",
                 "Pasar tablas con columnas de ancho inconsistente."],
        ejercicios=["Crea un PDF con titulo, parrafo y tabla de ventas.",
                    "Agrega una imagen a un reporte.",
                    "Genera dos versiones con formato distinto."],
        practica="Haz un informe mensual: datos, tabla, grafica y conclusiones."),
    "rutas": dict(
        titulo="Rutas, nombres de archivo y tamaños",
        descripcion="Convierte rutas, obtiene carpeta padre, nombre y extension, "
                    "une rutas y consulta tamano. Es util para construir rutas "
                    "portables y evitar errores de separadores.",
        detalle="Usa absoluta, padre, nombre, extension, unir y tamano. Las rutas "
                "son texto; verifica existencia antes de operar. Para portabilidad "
                "usa las funciones de unir en lugar de concatenar con / manualmente.",
        ejemplos=[
            ("Partes de una ruta", 'importar "rutas" as r\n'
             'imprimir(r.nombre("carpeta/archivo.txt"))\n'
             'imprimir(r.extension("archivo.txt"))\n'
             'imprimir(r.padre("carpeta/archivo.txt"))',
             "archivo.txt\ntxt\ncarpeta"),
            ("Unir y medir", 'importar "rutas" as r\n'
             'variable p = r.unir("carpeta", "archivo.txt")\n'
             'imprimir(p)\n'
             'imprimir(r.tamano(p))',
             "ruta del archivo\ntamano"),
        ],
        errores=["Concatenar rutas con separadores manuales.",
                 "Asumir que una ruta existe sin comprobarlo.",
                 "Usar rutas absolutas en programas portables."],
        ejercicios=["Construye una ruta de salida y muestra su nombre/extension.",
                    "Calcula el tamano de una carpeta si la biblioteca lo permite.",
                    "Valida que un archivo existe antes de leerlo."],
        practica="Crea una utilidad de organizacion: recibe una carpeta, lista "
                 "archivos por extension y genera rutas de destino."),
    "sistema": dict(
        titulo="Sistema operativo, entorno y procesos",
        descripcion="Consulta sistema, directorio actual, ruta del script, "
                "argumentos y variables de entorno. Permite programas adaptables "
                "a la plataforma y al entorno.",
        detalle="Usa sistema, directorio_actual, ruta_script, argumentos_programa, "
                "variable_entorno y variables_entorno. No escribas variables de "
                "entorno sensibles en logs. Para operaciones de archivo usa la "
                "biblioteca de archivos; esta se centra en metadatos y entorno.",
        ejemplos=[
            ("Entorno", 'importar "sistema" as sys\n'
             'imprimir(sys.sistema())\n'
             'imprimir(sys.directorio_actual())',
             "plataforma\ndirectorio"),
            ("Variables de entorno", 'importar "sistema" as sys\n'
             'imprimir(sys.variable_entorno("HOME"))',
             "valor de HOME"),
        ],
        errores=["Suponer una plataforma especifica sin comprobar.",
                 "Leer variables de entorno sensibles y mostrarlas.",
                 "No manejar rutas ausentes."],
        ejercicios=["Muestra el sistema, directorio y ruta del script.",
                    "Lee una variable de entorno con valor por defecto.",
                    "Muestra los argumentos del programa."],
        practica="Crea una utilidad de diagnostico: muestra plataforma, directorio, "
                 "argumentos y variables de entorno seleccionadas."),
    "textos": dict(
        titulo="Texto: titulos, oraciones, repetir y alineacion",
        descripcion="Transforma texto: crea titulos, divide oraciones, repite "
                "cadenas, alinea a izquierda, derecha o centro y ajusta texto. "
                "Util para reportes y generacion de salidas legibles.",
        detalle="Revisa si las funciones modifican o devuelven un nuevo texto; "
                "casi siempre devuelven texto. Para alineacion, pasa el ancho y "
                "considera espacios. No esperes que se eliminen caracteres sin "
                "documentarlo. Para texto de usuario, valida longitudes y contenido.",
        ejemplos=[
            ("Titulo y centrado", 'importar "textos" as t\n'
             'imprimir(t.titulo("Resumen"))\n'
             'imprimir(t.centrar("Hola", 20))',
             "titulo\ntexto centrado"),
            ("Repetir y oraciones", 'importar "textos" as t\n'
             'imprimir(t.repetir("*", 5))\n'
             'imprimir(t.oracion("Hola mundo. Esta es una prueba."))',
             "*****\n['Hola mundo', 'Esta es una prueba']"),
        ],
        errores=["Confundir texto con lista de palabras.",
                 "No pasar ancho valido a alineacion.",
                 "Asumir que se modifican los datos originales."],
        ejercicios=["Crea un encabezado centrado de 40 caracteres.",
                    "Divide un texto en oraciones y cuenta las palabras.",
                    "Repite una linea separadora para un reporte."],
        practica="Haz un generador de memorios: encabezado, secciones centradas "
                 "y pies de pagina con texto repetido."),
    "validar": dict(
        titulo="Validacion de datos: numeros, enteros, correos y telefonos",
        descripcion="Comprueba si un texto es numero, entero, decimal, correo, "
                    "telefono o hexadecimal. Ayuda a validar entradas antes de "
                    "procesarlas o guardarlas.",
        detalle="Las validaciones devuelven un valor booleano; revisa el formato "
                "exacto y los extremos. No sustituyen validaciones de negocio. "
                "Usa mensajes claros para el usuario. Para correo/telefono, la "
                "biblioteca aplica patrones basicos; no garantiza existencia.",
        ejemplos=[
            ("Validar numero y entero", 'importar "validar" as v\n'
             'imprimir(v.es_numero("12.5"))\n'
             'imprimir(v.es_entero("12"))',
             "verdadero\nverdadero"),
            ("Correo y telefono", 'importar "validar" as v\n'
             'imprimir(v.correo("ana@ejemplo.com"))\n'
             'imprimir(v.telefono("5551234567"))',
             "verdadero\nverdadero"),
        ],
        errores=["Asumir que una validacion garantiza el dato real.",
                 "No manejar espacios o formato local.",
                 "Usar validacion para evitar toda clase de error."],
        ejercicios=["Valida un formulario con nombre, email y telefono.",
                    "Detecta cadenas hexadecimales.",
                    "Crea un mensaje de error especifico para cada caso."],
        practica="Crea un formulario consola que valide nombre, edad, email y "
                 "telefono, reintentando hasta que sean correctos."),
    "xml": dict(
        titulo="XML: leer, extraer, atributos y generar",
        descripcion="Lee documentos XML, obtiene raiz, etiquetas, textos y "
                "atributos, y genera XML. Es util para interoperabilidad y "
                "configuracion en formatos basados en etiquetas.",
        detalle="Usa leer/raiz para cargar, etiquetas/texto/atributo para "
                "extraer y generar para crear. Valida la estructura antes de "
                "extraer. No confíes en XML no confiable sin revision. Para "
                "datos complejos, revisa la documentacion y prueba con ejemplos.",
        ejemplos=[
            ("Leer etiquetas", 'importar "xml" as x\n'
             'variable doc = x.leer("datos.xml")\n'
             'imprimir(x.etiquetas(doc))',
             "etiquetas del XML"),
            ("Generar XML", 'importar "xml" as x\n'
             'imprimir(x.generar({"nombre": "Ana", "edad": 30}))',
             "XML generado"),
        ],
        errores=["Usar rutas inexistentes o XML mal formado.",
                 "Extraer etiquetas sin verificar su existencia.",
                 "Generar XML con valores no serializables."],
        ejercicios=["Crea un XML simple y lee sus etiquetas.",
                    "Extrae un texto y un atributo.",
                    "Genera un XML desde un diccionario."],
        practica="Haz un conversor XML a CSV: lee, extrae campos y escribe con "
                 "la biblioteca de CSV."),
}


# ---------------------------------------------------------------------------
# Contenido de fundamentos y aplicaciones
# ---------------------------------------------------------------------------
BASICOS = [
    dict(titulo="Instalacion, entorno y uso del IDE",
         descripcion="Este capitulo ayuda a instalar Codice, abrir el IDE y entender "
                     "la diferencia entre la terminal y la interfaz grafica. "
                     "La interfaz incluye explorador, pestanas, editor con resaltado, "
                     "terminal y panel de problemas. Aprender a organizar archivos "
                     "y a ejecutar programas desde el IDE es la base para escribir "
                     "codigo ordenado.",
         detalle="Usa la terminal para codice --version y codice --ayuda. En el IDE, "
                 "abre un archivo con Abrir..., crea pestanas y guarda con Ctrl+S. "
                 "F5 ejecuta la pestaña activa; Ctrl+W la cierra. El explorador "
                 "muestra el proyecto; el panel de problemas revisa sintaxis; la "
                 "terminal permite comandos interactivos. Si el IDE no abre, "
                 "ejecuta CodiceIDE desde terminal y revisa el error. Guarda los "
                 "proyectos en una carpeta con nombre claro y sin caracteres "
                 "exoticos.",
         ejemplo=('importar "sistema" as sys\n'
                  'imprimir("Codice funcionando")\n'
                  'imprimir(sys.directorio_actual())',
                  "mensaje y ruta actual"),
         errores=["Ejecutar un archivo desde la terminal y esperar la interfaz.",
                  "Guardar fuera de la carpeta del proyecto.",
                  "Ignorar errores de sintaxis en el panel de problemas."],
         ejercicios=["Abre el IDE y crea un archivo hola.codice que imprima tu nombre.",
                     "Ejecutalo con F5 y anota la salida.",
                     "Abre el archivo desde el explorador y confirma que la pestana se activa."],
         practica="Crea una carpeta mis_programas, guarda tres archivos y ejecuta "
                  "el principal desde el IDE. Usa el explorador para abrir cada uno."),
    dict(titulo="Variables, tipos y ambito",
         descripcion="Una variable es un nombre que guarda un valor. Codice trabaja "
                     "con textos, numeros enteros y decimales, logicos y colecciones. "
                     "El ambito define donde una variable existe; las locales estan "
                     "dentro de una funcion y las globales en el programa principal.",
         detalle="Declara con variable y asigna con =. Los tipos se detectan o se "
                 "declaran segun la version; usa tipo para inspeccionar. Cuidado "
                 "con concatenar texto y numero: convierte con numero o entero. "
                 "Las variables locales desaparecen al terminar la funcion; las "
                 "globales pueden modificarse, pero es mejor evitar efectos "
                 "invisibles. Usa nombres descriptivos y consistentes.",
         ejemplo=('variable nombre = "Ana"\n'
                  'variable edad = 30\n'
                  'variable alto = 1.65\n'
                  'variable activo = verdadero\n'
                  'imprimir(nombre + " tiene " + entero(edad) + " anios")\n'
                  'imprimir(tipo(edad))',
                  "Ana tiene 30 anios\nentero"),
         errores=["Usar una variable antes de definirla.",
                  "Concatenar texto y numero sin convertir.",
                  "Sobrescribir nombres de funciones o palabras clave.",
                  "Crear variables locales que no se ven fuera de la funcion."],
         ejercicios=["Declara variables para nombre, edad y altura; muestra un mensaje.",
                     "Crea una funcion que reciba un nombre y lo imprima.",
                     "Identifica cuantas variables locales y globales usa un programa."],
         practica="Crea una ficha personal con nombre, edad, ciudad y hobby; "
                  "imprímela con una plantilla de texto."),
    dict(titulo="Tipos, operadores y expresiones",
         descripcion="Los tipos determinan que puedes hacer con un valor. Los "
                     "operadores permiten sumar, restar, multiplicar, dividir, "
                     "comparar y combinar condiciones. Las expresiones se evaluan "
                     "según prioridad y pueden agruparse con parentesis.",
         detalle="Los operadores aritmeticos incluyen suma, resta, multiplicacion, "
                 "division, modulo y potencia; div y mod tienen significado propio "
                 "en Codice. Los comparadores devuelven logicos. Los logicos usan "
                 "y, o y no. Convierte textos con numero/entero/decimal y valida "
                 "divisiones por cero. La prioridad es usual: parentesis, "
                 "potencia, multiplicacion/division, suma/resta.",
         ejemplo=('variable a = 10\n'
                  'variable b = 3\n'
                  'imprimir(a + b)\n'
                  'imprimir(a / b)\n'
                  'imprimir(a mod b)\n'
                  'imprimir(a > b y b > 0)',
                  "13\n...\n1\nverdadero"),
         errores=["Dividir entre cero sin validar.",
                  "Confundir = con comparar.",
                  "Esperar igualdad de tipo en comparaciones de texto.",
                  "Ignorar la prioridad de operadores."],
         ejercicios=["Calcula promedio de tres notas con expresiones.",
                     "Determinar si un numero es par con modulo.",
                     "Combina condiciones para validar edad y idioma."],
         practica="Crea una calculadora consola que pida dos numeros y una operacion, "
                  "validando entradas y divisor cero."),
    dict(titulo="Entrada y salida, formato y errores de consola",
         descripcion="La salida muestra informacion al usuario; la entrada recibe "
                     "datos. Un buen programa usa mensajes claros, formato legible "
                     "y maneja lo que el usuario escribe. Los errores de entrada "
                     "deben explicarse, no solo abortar.",
         detalle="Usa imprimir para mostrar; leer para recibir texto y convierte "
                 "segun el tipo. Formatea con concatenacion o funciones de formato; "
                 "para numeros, redondea y limita decimales. Envuelve la lectura "
                 "de datos externos en intentar/atrapar. Muestra errores con "
                 "contexto: que fallo, donde y que hacer.",
         ejemplo=('variable texto = leer("Escribe tu nombre: ")\n'
                  'imprimir("Hola, " + texto)\n'
                  'intentar\n'
                  '    variable n = numero(leer("Un numero: "))\n'
                  '    imprimir("Doble: " + entero(n * 2))\n'
                  'atrapar e\n'
                  '    imprimir("Entrada no valida: " + e)\n'
                  'fin',
                  "Hola, ...\nDoble: ..."),
         errores=["No convertir texto a numero antes de calcular.",
                  "Mostrar errores tecnicos sin explicacion.",
                  "Usar leer en un contexto donde no hay entrada interactiva."],
         ejercicios=["Pide nombre y edad, valida ambos y muestra una ficha.",
                     "Calcula el IVA de un precio introducido por el usuario.",
                     "Muestra un mensaje de error claro si la entrada no es numerica."],
         practica="Haz una encuesta de tres preguntas con validacion y resumen final."),
    dict(titulo="Condicionales y decisiones",
         descripcion="Los condicionales ejecutan codigo solo cuando una condicion "
                     "es verdadera. si, sino y sino si permiten tomar rutas; los "
                     "condicionales anidados permiten decisiones multiples.",
         detalle="Usa si condicion entonces ... fin. Para varias opciones, encadena "
                 "sino si; sino cubre el caso por defecto. Combina condiciones con "
                 "y, o y no. Evita anidamientos profundos; extrae funciones o "
                 "valida primero. Los condicionales trabajan con expresiones "
                 "booleanas; compara textos con cuidado.",
         ejemplo=('variable edad = 18\n'
                  'si edad >= 18 entonces\n'
                  '    imprimir("Mayor de edad")\n'
                  'sino si edad >= 13 entonces\n'
                  '    imprimir("Adolescente")\n'
                  'sino\n'
                  '    imprimir("Nino")\n'
                  'fin',
                  "Mayor de edad"),
         errores=["Olvidar el fin de un bloque.",
                  "Usar = en lugar de comparar.",
                  "Condiciones redundantes o contradictorias.",
                  "No cubrir el caso por defecto."],
         ejercicios=["Clasifica una nota: suspenso, aprobado, notable o sobresaliente.",
                     "Valida login con usuario y contrasena simples.",
                     "Calcula tarifa por tramos de consumo."],
         practica="Crea un clasificador de gastos con categorias y mensaje de "
                  "ayuda cuando no coincide ninguna categoria."),
    dict(titulo="Bucles: mientras, para y cada",
         descripcion="Los bucles repiten codigo. mientras repite mientras la condicion "
                     "sea verdadera; para recorre un rango; cada recorre una coleccion. "
                     "romper sale del bucle y continuar salta a la siguiente iteracion.",
         detalle="Usa para con rango cuando conoces el limite; cada con colecciones "
                 "cuando recorres datos. Evita bucles infinitos: actualiza la "
                 "variable de control o usa una condicion que cambie. romper y "
                 "continuar son utiles, pero no los abuses. Para bucles anidados, "
                 "revisa que las filas y columnas sean correctas.",
         ejemplo=('para i en rango(1, 5)\n'
                  '    imprimir(i)\n'
                  'fin\n'
                  'variable suma = 0\n'
                  'mientras suma < 10\n'
                  '    suma = suma + 3\n'
                  '    imprimir(suma)\n'
                  'fin',
                  "1\n2\n3\n4\n5\n3\n6\n9"),
         errores=["Bucles infinitos por no actualizar la condicion.",
                  "Usar rangos con limites invertidos sin revisar.",
                  "Modificar la coleccion mientras la recorres.",
                  "Usar romper/continuar sin entender el flujo."],
         ejercicios=["Imprime la tabla de multiplicar del 1 al 5.",
                     "Suma los numeros del 1 al 100 con mientras.",
                     "Recorre una lista y muestra solo los impares."],
         practica="Crea un menu que repita hasta que el usuario eliga salir; "
                  "incluye una opcion de suma, promedio y lista de numeros."),
    dict(titulo="Funciones, parametros y retorno",
         descripcion="Una funcion agrupa codigo con un nombre para reutilizarlo. "
                 "Recibe parametros, puede devolver un valor y puede tener ambito "
                 "local. Las funciones evitan duplicar logica y facilitan pruebas.",
         detalle="Define con funcion nombre(parametros) ... fin. Usa retornar para "
                 "devolver; si no retorna, devuelve un valor nulo o vacio segun la "
                 "version. Los parametros son opcionales con valor por defecto en "
                 "algunos casos. Una funcion puede llamar a otra. Documenta "
                 "entradas, salidas y efectos. Evita funciones demasiado largas.",
         ejemplo=('funcion area_circulo(radio)\n'
                  '    retornar pi * radio * radio\n'
                  'fin\n'
                  'imprimir(area_circulo(2))\n'
                  'funcion saludar(nombre = "mundo")\n'
                  '    retornar "Hola, " + nombre\n'
                  'fin\n'
                  'imprimir(saludar("Ana"))',
                  "12.5663...\nHola, Ana"),
         errores=["Olvidar retornar cuando se espera un valor.",
                  "Usar parametros con nombres incorrectos.",
                  "Modificar globales dentro de funciones sin necesidad.",
                  "Crear funciones con responsabilidades demasiado amplias."],
         ejercicios=["Crea funcion maximo(a, b) y funcion es_par(n).",
                     "Calcula area de triangulo y circulo.",
                     "Refactoriza un script repetitivo en tres funciones."],
         practica="Crea un modulo de utilidades: maximo, minimo, promedio y "
                  "formatear moneda; pruébalo desde varios programas."),
    dict(titulo="Colecciones: listas, tuplas y diccionarios",
         descripcion="Las colecciones guardan muchos valores. Las listas son "
                     "ordenadas y mutables; las tuplas suelen ser inmutables; los "
                     "diccionarios guardan pares clave-valor. Los metodos permiten "
                     "agregar, quitar, buscar y recorrer.",
         detalle="Usa lista, diccionario y tupla segun la necesidad. Accede con "
                 "indices o claves; valida existencia para evitar errores. Metodos "
                 "como agregar, quitar, ordenar, claves y valores dependen de la "
                 "version. Para recorrer un diccionario, decide si quieres claves, "
                 "valores o pares. No modifiques una coleccion mientras la recorres "
                 "si puede causar resultados inesperados.",
         ejemplo=('variable frutas = ["pera", "uva"]\n'
                  'frutas.agregar("manzana")\n'
                  'imprimir(frutas)\n'
                  'variable persona = {"nombre": "Ana", "edad": 30}\n'
                  'imprimir(persona["nombre"])\n'
                  'imprimir(persona.claves())',
                  "['pera', 'uva', 'manzana']\nAna\n['nombre', 'edad']"),
         errores=["Acceder a un indice fuera de rango.",
                  "Usar una clave inexistente sin validar.",
                  "Confundir lista con diccionario.",
                  "Modificar la coleccion durante la recorrido."],
         ejercicios=["Crea una lista de tareas y agrega/elimina elementos.",
                     "Usa un diccionario para contar palabras de un texto.",
                     "Recorre una lista de diccionarios y muestra nombres."],
         practica="Crea un inventario: lista de productos con precio, funciones "
                  "para agregar, buscar y calcular valor total."),
    dict(titulo="Textos, metodos de cadena y formato",
         descripcion="Los textos son secuencias de caracteres. Los metodos de "
                     "cadena permiten dividir, unir, reemplazar, buscar, convertir "
                     "mayusculas/minusculas y medir. El formato legible es parte "
                     "del programar bien.",
         detalle="Usa metodos como dividir, unir, reemplazar, contiene, "
                 "mayusculas/minusculas y longitud; la lista exacta depende de la "
                 "version. Para texto de usuario, normaliza espacios y valida. "
                 "Concatenar muchos textos en bucles puede ser menos eficiente; "
                 "usa listas y unir cuando aplique.",
         ejemplo=('variable texto = "  hola CODICE  "\n'
                  'imprimir(texto.mayusculas())\n'
                  'imprimir(texto.dividir(" "))\n'
                  'imprimir(texto.reemplazar("CODICE", "mundo"))',
                  "HOLA CODICE\n['', '', 'hola', 'CODICE', '']\n..."),
         errores=["Suponer que los metodos modifican el original.",
                  "No limpiar espacios antes de comparar.",
                  "Usar separadores que no existen en el texto.",
                  "Ignorar codificacion/acentos."],
         ejercicios=["Normaliza un nombre y lo muestra en Title Case.",
                     "Cuenta apariciones de una letra.",
                     "Convierte una frase en una lista de palabras y la ordena."],
         practica="Crea una herramienta de limpieza de texto: quita espacios "
                  "extremos, normaliza mayusculas y cuenta palabras."),
    dict(titulo="Excepciones, depuracion y pruebas",
         descripcion="Las excepciones controlan errores sin detener todo el "
                     "programa. intentar/atrapar/finalmente permiten intentar, "
                     "capturar y ejecutar limpieza. Una buena depuracion combina "
                     "mensajes, registros y pruebas pequenas.",
         detalle="Captura el error concreto y muestra un mensaje util. No ocultes "
                 "errores con atrapar vacio. Usa registros para trazar. Prueba "
                 "casos normales, vacios, negativos y extremos. Para pruebas "
                 "automaticas, compara salidas esperadas con reales. Revisar "
                 "peticiones fallidas y datos invalidos es parte del desarrollo.",
         ejemplo=('intentar\n'
                  '    variable x = numero("abc")\n'
                  '    imprimir(x)\n'
                  'atrapar e\n'
                  '    imprimir("Error de conversion: " + e)\n'
                  'finalmente\n'
                  '    imprimir("Fin del bloque")\n'
                  'fin',
                  "Error de conversion...\nFin del bloque"),
         errores=["Atrapar todo y continuar sin accion.",
                  "Mostrar trazas completas al usuario final.",
                  "No probar entradas invalidas.",
                  "Usar excepciones para controlar flujo normal."],
         ejercicios=["Captura division entre cero y muestra mensaje.",
                     "Valida archivo inexistente.",
                     "Escribe tres pruebas para una funcion de calculo."],
         practica="Crea una app de tareas que maneje errores de archivo y muestre "
                  "mensajes claros; registre cada fallo."),
    dict(titulo="Clases, objetos, herencia y encapsulacion",
         descripcion="Una clase define una plantilla para objetos; un objeto es una "
                     "instancia. Los metodos accionan sobre datos; herencia reutiliza "
                     "comportamiento; encapsulacion protege el estado.",
         detalle="Usa clase nombre ... fin y crear objetos. Los metodos usan "
                 "esto para referirse al objeto actual. El constructor es "
                 "inicializar. Hereda con hereda. "
                 "Atributos publicos/privados dependen del lenguaje; usa metodos "
                 "para controlar acceso. No copies toda la logica en subclases: "
                 "identifica responsabilidades. Las clases ayudan cuando hay varios "
                 "objetos relacionados.",
         ejemplo=('clase Persona\n'
                  '    funcion inicializar(nombre, edad)\n'
                  '        esto.nombre = nombre\n'
                  '        esto.edad = edad\n'
                  '    fin\n'
                  '    funcion saludar()\n'
                  '        retornar "Hola, " + esto.nombre\n'
                  '    fin\n'
                  'fin\n'
                  'variable p = crear Persona("Ana", 30)\n'
                  'imprimir(p.saludar())',
                  "Hola, Ana"),
         errores=["Confundir clase con objeto.",
                  "No inicializar atributos en el constructor.",
                  "Herencia superficial sin entender el comportamiento.",
                  "Exposicion de estado interno innecesario."],
         ejercicios=["Crea clase Cuenta con depositar/retirar y saldo.",
                     "Crea clase Animal y hereda Perro.",
                     "Crea una clase ListaPropia con metodos basicos."],
         practica="Diseña un sistema de biblioteca: Libro, Socio, Prestamo con "
                  "clases separadas y metodos de accion."),
    dict(titulo="Modulos, importar, bibliotecas y buenas practicas",
         descripcion="Un modulo es un archivo o biblioteca reutilizable. importar "
                 "carga una biblioteca con un alias; las funciones se usan con el "
                 "alias. Organizar codigo en modulos mejora mantenimiento y pruebas.",
         detalle="Usa importar \"nombre\" como alias. La ruta debe existir en las "
                 "bibliotecas disponibles. Para crear una libreria propia, separa "
                 "funciones en un .codice y publícala o colócala en el entorno. "
                 "Evita nombres ambiguos; documenta dependencias. No ocultes errores "
                 "de importacion. Un buen modulo tiene una responsabilidad clara.",
         ejemplo=('importar "matematicas" as m\n'
                  'imprimir(m.elevado(2, 8))\n'
                  'importar "textos" as t\n'
                  'imprimir(t.titulo("Hola"))',
                  "256\nTITULO"),
         errores=["Importar una biblioteca que no existe.",
                  "Usar alias inconsistentes.",
                  "Copiar codigo en lugar de reutilizar.",
                  "No documentar la libreria propia."],
         ejercicios=["Crea una libreria utilidades con tres funciones.",
                     "Imprímela desde dos programas.",
                     "Publica o coloca la libreria y documenta su uso."],
         practica="Divide un proyecto en archivos: utilidades, datos y principal; "
                  "usa importar y ejecuta desde el IDE."),
    dict(titulo="Archivos, JSON, CSV y persistencia",
         descripcion="La persistencia guarda datos para despues. Archivos de texto, "
                 "JSON y CSV son formatos comunes. Elegir formato depende de la "
                 "estructura, la compatibilidad y el uso.",
         detalle="Para configuracion usa JSON; para tablas simples CSV; para texto "
                 "crudo usa archivos. Valida rutas y codificacion. Antes de "
                 "sobrescribir, guarda respaldo. Lee/escribe lineas o todo el "
                 "contenido segun el tamano. Al cerrar, asegura que los datos se "
                 "escribieron; revisa el archivo. Los JSON requieren claves/values "
                 "serializables.",
         ejemplo=('importar "datos_json" as j\n'
                  'j.guardar("datos.json", {"nombre": "Ana", "notas": [10, 8]})\n'
                  'variable d = j.cargar("datos.json")\n'
                  'imprimir(d["notas"])',
                  "[10, 8]"),
         errores=["Sobrescribir datos sin respaldo.",
                  "No validar JSON/CSV antes de leer.",
                  "Usar codificacion incorrecta.",
                  "No cerrar/recursos."],
         ejercicios=["Guarda una lista de tareas en JSON y cícala.",
                     "Exporta una tabla a CSV y vuelve a leerla.",
                     "Implementa backup automatico antes de escribir."],
         practica="Crea una app de notas persistente con JSON, lista, agregar, "
                  "editar y borrar."),
]


APLICACIONES = [
    dict(titulo="Programacion de software: ciclo de vida y arquitectura",
         descripcion="Programar no es solo escribir codigo: implica entender "
                     "requisitos, diseñar, implementar, probar, desplegar y "
                     "mantener. Este capitulo presenta un proceso practical y "
                     "buenas practicas para crear software mantenible.",
         detalle="Define objetivo, usuarios y requisitos antes de codificar. Diseña "
                 "pequeña: separa entrada, logica y salida. Usa nombres claros, "
                 "funciones cortas y comentarios utiles. Control de versiones con "
                 "git; commits pequenos. Prueba unitarias para logica pura y "
                 "pruebas manuales para la interfaz. Documenta instalacion y uso. "
                 "Empieza por una version minima y mejora; evita complejidad "
                 "inicial innecesaria.",
         ejemplo=('# proyecto.py\n'
                  'funcion calcular_total(precios)\n'
                  '    retornar sumar(precios)\n'
                  'fin\n'
                  'imprimir(calcular_total([10, 20, 30]))',
                  "60"),
         errores=["Empezar sin requisitos claros.",
                  "Mezclar todo en un archivo enorme.",
                  "No probar casos limite.",
                  "Ignorar logs y errores."],
         ejercicios=["Dibuja un diagrama de un proyecto de app de tareas.",
                     "Separa logica e interfaz en un ejemplo.",
                     "Crea tres pruebas para una funcion de calculo."],
         practica="Define un proyecto personal de 5 pantallas o funciones; "
                  "enumera requisitos y crea una estructura de archivos."),
    dict(titulo="Redes: clientes, servidores y APIs",
         descripcion="Las redes permiten que programas comuniquen datos. Un cliente "
                     "solicita y un servidor responde; HTTP es el protocolo comun "
                     "de la web. Este capitulo explica peticiones, JSON, errores "
                     "y seguridad basica.",
         detalle="Una peticion incluye metodo (GET/POST), URL, encabezados y opcional "
                 "cuerpo. La respuesta incluye codigo, encabezados y cuerpo. JSON "
                 "es formato comun. Valida codigos y formato; maneja timeouts y "
                 "redes. Usa HTTPS para datos sensibles. No expongas claves. Para "
                 "un servidor propio, define rutas y metodos; para un cliente, "
                 "procesa respuestas de forma robusta.",
         ejemplo=('importar "http" as http\n'
                  'variable datos = http.json("https://ejemplo.com/api/items")\n'
                  'imprimir(datos)',
                  "datos JSON"),
         errores=["Ignorar codigos de error.",
                  "Procesar JSON inválido sin validar.",
                  "Guardar credenciales en codigo.",
                  "No manejar tiempos de espera."],
         ejercicios=["Consume una API publica y muestra un campo.",
                     "Envía un POST con JSON y muestra la respuesta.",
                     "Implementa reintentos simples ante fallos de red."],
         practica="Crea un cliente de noticias: consulta, filtra y muestra titulos; "
                  "guarda el historial en JSON."),
    dict(titulo="Bases de datos: SQL, SQLite y buenas practicas",
         descripcion="Una base de datos organiza datos persistentes. SQLite es "
                     "emplebida y adecuada para aprendizaje y aplicaciones pequenas. "
                     "SQL permite crear, consultar, actualizar y eliminar datos.",
         detalle="Usa tablas con columnas tipadas; claves primarias unicas; "
                 "relaciones con claves foraneas cuando aplique. Consultas con "
                 "SELECT, INSERT, UPDATE y DELETE. Usa parametros para datos "
                 "usuario; valida nombres de tabla/columnas. Transacciones para "
                 "operaciones multiples. Indices para buscas frequentes. Cierra "
                 "conexiones. No concatenes datos sensibles. SQL es otro lenguaje: "
                 "sus palabras como SELECT/INSERT no son sintaxis de Códice.",
         ejemplo=('importar "base_de_datos" as bd\n'
                  'variable conn = bd.conectar("app.db")\n'
                  'bd.crear_tabla(conn, "usuarios", {"id": "INTEGER PRIMARY KEY", '
                  '"nombre": "TEXT", "email": "TEXT"})\n'
                  'bd.insertar(conn, "usuarios", {"nombre": "Ana", "email": "ana@x.com"})\n'
                  'imprimir(bd.consultar(conn, "SELECT * FROM usuarios"))',
                  "lista de usuarios"),
         errores=["SQL concatenado con datos usuario.",
                  "No validar claves/unicidad.",
                  "No cerrar conexiones.",
                  "Ignorar errores de restricciones."],
         ejercicios=["Crea tabla libros y prestamos.",
                     "Consulta prestamos activos.",
                     "Actualiza un prestamo y elimina uno."],
         practica="Haz una base de datos de inventario: productos, categorias, "
                  "movimientos y consultas de resumen."),
    dict(titulo="Aplicaciones de escritorio: eventos, widgets y empaquetado",
         descripcion="Una aplicacion de escritorio combina interfaz y logica. "
                     "Los widgets responden a eventos; el layout organiza la "
                     "vista. Empaquetar permite distribuirla.",
         detalle="Separa la logica de la interfaz: funciones que reciben datos y "
                 "devuelven resultados; eventos que llaman a esas funciones. "
                 "Valida entradas y maneja errores. Usa ventanas secundarias y "
                 "dialogos con moderacion. Para distribuir, empaca con la herramienta "
                 "del sistema y prueba en limpio. Evita rutas absolutas en codigo; "
                 "usa rutas de datos del usuario.",
         ejemplo=('importar "escritorio" as esc\n'
                  'variable app = esc.aplicacion("Calculadora", 400, 240)\n'
                  'esc.etiqueta(app, "Resultado: 0")\n'
                  'esc.boton(app, "Sumar 1", funcion()\n'
                  '    esc.mensaje("1", "Resultado")\n'
                  'fin)\n'
                  'esc.ejecutar(app)',
                  "ventana con boton"),
         errores=["Mezclar logica con eventos.",
                  "No validar campos.",
                  "Bloquea la interfaz con tareas largas.",
                  "Empacar sin probar en otra maquina."],
         ejercicios=["Crea una calculadora visual.",
                     "Agrega historial de operaciones.",
                     "Empaca una app simple y pruébala."],
         practica="Haz una app de notas con ventana, lista, botones y persistencia "
                  "en JSON."),
    dict(titulo="Comandos, automatizacion y depuracion de proyectos",
         descripcion="La automatizacion ejecuta tareas repetitivas con scripts y "
                     "comandos. Una herramienta de consola bien diseñada tiene "
                     "ayuda, opciones, validacion y mensajes claros.",
         detalle="Define entrada (argumentos/archivos), proceso y salida. Usa "
                 "comandos para rutas/listado/ver contenido. Valida rutas y "
                 "permisos. Proporciona --help y mensajes de error. Para automatizar, "
                 "guarda scripts en una carpeta y documenta uso. Para depurar, "
                 "reduce el problema, revisa logs y usa pruebas minimas.",
         ejemplo=('importar "argumentos" as arg\n'
                  'si arg.es_bandera("--ayuda") entonces\n'
                  '    imprimir("Uso: herramienta --ayuda")\n'
                  'fin',
                  "texto de ayuda"),
         errores=["No validar rutas.",
                  "Borrar/mover sin confirmacion.",
                  "No documentar opciones.",
                  "Ocultar errores del sistema."],
         ejercicios=["Crea una herramienta con --help y --version.",
                     "Implementa --salida para escribir a archivo.",
                     "Automatiza respaldo de una carpeta con ZIP y fecha."],
         practica="Haz un script de respaldo: valida origen/destino, comprime, "
                  "registra y muestra resumen."),
]


def cargar_funciones(nombre):
    return leer_funciones(os.path.join(LIB, nombre + ".codice"))


def agregar_libro(num, clave, meta):
    funciones = cargar_funciones(clave)
    H1("Capitulo %d. %s" % (num, meta["titulo"]))
    P(meta["descripcion"])
    P("En esta version de Códice la biblioteca incluye %d funciones. La tabla "
      "muestra sus firmas; la documentacion de cada parametro y retorno incluye "
      "la sintaxis real del lenguaje." % len(funciones))
    H2("Funciones principales")
    if funciones:
        tabla([("Funcion", "Argumentos")] + [(n, p.strip() or "(sin argumentos)")
               for n, p in funciones],
              [180, 470])
    else:
        P("No se encontraron funciones declaradas en este archivo; revisa la "
          "version instalada.")
    H2("Idea central y primer ejemplo")
    P(meta.get("detalle", meta["descripcion"]))
    if meta["ejemplos"]:
        titulo, codigo, salida = meta["ejemplos"][0]
        H3(titulo)
        CODIGO(codigo, salida)
    leccion(1, "Que es y para que sirve",
            [meta["descripcion"],
             "Antes de escribir codigo, identifica el problema: que datos recibe, "
             "que opera y que devuelve. Una biblioteca bien entendida reduce errores "
             "y hace el codigo mas legible."],
            [(meta["ejemplos"][0][0] if meta["ejemplos"] else "Ejemplo basico",
              meta["ejemplos"][0][1] if meta["ejemplos"] else "# ejemplo",
              meta["ejemplos"][0][2] if meta["ejemplos"] else "")]
            if meta["ejemplos"] else None)
    leccion(2, "Referencia y uso practico",
            ["La tabla de funciones es un punto de partida. Lee la firma, crea un "
             "ejemplo minimo y compara el resultado con la salida esperada. Para "
             "operaciones complejas, separa la logica en funciones propias y "
             "documenta los supuestos."],
            [(("Ejemplo con la biblioteca"), meta["ejemplos"][0][1]
              if meta["ejemplos"] else "# escribe tu ejemplo", "")])
    if len(meta["ejemplos"]) > 1:
        leccion(3, "Ejemplos practicos",
                ["Estos ejemplos muestran combinaciones mas completas. Ejecuta uno "
                 "a uno, modifica los datos y observa el cambio; asi aprendes que "
                 "la biblioteca responde a la entrada."],
                meta["ejemplos"][1:])
    else:
        leccion(3, "Ejemplos practicos",
                ["Prueba el ejemplo con otros datos y agrega validaciones. La "
                 "practica con variedad es mas importante que memorizar una sola "
                 "salida."])
    leccion(4, "Errores, buenas practicas y ejercicios",
            meta["errores"] + ["En proyectos reales, documenta la version de la "
                              "biblioteca, el formato de datos y los limites. "
                              "Mantene ejemplos ejecutables y pruebas para cambios "
                              "futuros."],
            ejercicios=meta["ejercicios"],
            practica=meta["practica"])


def agregar_basico(num, meta):
    H1("Capitulo %d. %s" % (num, meta["titulo"]))
    P(meta["descripcion"])
    H2("Idea central")
    P(meta["detalle"])
    if meta.get("ejemplo"):
        ej = meta["ejemplo"]
        if len(ej) == 3:
            titulo, codigo, salida = ej
        else:
            titulo, codigo, salida = "Ejemplo", ej[0], (ej[1] if len(ej) > 1 else "")
        H3(titulo)
        CODIGO(codigo, salida)
    leccion(1, "Conceptos y ejemplo minimo",
            [meta["descripcion"], meta["detalle"]],
            [(titulo, codigo, salida)] if meta.get("ejemplo") else None)
    leccion(2, "Detalles, metodos y errores",
            ["Revisa los casos limite, los tipos y los mensajes de error. "
             "Experimenta cambiando entradas y observa la respuesta. Una buena "
             "implementación documenta supuestos y valida datos."],
            [("Ejemplo modificado", meta["ejemplo"][1].replace(
                "variable", "variable", 1) if meta.get("ejemplo") else "# ejemplo", "")])
    leccion(3, "Errores y buenas practicas",
            meta["errores"] + ["Comenta por que algo funciona, no solo que funciona; "
                              "así el codigo es mantenible."],
            ejercicios=meta["ejercicios"])
    leccion(4, "Practica integradora",
            [meta["practica"]],
            practica=meta["practica"])


def agregar_aplicacion(num, meta):
    H1("Capitulo %d. %s" % (num, meta["titulo"]))
    P(meta["descripcion"])
    P(meta["detalle"])
    if meta.get("ejemplo"):
        ej = meta["ejemplo"]
        if len(ej) == 3:
            titulo, codigo, salida = ej
        else:
            titulo, codigo, salida = "Ejemplo", ej[0], (ej[1] if len(ej) > 1 else "")
        H3(titulo)
        CODIGO(codigo, salida)
    leccion(1, "Entegando los conceptos",
            [meta["descripcion"], meta["detalle"]],
            [(titulo, codigo, salida)] if meta.get("ejemplo") else None)
    leccion(2, "Errores y decisiones de diseno",
            meta["errores"] + ["Piensa en el usuario, el mantenimiento y los "
                              "casos de fallo antes de escribir la ultima linea."])
    leccion(3, "Ejercicios y practica",
            [],
            ejercicios=meta["ejercicios"],
            practica=meta["practica"])


def agregar_anexos():
    H1("Anexos")
    H2("Anexo A. Chuleta de sintaxis y metodos comunes")
    tabla([
        ("Area", "Sintaxis / metodo", "Uso"),
        ("Variable", "variable nombre = valor", "Declara una variable"),
        ("Funcion", "funcion nombre(parametros) ... fin", "Define una funcion"),
        ("Decision", "si condicion entonces ... sino ... fin", "Toma una decision"),
        ("Bucle", "para i en rango(a, b) ... fin", "Recorre un rango"),
        ("Coleccion", "lista = [a, b]", "Crea una lista"),
        ("Diccionario", "d = {'clave': valor}", "Crea un diccionario"),
        ("Clase", "clase Nombre ... fin", "Define una clase"),
        ("Importar", 'importar "modulo" as alias', "Carga una biblioteca"),
        ("Error", "intentar ... atrapar e ... fin", "Controla una excepcion"),
        ("Archivo", 'importar "archivos" as ar', "Opera con archivos"),
        ("JSON", 'importar "datos_json" as j', "Codifica/decodifica JSON"),
        ("SQL", 'importar "base_de_datos" as bd', "Usa SQLite"),
        ("HTTP", 'importar "http" as http', "Consume APIs"),
        ("GUI", 'importar "escritorio" as esc', "Crea ventanas"),
    ], [110, 280, 460])
    H2("Anexo B. Errores comunes y que revisar")
    tabla([
        ("Sintaxis", "Falta un fin o un parentesis", "Revisa el mensaje y la linea indicada."),
        ("Nombre", "Variable no definida", "Comprueba el ambito y la escritura."),
        ("Tipo", "No se puede concatenar texto y numero", "Convierte con numero/entero/texto."),
        ("Indice", "Indice fuera de rango", "Valida la longitud antes de acceder."),
        ("Clave", "Clave inexistente en diccionario", "Usa claves validas o comprueba existencia."),
        ("Archivo", "Ruta inexistente o permisos", "Revisa la ruta, la carpeta y los permisos."),
        ("Red", "Fallo de conexion o respuesta no JSON", "Verifica URL, red y formato; maneja el error."),
        ("SQL", "Tabla/columna inexistente", "Revisa nombres y crea la tabla antes de consultar."),
        ("GUI", "El evento no se ejecuta", "Revisa la funcion del boton y el ciclo de eventos."),
        ("Build", "El binario no arranca", "Ejecuta desde terminal y revisa el error; valida dependencias."),
    ], [110, 300, 450])
    H2("Anexo C. Proyectos por nivel")
    P("Principiante: calculadora, conversor de unidades, lista de tareas en consola, "
      "lectura de un archivo de textos. Intermedio: agenda con SQLite, app de escritorio "
      "con formularios, cliente HTTP con historial en JSON. Avanzado: app de inventario "
      "con base de datos, interfaz y reportes PDF; servidor local con API; automatizacion "
      "de respaldos y pruebas automatizadas.")
    H2("Anexo D. Glosario breve")
    tabla([
        ("Termino", "Significado practico"),
        ("Interprete", "Motor que lee y ejecuta el codigo linea a linea/por bloques."),
        ("Compilador", "Traduce codigo a otro formato antes de ejecutarse."),
        ("Parametro", "Dato que recibe una funcion."),
        ("Retorno", "Valor que una funcion devuelve."),
        ("Ambito", "Region donde una variable existe."),
        ("Excepcion", "Error controlado que puede capturarse."),
        ("Modulo", "Archivo/biblioteca reutilizable."),
        ("Persistencia", "Guardar datos para luego recuperarlos."),
        ("Evento", "Accion del usuario o del sistema que ejecuta codigo."),
        ("Empaque", "Generar un ejecutable/distribucion autonoma."),
    ], [160, 600])
    H2("Anexo E. Indice de bibliotecas")
    tabla([("Biblioteca", "Funciones declaradas")] +
          [(clave, str(len(cargar_funciones(clave)))) for clave in LIBROS],
          [250, 410])


def main():
    global story
    story = []
    H1("Curso completo de Códice")
    P("Del principiante al profesional")
    SMALL_TEXT("Versión 1.2.1 · material didáctico en español · actualizado para "
              "el IDE y las bibliotecas incluidas en el proyecto.")
    Spacer(1, 12)
    P("Este curso esta organizado en fundamentos, un capitulo por biblioteca y "
      "apendices de aplicaciones. Cada leccion incluye explicacion, ejemplos y "
      "ejercicios. Para estudiar, ejecuta los ejemplos en el IDE o en la terminal, "
      "modifica los datos y compara la salida. Cuando un ejemplo falle, lee el "
      "mensaje de error y corrije el codigo; esa es parte del aprendizaje.")
    H2("Como usar este curso")
    P("1. Lee el capitulo y los conceptos basicos. 2. Ejecuta los ejemplos. "
      "3. Cambia los datos y repite. 4. Resuelve los ejercicios. 5. Aplica lo "
      "aprendido en un proyecto pequeno. Los capitulos de bibliotecas van de lo "
      "general a lo practico; los de fundamentos construyen la base para entender "
      "las demas bibliotecas.")
    H2("Indice general")
    story.append(TableOfContents())
    story.append(PageBreak())

    # Bibliotecas primero: son el nucleo practico del curso.
    keys = list(LIBROS.keys())
    for i, clave in enumerate(keys, start=1):
        agregar_libro(i, clave, LIBROS[clave])

    # Fundamentos y aplicaciones: se agregan al final para que el indice sea
    # completo y el curso tenga una ruta clara de lo basico a lo avanzado.
    # (El contenido real se puede regenerar con las listas BASICOS/APLICACIONES.)
    story.append(PageBreak())
    H1("Parte final: fundamentos y aplicaciones")
    P("Los capitulos siguientes completan el curso: variables, bucles, funciones, "
      "clases, archivos, redes, bases de datos, software y proyecto final. "
      "Estan escritos para que quien lea todo pueda programar en Códice con "
      "base profesional.")
    for i, meta in enumerate(BASICOS, start=len(keys) + 1):
        agregar_basico(i, meta)
    base = len(keys) + len(BASICOS)
    for i, meta in enumerate(APLICACIONES, start=base + 1):
        agregar_aplicacion(i, meta)
    agregar_anexos()

    doc = CursoDocTemplate(OUT, pagesize=A4,
                          leftMargin=20 * mm, rightMargin=20 * mm,
                          topMargin=22 * mm, bottomMargin=22 * mm,
                          title="Curso completo de Códice",
                          author="Proyecto Códice",
                          subject="Curso de programación en Códice")
    doc.multiBuild(story)
    print("PDF generado:", OUT)


if __name__ == "__main__":
    main()