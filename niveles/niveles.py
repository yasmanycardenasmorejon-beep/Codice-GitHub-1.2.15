# -*- coding: utf-8 -*-
"""Niveles del juego del intérprete Codice.

Cada nivel define un desafío que el jugador resuelve escribiendo código en
Códice (todas las palabras en español). El campo `verificar` es una
función (codigo, salida, arena) -> (ok: bool, feedback: str).

Los niveles que generan archivos, bases de datos o reportes usan el
argumento `arena`: la carpeta de trabajo del nivel (lo que devuelve
ruta_actual() al ejecutar el código), por lo que todos los archivos
quedan aislados y se pueden revisar después.
"""

import os
import json
import sqlite3

def _saludo(codigo, salida, arena):
    return ("Hola" in salida and "Códice" in salida), \
        "Di un saludo que empiece por 'Hola' y mencione 'Códice'."

def _andenes(codigo, salida, arena):
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]
    bucles = ("mientras" in codigo) or ("para" in codigo)
    esperado = [str(i) for i in range(1, 11)]
    if bucles and lineas == esperado:
        return True, "¡Los andenes se cuentan con precisión! Usaste un bucle."
    if not bucles:
        return False, "Necesitas usar un bucle 'mientras' o 'para'."
    return False, "Los números deben ser 1, 2, 3, ..., 10, uno por línea."

def _saltos(codigo, salida, arena):
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]
    if "continuar" not in codigo and "romper" not in codigo:
        return False, "Necesitas 'romper' o 'continuar' dentro de un bucle."
    if lineas != ["1", "3", "5", "7", "9"]:
        return False, "El resultado debe ser: 1 3 5 7 9."
    return True, "¡El ciprés resiste y sale solo lo impar! (romper/continuar)"

def _operadores(codigo, salida, arena):
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]
    if "div" not in codigo and "//" not in codigo:
        return False, "Comprueba el operador div (división entera)."
    if lineas != ["15", "10", "5"]:
        return False, "El resultado debe ser: 15 10 5."
    return True, "¡Las escaleras están perfectas! (operadores)"

def _contrasena(codigo, salida, arena):
    if "leer" not in codigo:
        return False, "Necesitas usar 'leer' para capturar la contraseña."
    if "Válida" not in salida:
        return False, "La contraseña segura debe mostrar 'Válida'."
    return True, "¡La contraseña pasó la prueba de la seguridad! (hacking ético)"

def _escaner(codigo, salida, arena):
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]
    if "mientras" not in codigo and "para" not in codigo and "cada" not in codigo:
        return False, "Necesitas un bucle para revisar los puertos."
    if not any("puerto" in l.lower() for l in lineas):
        return False, "Debes indicar en la salida qué puertos revisaste."
    return True, "¡Escaner educativo, sin hacerse daño! (hacking ético)"

def _señales(codigo, salida, arena):
    hay_metodo = ("contiene" in codigo) or ("indice" in codigo) or ("sin_repetidos" in codigo)
    if not hay_metodo:
        return False, "Usa un método de lista (contiene, indice, etc.) para encontrar el dato."
    if "encontrado" not in salida.lower() and "no encontrado" not in salida.lower():
        return False, "La búsqueda debe mostrar si el premio está disponible."
    return True, "¡La huella de los datos se encontró! (arrays)"

def _calculadora(codigo, salida, arena):
    if "funcion" not in codigo.lower():
        return False, "Crea una función 'funcion' para la calculadora."
    if not any(x in salida for x in ["20", "40", "50"]):
        return False, "La calculadora debe mostrar un resultado numérico."
    return True, "¡La máquina de los números funciona! (consola)"

def _agenda(codigo, salida, arena):
    ruta = os.path.join(arena, "agenda.json")
    if not os.path.isfile(ruta):
        return False, "Guarda la agenda en 'agenda.json' con 'escribir_archivo'."
    try:
        with open(ruta, encoding="utf-8") as f:
            data = json.load(f)
        ok = isinstance(data, list) and len(data) >= 2
    except Exception:
        ok = False
    if not ok:
        return False, "agenda.json no tiene el formato correcto (lista con al menos 2 personas)."
    return True, "¡La agenda se guardó y está lista! (archivos + JSON)"

