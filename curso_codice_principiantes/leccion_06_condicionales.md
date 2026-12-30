# Lección 6: Condicionales

Permiten ejecutar código según una condición.

## `si`

```codice
variable edad = 18
si edad >= 18
    imprimir("Eres mayor de edad.")
fin
```

## `sino si` y `sino`

```codice
variable nota = 7
si nota >= 9
    imprimir("Excelente")
sino si nota >= 7
    imprimir("Bueno")
sino
    imprimir("Necesitas mejorar.")
fin
```

## Evaluar varias condiciones

```codice
variable hora = 20
si hora < 12
    imprimir("Buenos días")
sino si hora < 18
    imprimir("Buenas tardes")
sino
    imprimir("Buenas noches")
fin
```

## Ejercicio

Pide la calificación de un examen y muestra:

- `Sobresaliente` si >= 9
- `Notable` si >= 7
- `Aprobado` si >= 5
- `Suspendido` en otro caso.

> **Dato:** Puedes anidar `si` dentro de `sino`.
