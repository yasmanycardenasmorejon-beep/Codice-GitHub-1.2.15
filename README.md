# Códice

Lenguaje de programación **100 % en español**, con terminal, IDE, diseñador
visual de aplicaciones de escritorio, bibliotecas, ejemplos y manual.

- **Terminal `codice`** con comandos del sistema: `ruta`, `cambiar`, `listar`,
  `buscar`, `ver`, `copiar`, `mover`...
- **21 bibliotecas**: matemáticas, textos, listas, fechas, archivos, finanzas,
  JSON, SQLite, PDF, gráficas, interfaz (Tkinter y Qt6), red, compresión,
  comandos de terminal, **Android** (proyectos y pantallas), **conversion
  Codice <-> Python** y copia de binarios, y más.
- **Codice Designer**: crea aplicaciones arrastrando controles, con pestañas de
  código por objeto, editor de tablas, base de datos SQLite y compilación a
  `.exe` multiplataforma.
- **Editor de texto puro**: el IDE también abre y guarda archivos de texto
  (`.txt`, `.md`, `.json`, `.csv`, etc.) con números de línea y sin resaltado
  de sintaxis.
- **Manual en PDF** y ejemplos prácticos.

## Instalación

Descarga `InstaladorCodice.exe` desde la página del proyecto y ejecútalo.
En Linux y macOS basta con Python 3:

```
python3 codice.py programa.codice
```

## Ejemplo

```
importar "base_de_datos" como bd
importar "comandos" como terminal

imprimir("Estas en: " + terminal.ruta())

variable conn = bd.conectar("clientes.db")
para cada fila en bd.seleccionar(conn, "clientes")
    imprimir(fila["nombre"])
fin
```

## Compilar

```
codice compilar programa.codice --plataforma windows
codice compilar programa.codice --plataforma linux
codice compilar programa.codice --plataforma macos
```

## Conversion

```
codice traducir programa.codice programa.py
codice traducir programa.py programa.codice
```

La libreria `traduccion` tambien puede copiar archivos binarios (`.iso`, `.zip`,
`pdf`, imagenes) sin alterar sus bytes. La conversion cubre un subconjunto de
Codice y Python; no es un traductor universal de cualquier lenguaje.

## Licencia

Códice se distribuye con una **licencia semi-libre**: uso personal y educativo
gratuito; el uso comercial requiere una **licencia comercial**.
Consulta `LICENCIA_SEMILIBRE.txt` y `manual/GUIA_PUBLICAR.pdf`.

## Documentación

- `manual/MANUAL.pdf` — manual completo.
- `COMANDOS.md` — operadores y comandos.
- `manual/GUIA_PUBLICAR.pdf` — cómo publicar y proteger el lenguaje.
- `manual/COMANDOS_COMPILAR.pdf` — compilación y librerías.
- Repositorio: https://github.com/yasmanycardenasmorejon-beep/codice

## Publicar y descargar

- Guía de publicación: `Como-subir-Codice-a-GitHub.pdf` y `LEEME_GITHUB.md`.
- El código fuente va al repositorio; binarios, `.vsix` y ZIP de compilación van en **Releases**.
- Para descargar: botón **Code → Download ZIP** o **Releases**.
- Para clonar: `git clone https://github.com/TU-USUARIO/codice.git`.
- Prueba desde fuente: `python3 codice.py ejemplos/01_hola_mundo.codice`.

La licencia es semi-libre: uso personal/educativo/no comercial gratuito; uso
comercial requiere licencia comercial. Consulta `LICENCIA_SEMILIBRE.txt`.

## Paquetes y descarga

- Linux: `CodiceLinux-1.2.15-x86_64.tar.gz` (extraer y `./instalar.sh`).
- macOS: hay una build legacy 1.2.1; para 1.2.15 usa `build_macos.sh` o Actions.
- Windows: `CodiceWindows-1.2.15-fuente.zip`; compila con `construir_todo.py`.
- Guía de subida/descarga: `Como-subir-Codice-a-GitHub.pdf`.