def _biblioteca(codigo, salida, arena):
    ruta = os.path.join(arena, "biblioteca.db")
    if not os.path.isfile(ruta):
        return False, "No se creó la base de datos biblioteca.db."
    try:
        conn = sqlite3.connect(ruta)
        filas = conn.execute("SELECT COUNT(*) FROM libros").fetchone()[0]
        conn.close()
        if filas < 2:
            return False, "La tabla 'libros' debe tener al menos 2 registros."
    except Exception as e:
        return False, "No se pudo leer la tabla libros: %s" % e
    return True, "¡La biblioteca digital guardó sus libros! (base de datos)"

def _facturas(codigo, salida, arena):
    ruta = os.path.join(arena, "facturas.db")
    if not os.path.isfile(ruta):
        return False, "No se creó la base de datos facturas.db."
    try:
        conn = sqlite3.connect(ruta)
        n = conn.execute("SELECT COUNT(*) FROM ventas").fetchone()[0]
        conn.close()
        if n < 2:
            return False, "La tabla 'ventas' debe tener al menos 2 registros."
    except Exception as e:
        return False, "Error de transacción: %s" % e
    return True, "¡Las facturas se registraron y se confirmaron! (base de datos)"

def _reporte(codigo, salida, arena):
    ruta = os.path.join(arena, "reporte.pdf")
    if not os.path.isfile(ruta):
        return False, "No se generó el reporte en 'reporte.pdf'."
    tam = os.path.getsize(ruta)
    if tam < 1000:
        return False, "El reporte parece incompleto. ¡Completa título y datos!"
    return True, "¡El informe PDF está listo para entregar! (reportes)"

def _mensajero(codigo, salida, arena):
    hay_download = "red_descargar" in codigo
    hay_guardar = "combinar_ruta" in codigo and "ruta_actual" in codigo
    hay_leer = "leer_archivo" in codigo
    if not (hay_download and hay_guardar and hay_leer):
        return False, "Usa red_descargar + combinar_ruta + leer_archivo."
    return True, "¡El mensajero de la red está listo! (redes)"

def _escritorio(codigo, salida, arena):
    hay_ventana = "gui_ventana" in codigo
    hay_etiqueta = "gui_etiqueta" in codigo
    hay_boton = "gui_boton" in codigo
    hay_mensaje = "gui_mensaje" in codigo
    if not hay_ventana:
        return False, "Crea una ventana con 'gui_ventana'."
    if not hay_etiqueta:
        return False, "Añade una etiqueta con 'gui_etiqueta'."
    if not hay_boton:
        return False, "Añade un botón con 'gui_boton'."
    if not hay_mensaje:
        return False, "El botón debe llamar a 'gui_mensaje'."
    return True, "¡La app de escritorio está lista! (escritorio)"

