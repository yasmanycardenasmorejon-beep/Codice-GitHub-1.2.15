# Códice — Datos e instrucciones del proyecto

Paquete completo para **continuar/compilar Códice en macOS y Linux** (y Windows).
Códice es un **lenguaje de programación 100 % en español**, con su propio
intérprete (Python), terminal, IDE, diseñador visual, compilador
multiplataforma, bibliotecas, ejemplos, manual y curso.

> Este paquete contiene el **código fuente y la documentación**. En macOS/Linux
> puedes (a) ejecutar la fuente con Python 3 para desarrollar, o
> (b) compilar ejecutables **autónomos** (sin Python del sistema) con
> `build_linux.sh` / `build_macos.sh` (PyInstaller).

---

## 1. Estructura de este paquete

```
Codice-1.2.1/
├── LEEME_INSTRUCCIONES.md      <- este archivo (datos e instrucciones)
├── README.md / README_es.md    Presentación y resumen
├── PROYECTO_CODICE.md          Informe detallado del proyecto
├── COMANDOS.md                 Comandos de la terminal
├── CHANGELOG.md                Historial de versiones
├── LICENCIA*.txt / LICENSE.txt Licencia (MIT, semi-libre)
├── SUBIR.md                    Cómo subir/publicar
│
├── codice.py                   Terminal (CLI + REPL), multiplataforma
├── linter_codice.py            Linter/verificador de sintaxis
├── generar_specs.py            Genera los .spec de PyInstaller
├── compilar.py / construir_todo.py   Utilidades de compilación
├── build_linux.sh              Compila la version Linux autonoma
├── build_macos.sh              Compila la version macOS autonoma  <- nuevo
├── *.spec                      Specs de PyInstaller (por ejecutable)
│
├── interprete/                ★ NUCLEO: lexer, parser, interprete, entorno, valores,
│   │                            errores, nucleo, control, gui, qt, db, sql, pdf, etc.
├── ide/                       ★ IDE (editor_codice.py) y Diseñador (disenador_codice.py)
├── librerias/                 19 bibliotecas .codice (matematicas, textos, listas, ...)
├── manual/                    MANUAL.md + PDFs y generadores
├── curso_codice_principiantes/ Curso de principiantes (16 lecciones + proyecto + PDF)
├── ejemplos/                  14 ejemplos practicos (.codice)
├── plantillas/                Plantillas de proyectos/app
├── assets/                    Iconos, logo y generadores
├── sistema_operativo/         Codigos .codice del sistema/escritorio/instalador
├── niveles/                   Niveles del juego
├── pruebas/                   Suite de pruebas (verifica el interprete)
├── instalador/                Logica/UI del instalador (fuente)
└── extensiones/vscode-codice/ Extension de VS Code (resaltado/snippets)
```

---

## 2. Diseño del lenguaje

- **Extensión de archivo:** `.codice`. **Terminal:** `codice`.
- **100 % español:** palabras clave, operadores, funciones integradas,
  mensajes de error y documentación están en español.
- **Tipos:** entero, decimal (float), texto, lógico (`verdadero`/`falso`),
  nulo (`nulo`), lista, diccionario.
- **Comentarios:** `#`.
- **Interpolación de texto:** `"Hola, {nombre}"` (expresiones dentro de `{}`).
- **Bloques** se delimitan por indentación; los saltos de línea solo separan
  instrucciones fuera de `()[]{}`.

### Palabras clave
`variable`, `funcion`, `fin`, `si`, `sino`, `mientras`, `para`, `cada`, `en`,
`retornar`, `clase`, `hereda`, `importar`, `como`, `intentar`, `atrapar`,
`finalmente`, `lanzar`, `romper`, `continuar`, `verdadero`, `falso`, `nulo`,
`y`, `o`, `no`, `esto`, `div`, `mod`, `crear`.

### Operadores lógicos (español)
`y` (and), `o` (or), `no` (not), `entonces`, `tampoco`, `todo`.

### Ejemplo mínimo
```
# Mi primer programa
variable nombre = "Mundo"
imprimir("Hola, " + nombre)
imprimir("2 + 2 =", 2 + 2)
```
Ejecutar: `codice hola.codice` → `Hola, Mundo` / `2 + 2 = 4`.

### Control de flujo
- Condicional: `si ... sino si ... sino ... fin`.
- Bucle while: `mientras ... fin`.
- Bucle for-each: `para cada ... en ... fin`.
- Funciones: `funcion nombre(parametros) ... retornar ... fin` (recursión incluida).
- Clases: `clase Nombre hereda Base ... fin`.
- Excepciones: `intentar ... atrapar ... finalmente ... fin`; `lanzar`.
- Módulos: `importar "modulo" como alias` / `importar modulo`.

---

## 3. Cómo funciona internamente (pipeline)

