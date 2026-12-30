# Librerías de Códice —Índice de capítulos

Códice incluye **18 librerías** escritas en el propio lenguaje (archivos `.codice` en la carpeta `librerias/`), más las funciones nativas del intérprete. Se importan así:

```codice
importar "nombre_libreria" como alias
```

> `importar` usa **`como`**, nunca `as`. El alias no puede ser una palabra clave del lenguaje (`fin`, `si`, `funcion`, etc.).

| Librería | Para qué sirve | Capítulo |
|---|---|---|
| `fechas` | Fechas, horas, bisiestos, días hábiles | `01_fechas.md` |
| `archivos` | Leer/escribir archivos y carpetas | `02_archivos.md` |
| `datos_json` | Codificar/decodificar/guardar JSON | `03_datos_json.md` |
| `listas` | mapear, filtrar, reducir, combinar | `04_listas.md` |
| `matematicas` | factorial, primos, mcd, Fibonacci | `05_matematicas.md` |
| `calculos` | estadística, cálculo, matrices | `06_calculos.md` |
| `finanzas` | IVA, descuentos, intereses, VAN/TIR | `07_finanzas.md` |
| `textos` | limpiar, alinear, palíndromos, formato | `08_textos.md` |
| `sistema` | plataforma, entorno, versión | `09_sistema.md` |
| `comandos` | atajos de consola | `10_comandos.md` |
| `base_de_datos` | SQLite (SQL) | `11_sql.md` |
| `red` | HTTP, descargas, JSON remoto | `12_redes.md` |
| `compresion` | ZIP | `13_compresion.md` |
| `reportes_pdf` | Crear PDF | `14_reportes_pdf.md` |
| `graficas` | Gráficas en PDF o lienzo | `15_graficas.md` |
| `escritorio` | Interfaz gráfica (Tkinter) | `16_escritorio.md` |
| `qt6` | Interfaz gráfica (Qt6) | `17_qt6.md` |
| `ia` | Cliente de IA (requiere clave API) | `18_ia.md` |

Además hay capítulos profundos:

- `capitulo_sql.md` — **SQL en Códice** (crear tablas, insertar, consultar, actualizar, transacciones).
- `capitulo_redes.md` — **Redes en Códice** (obtener páginas, descargar archivos, consumir JSON).

Todos los ejemplos marcados como *verificados* se ejecutaron con el intérprete del proyecto antes de escribirlos.