NIVELES = [
    dict(id="la_bienvenida", nombre="El mestra de la terminal", tematica="Fundamentos",
         dificultad="1", historia="Un día, el santo de la terminal te desafía a saludar al mundo.",
         enunciado="Escribe un programa que imprima un saludo que empiece por 'Hola' y mencione 'Códice'.",
         template='imprimir("Hola, Códice!")',
         verificar=_saludo, exito="¡Saludo recibido! Eres mestra de la terminal."),
    dict(id="los_andenes", nombre="El vetiver de los andenes", tematica="Bucles",
         dificultad="2", historia="Los andenes de la sierra deben contarse con un bucle.",
         enunciado="Usa un bucle 'mientras' o 'para' para imprimir los números del 1 al 10, uno por línea.",
         template="variable i = 1\nmientras i <= 10\n    imprimir(i)\n    i = i + 1\nfin",
         verificar=_andenes, exito="¡Los andenes se cuentan con precisión! (bucles)"),
    dict(id="saltos", nombre="El salto del ciprés", tematica="Bucles",
         dificultad="2", historia="El ciprés resiste el viento. Salta los pares.",
         enunciado="Haz que el bucle imprima solo los impares 1, 3, 5, 7, 9. Usa 'continuar' para saltar los pares.",
         template="variable i = 0\nmientras i < 10\n    i = i + 1\n    si i % 2 == 0\n        continuar\n    fin\n    imprimir(i)\nfin",
         verificar=_saltos, exito="¡El ciprés resiste y sale solo lo impar! (romper/continuar)"),
    dict(id="los_operadores", nombre="La escalera de los números", tematica="Operadores",
         dificultad="2", historia="Las escaleras se miden con operadores.",
         enunciado="Cada línea debe usar un operador: suma, resta y la división entera 'div'.",
         template="variable a = 8 + 7\nvariable b = a - 5\nvariable c = b div 2\nimprimir(a)\nimprimir(b)\nimprimir(c)",
         verificar=_operadores, exito="¡Las escaleras están perfectas! (operadores)"),
    dict(id="contrasena", nombre="El puente de la contraseña", tematica="Hacking ético",
         dificultad="3", historia="Un puente exige una palabra de paso segura.",
         enunciado="Pide una contraseña con 'leer'. Debe tener 10+ caracteres y TODAS las letras en MAYÚSCULA, más un símbolo '$'. Muestra 'Válida' o 'Inválida'.",
         template="""variable pass = leer("Escribe tu contraseña: ")
variable ok = falso
si pass.longitud() >= 10 y pass.contiene("$") y pass.es_mayusculas()
    ok = verdadero
fin
si ok
    imprimir("Válida")
sino
    imprimir("Inválida")
fin
""",
entrada="CODI123456$$",
verificar=_contrasena, exito="¡La contraseña pasó la prueba de la seguridad! (hacking ético)"),
    dict(id="escaner", nombre="La mira del mapa", tematica="Hacking ético",
         dificultad="2", historia="Un mapa no es un lugar. Escanea sin dañar.",
         enunciado="Supón que revisas 3 puertos. Usa un bucle para cada uno e imprime si está abierto o cerrado.",
         template="variable puertos = [21, 22, 80]\nvariable i = 0\nmientras i < longitud(puertos)\n    imprimir(\"Revisando puerto \" + texto(puertos[i]) + \" ...\")\n    i = i + 1\nfin",
         verificar=_escaner, exito="¡Escaner educativo, sin hacerse daño! (hacking ético)"),
    dict(id="la_banqueta", nombre="La banqueta de los datos", tematica="Arrays",
         dificultad="2", historia="Los datos de la banqueta se buscan con rapidez.",
         enunciado="Crea una lista con premios. Usa 'contiene' para averiguar si hay un premio disponible. Imprime el resultado.",
         template="""variable premios = [100, 0, 50, 0]
         variable jugador = leer("Tu apuesta: ")
         variable hay = premios.contiene(numero(jugador))
         si hay
         imprimir("¡Encontrado!")
         sino
         imprimir("No encontrado.")
         fin
         """,
         entrada="100",
         verificar=_señales, exito="¡La huella de los datos se encontró! (arrays)"),
    dict(id="calculadora", nombre="La máquina de los números", tematica="Aplicación de consola",
         dificultad="3", historia="Una calculadora hecha de Códice.",
         enunciado="Crea una calculadora de consola: una función 'calcula' con suma, y un menú para elegir al usuario.",
         template="funcion calcula(a, b)\n    imprimir(texto(a) + \" + \" + texto(b) + \" = \" + texto(a + b))\nfin\n\ncalcula(12, 8)\n",
         verificar=_calculadora, exito="¡La máquina de los números funciona! (consola)"),
    dict(id="la_agenda", nombre="El librillo de la agenda", tematica="Archivos",
         dificultad="3", historia="La agenda necesita guardarse.",
         enunciado="Guarda tu agenda con 2 personas en un archivo 'agenda.json' usando 'escribir_archivo' y 'json_codificar'.",
         template="variable agenda = [{\"nombre\":\"Ana\",\"telefono\":\"5551\"},{\"nombre\":\"Luis\",\"telefono\":\"5552\"}]\nvariable texto = json_codificar(agenda)\nescribir_archivo(combinar_ruta(ruta_actual(), \"agenda.json\"), texto)\nimprimir(\"Agenda guardada.\")\n",
         verificar=_agenda, exito="¡La agenda se guardó y está lista! (archivos + JSON)"),
    dict(id="biblioteca", nombre="El armazón de la biblioteca", tematica="Base de datos",
         dificultad="3", historia="Una biblioteca digital en SQLite.",
         enunciado="Conecta a SQLite, crea la tabla 'libros' (id, titulo), inserta 2 libros, consulta e imprime.",
         template="variable bd = sql_conectar(combinar_ruta(ruta_actual(), \"biblioteca.db\"))\nsql_ejecutar(bd, \"CREATE TABLE IF NOT EXISTS libros (id INTEGER PRIMARY KEY, titulo TEXT)\")\nsql_ejecutar(bd, \"INSERT INTO libros (titulo) VALUES ('Códice')\")\nsql_ejecutar(bd, \"INSERT INTO libros (titulo) VALUES ('Base de datos')\")\nvariable filas = sql_consultar(bd, \"SELECT * FROM libros\")\nimprimir(\"Libros: \" + texto(filas))\n",
         verificar=_biblioteca, exito="¡La biblioteca digital guardó sus libros! (base de datos)"),
    dict(id="facturas", nombre="El balance de los comercios", tematica="Base de datos",
         dificultad="3", historia="Las facturas se confirma con transacciones.",
         enunciado="Crea la tabla 'ventas' (id, producto, precio), inserta dos filas y envuelve en transacción (sql_comenzar / sql_confirmar).",
         template="variable bd = sql_conectar(combinar_ruta(ruta_actual(), \"facturas.db\"))\nsql_ejecutar(bd, \"CREATE TABLE IF NOT EXISTS ventas (id INTEGER PRIMARY KEY, producto TEXT, precio REAL)\")\nsql_comenzar(bd)\nsql_ejecutar(bd, \"INSERT INTO ventas (producto, precio) VALUES ('Pan', 12)\")\nsql_ejecutar(bd, \"INSERT INTO ventas (producto, precio) VALUES ('Leche', 18)\")\nsql_confirmar(bd)\nvariable filas = sql_consultar(bd, \"SELECT COUNT(*) AS n FROM ventas\")\nimprimir(\"Ventas registradas: \" + texto(filas[0][\"n\"]))\n",
         verificar=_facturas, exito="¡Las facturas se registraron y se confirmaron! (base de datos)"),
    dict(id="reporte", nombre="El informe de la venta", tematica="Reporte",
         dificultad="3", historia="Un reporte que se entrega en papel.",
         enunciado="Genera un reporte PDF titulado 'Ventas del mes' con 'crear_reporte', una línea y una tabla de datos.",
         template="variable reporte = crear_reporte(combinar_ruta(ruta_actual(), \"reporte.pdf\"), \"Ventas del mes\")\nreporte.titulo(\"Ventas del mes\")\nreporte.linea()\nreporte.tabla([[\"Producto\",\"Precio\"],[\"Pan\",12],[\"Leche\",18]])\nreporte.guardar()\nimprimir(\"Reporte guardado.\")\n",
         verificar=_reporte, exito="¡El informe PDF está listo para entregar! (reportes)"),
    dict(id="el_mensajero", modo="estructura", nombre="El mensajero de la red", tematica="Red",
         dificultad="3", historia="Un mensaje viaja por la red y llega a casa.",
         enunciado="Descarga un texto desde la red con red_descargar hasta 'recibido.txt' y muéstralo.",
         template="red_descargar(\"http://example.com/prueba.txt\", combinar_ruta(ruta_actual(), \"recibido.txt\"))\nvariable texto = leer_archivo(combinar_ruta(ruta_actual(), \"recibido.txt\"))\nimprimir(texto)\n",
         verificar=_mensajero, exito="¡El mensaje llegó a través de la red! (redes)"),
    dict(id="el_escritorio", modo="estructura", nombre="El escritorio de la ventana", tematica="Escritorio",
         dificultad="3", historia="Una ventana gráfica hecha en Códice.",
         enunciado="Crea una ventana: 'ventana', una etiqueta con texto y un botón que llame a 'mensaje'.",
         template="gui_ventana(\"Mi primer app\", \"App de Códice\")\ngui_etiqueta(\"Hola desde la ventana\")\ngui_boton(\"Aceptar\", funcion()\n    gui_mensaje(\"¡Aceptaste!\")\nfin)\n",
         verificar=_escritorio, exito="¡La app de escritorio está lista! (escritorio)"),
]