```
codigo .codice
   │
   ├─ lexer.py        -> tokens (analizador lexico; agrupa por parentesis)
   ├─ parser.py       -> AST (analizador sintactico; si/sino, mientras,
   │                      para cada, funcion, intentar/atrapar, importar,
   │                      diccionarios, listas, interpolacion, ...)
   ├─ entorno.py      -> ambitos/variables (tablas de simbolos anidadas)
   ├─ valores.py      -> valores y conversiones de tipos
   ├─ interprete.py   -> ejecuta el AST + funciones integradas (builtins)
   └─ errores.py      -> errores en español con linea/columna y sugerencias
```

Archivos clave en `interprete/`:
`lexer.py`, `parser.py`, `interprete.py`, `entorno.py`, `valores.py`,
`nucleo.py` (API pública + REPL), `control.py`, `errores.py`, `compat.py`,
`gui.py` (interfaz Tkinter), `qt.py` (interfaz Qt6/PySide6), `db.py`/`sql.py`
(SQLite), `pdf.py` (reportlab), `grafica.py`, `reporte.py`, `seguridad.py`,
`sist.py`.

- **Terminal `codice`** (`codice.py`): CLI + REPL con comandos del sistema.
- **IDE** (`ide/editor_codice.py`): editor con resaltado, pestanas, explorador
  y terminal integrada (layout tipo VS Code).
- **Diseñador** (`ide/disenador_codice.py`): diseño visual tipo Qt Designer
  (controles, lienzo, tablas, base de datos SQLite, compilación a .exe).
- **Compilador** (`CompiladorCodice` / `compilar.py`): genera ejecutables
  autocontenidos con PyInstaller para Windows/Linux/macOS.

---

## 4. Bibliotecas (`librerias/`, 19)

| Librería | Contenido |
| --- | --- |
| `matematicas` | operaciones y utilidades numericas |
| `textos` | manipulacion de cadenas |
| `listas` | operaciones con listas |
| `fechas` | fechas y formatos |
| `archivos` | lectura/escritura de archivos |
| `finanzas` | calculos financieros |
| `datos_json` | JSON |
| `sistema` | informacion y comandos del sistema |
| `comandos` | comandos de terminal + equivalencias Windows/Linux/macOS |
| `red` | peticiones HTTP (`obtener`, `descargar`, `json`) |
| `compresion` | ZIP (`comprimir_zip`, `descomprimir_zip`, `contenido_zip`) |
| `ia` | agente de IA (`analizar`, `informe`, `preguntar`, `resumir`, `revisar`) |
| `escritorio` | interfaz de escritorio Tkinter |
| `qt6` | interfaz Qt6 (PySide6) |
| `base_de_datos` | SQLite |
| `reportes_pdf` | informes PDF (reportlab) |
| `calculos` | calculos variados |
| `graficas` | graficas (reportlab) |
| `rutas` | rutas y sistema de archivos |

Se usan con `importar "matematicas" como mate` (o el nombre sin comillas
según la convencion del interprete).

---

## 5. Terminal `codice` y comandos

Interactiva: escribe `codice` y usa el REPL. Comandos del sistema dentro de
la terminal: `ruta`, `donde`, `cambiar`, `listar`, `buscar`, `ver`, `copiar`,
`mover`, `crear_carpeta`, `eliminar`, `limpiar`, `reiniciar`, `ayuda`, `salir`.

CLI:
```
codice archivo.codice            ejecuta un programa
codice --ejecutar "codigo"       ejecuta codigo en linea
codice --analizar archivo        revisa sintaxis
codice --version / --ayuda
codice instalar libreria.codice
codice nueva-libreria nombre
codice ejemplos / docs / compilar
```
Multiplataforma: `codice compilar archivo --plataforma windows|linux|macos`
genera un ejecutable autocontenido.

---

## 6. IDE, Diseñador, Compilador e Instalador

- **CodiceIDE** (`ide/editor_codice.py`): editor + terminal integrada,
  explorador de archivos, resaltado, pestanas, barra de estado.
- **CodiceDesigner** (`ide/disenador_codice.py`): diseñador visual
  (controles, lienzo, tablas, SQLite, compila a .exe/autonomo).
- **CompiladorCodice**: compilador/ayudante de paquetes.
- **Instalador** (`instalador/`: `instalacion.py`, `instalador_gui.py`,
  `desinstalador_gui.py`): instala en `%LOCALAPPDATA%\Codice` (Windows) o
  `~/Applications/Codice` (macOS) / `~/.local/Codice` (Linux), copia
  bibliotecas/ejemplos/manual y crea accesos.

---

## 7. Ejecutar y compilar (Windows / Linux / macOS)

### A) Desarrollar / ejecutar la fuente (necesita Python 3 instalado)
```
python codice.py                 # terminal/REPL
python codice.py programa.codice # ejecuta un programa
python ide/editor_codice.py      # abre el IDE (fuente)
```
El interprete es Python puro; con Python 3.10+ funciona. (El IDE usa Tkinter,
que suele venir con Python; en Linux puede requerir `sudo apt install python3-tk`.)

