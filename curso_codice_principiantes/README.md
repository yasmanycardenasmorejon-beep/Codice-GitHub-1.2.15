# Curso de Codice para Principiantes

Bienvenido a **Curso de Codice** · versión 1.0  
Este curso está diseñado para que, pase lo necesario, puedas aprender a programar desde cero usando **Códice**, un lenguaje de programación 100 % en español.

## ¿Qué es Códice?

Códice es un lenguaje de programación interpretado creado en español.  
Permite escribir código con palabras y palabras vacías que cualquier persona entiende sin necesidad de memorizar nombres en inglés.

**Ejemplo de "Hola Mundo":**

```codice
imprimir("Hola, Mundo!")
```

## Requisitos

- Tener el **instalador de Códice** (archivo `InstaladorCodice.exe` que se te entregó).
- Windows 7 o superior.
- No necesitas instalación ni dependencias externas; el instalador incluye todo.

## Cómo instalar

1. Copia `InstaladorCodice.exe` y ejecútalo.
2. Sigue el asistente (todo en español).
3. Se creará un acceso directo en el escritorio:
   - **Terminal de Códice** – para probar códigos rápido.
   - **Códice IDE** – para escribir y ejecutar proyectos.
   - **Diseñador Códice** – para generar interfaces gráficas de forma visual.
4. Se agregará el directorio de Códice al `PATH` de Windows, así puedes usar `codice` desde cualquier terminal.

## Cómo ejecutar un ejemplo

Con la terminal instalada, abre una carpeta que contenga un archivo `.codice` y escribe:

```bash
codice nombre_del_archivo.codice
```

Con el **Códice IDE** puedes abrir el archivo y pulsar el botón de ejecutar.

## Estructura del curso

1. Introducción y configuración
2. Variables y tipos de datos
3. Operadores (tipos y uso) — ver `leccion_04_operadores.md`
4. Entrada y salida de datos
5. Estructuras de control (condicionales y bucles)
6. Funciones
7. Listas (arreglos)
8. Métodos útiles para listas
9. Diccionarios (objetos)
10. Métodos útiles para diccionarios
11. Trabajo con archivos y JSON
12. Manejo de errores
13. ¿Por qué no se explican las tuplas? — ver `leccion_15_tuplas.md`
14. Proyecto final: calculadora de notas

Cada lección contiene explicación, ejemplos y un pequeño ejercicio.

## Librerías incluidas (18 capítulos)

Dentro de `librerias/` hay un capítulo por cada librería del lenguaje: `fechas`, `archivos`, `datos_json`, `listas`, `matematicas`, `calculos`, `finanzas`, `textos`, `sistema`, `comandos`, `base_de_datos` (SQL), `red` (redes), `compresion`, `reportes_pdf`, `graficas`, `escritorio`, `qt6` e `ia`.

Capítulos especiales: `librerias/capitulo_sql.md` (SQL en Códice) y `librerias/capitulo_redes.md` (HTTP y APIs). Comienza por `librerias/00_indice.md`.

También está la `leccion_16_fechas.md` en el nivel principal.

¡Vamos a ello! ✨