# Librería `escritorio` (interfaz Tkinter)

```codice
importar "escritorio" como escritorio
```

Es la librería de interfaz gráfica basada en Tkinter (la que usa el IDE). Funciones principales:

- Ventana: `aplicacion(titulo,ancho,alto)`, `ventana(...)`, `titulo(v,t)`, `icono(v,ruta)`, `ejecutar(v)`, `cerrar(v)`.
- Controles: `etiqueta`, `boton`, `campo`, `area`, `caja`, `lista`, `barra`, `cuaderno`, `pestana`, `casilla`, `desplegable`, `escala`, `tela`, `tabla`, `arbol`, `menu`, `opcion_menu`.
- Eventos y diálogos: `mensaje`, `aviso`, `mensaje_error`, `preguntar`, `pedir_texto`, `pedir_numero`, `pedir_archivo`, `guardar_archivo`, `elegir_color`, `temporizador`.
- Dibujo en tela: `linea`, `rectangulo`, `ovalo`, `punto`, `texto_tela`, `imagen_tela`.

## Ejemplo mínimo

```codice
importar "escritorio" como e

variable v = e.ventana("Hola", 400, 200)
variable et = e.etiqueta(v, "Escribe tu nombre:")
variable c = e.campo(v, "")
e.boton(v, "Saludar", funcion()
    e.mensaje("Saludo", "Hola " + e.texto_de(c))
fin)
e.ejecutar(v)
```

> Los ejemplos gráficos no se ejecutaron en modo automático porque abren ventanas. Para probarlos, ejecútalos con Códice IDE o la terminal en tu escritorio.

También existe `librerias/qt6.codice` para interfaces con Qt6 (el motor que usa el Diseñador).