### B) Compilar ejecutables autonomos (SIN Python del sistema) con PyInstaller
Linux:
```
./build_linux.sh
# -> dist_linux/CodiceLinux-1.2.1-x86_64.tar.gz
# extrae y ejecuta: ./instalar.sh
```
macOS:
```
./build_macos.sh
# -> dist_macos/CodiceMacOS-1.2.1-<arch>.tar.gz
# extrae y ejecuta: ./instalar.sh
```
Ambos scripts crean un venv de compilacion, instalan PyInstaller/PySide6/
reportlab/Pillow, generan los specs y producen 5 ejecutables (`codice`,
`codice_app`, `CodiceIDE`, `CodiceDesigner`, `CompiladorCodice`) + librerías,
ejemplos, manual y un `instalar.sh`. El resultado **no necesita Python** para
ejecutarse (el Python va empaquetado).
Nota: compilar `CodiceIDE` requiere **Tkinter** (en macOS el Python de python.org lo incluye; con Homebrew: `brew install python-tk`). El IDE empaqueta la extension de VS Code (.vsix); si ese archivo no esta, `generar_specs.py` lo omite y el build igual funciona (es opcional).


> Nota: los `.exe`/instalador de Windows son builds aparte (Windows). En
> macOS/Linux usa los scripts de arriba (o ejecuta la fuente con Python).

---

## 8. Manuales y curso (índice)

**Manual** (`manual/`):
- `MANUAL.md` (fuente) y `MANUAL.pdf` — manual oficial.
- `01_Guia_CodiceDesigner.pdf`, `02_Curso_Programacion_Codice.pdf`,
  `03_Manual_CodiceIDE.pdf`, `COMANDOS_COMPILAR.pdf`,
  `GUIA_PUBLICAR.pdf`, `GUIA_REPOSITORIO.pdf`, `GUIA_SUBIR_CODICE.pdf`.
- `generar_guias.py` / `generar_pdf.py` — generan los PDF.

**Curso para principiantes** (`curso_codice_principiantes/`):
- `leccion_01_intro.md` … `leccion_16_fechas.md` (16 lecciones).
- `proyecto_final.md`, `README.md`, `librerias/`, y
  `Curso_Codice_Principiantes.pdf`.

**Ejemplos** (`ejemplos/`): `01_hola_mundo` … `12_app_qt6_minimo`,
`12_comandos`, `encuesta_mujeres_salud` (14 archivos `.codice`).

**Lenguaje/extensions**: `extensiones/vscode-codice/` (resaltado de sintaxis,
snippets y configuracion para VS Code).

---

## 9. Qué se incluye / qué se excluye (y por qué)

**Incluido:** todo el codigo fuente del lenguaje (`interprete/`, `ide/`),
bibliotecas (`librerias/`), manual + PDFs, curso (lecciones + proyecto +
PDF), ejemplos, plantillas, assets, sistema_operativo, niveles, pruebas,
instalador (fuente), extension de VS Code, scripts de compilacion
(`build_linux.sh`, `build_macos.sh`), specs y documentacion.

**Excluido (para que el paquete sea manejable y multiplataforma):**
- Imagenes/discos del sistema operativo CodiceOS (`*.iso`, `*.img`, `*.raw`,
  `*.vdi`) y `Descarga_CodiceOS.zip`: son imagenes de un SO, no el lenguaje.
- Ejecutables/instaladores compilados para Windows (`*.exe`,
  `InstaladorCodice.exe`, `build/` con artefactos PyInstaller): no corren en
  macOS/Linux; se recompilan con los scripts.
- Capturas/temporales/pruebas sueltas (`_*.png`, `probe*`, `trace*`,
  `_test*`, `rect*`, bases de datos de prueba, `__pycache__`, `.git`).
- `motor_nativo/` (motor Rust nativo, 500 MB, especifico a Windows) y
  `pagina_web/` (3.9 GB): fuera del alcance del lenguaje portable.

Si necesitas alguno de estos (p. ej. el motor nativo o las imagenes del SO),
dímelo y lo agrego al paquete.

---

## 10. Cómo continuar el proyecto

1. Extrae el zip en macOS/Linux (p. ej. `~/Codice-1.2.1/`).
2. Para desarrollar: instala Python 3 y `cd` a la carpeta; ejecuta
   `python codice.py` o abre `ide/editor_codice.py`.
3. Para probar: `python pruebas/pruebas_codice.py` (suite de pruebas).
4. Para compilar autonomo: `./build_linux.sh` o `./build_macos.sh`.
5. Para añadir features: edita `interprete/` (nucleo), `librerias/` (bibliotecas
   `.codice`) y `ide/` (IDE/Disenador); documenta en `manual/` y `curso/`.
6. La licencia es MIT semi-libre: puedes usar/modificar/distribuir con
   atribucion de la fuente original (`LICENCIA_SEMILIBRE.txt`).

---

## 11. Licencia

MIT (semi-libre): uso comercial, modificacion y distribucion permitidos con
atribucion de la fuente original. Ver `LICENCIA.txt` / `LICENCIA_SEMILIBRE.txt`.