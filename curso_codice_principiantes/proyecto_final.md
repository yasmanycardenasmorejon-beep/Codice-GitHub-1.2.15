# Proyecto final: Calculadora de notas

## Descripción

Crea un programa que:

1. Pida al usuario el nombre del alumno.
2. Pida tres notas (0‑10).
3. Calcule el promedio.
4. Muestre un mensaje según el rendimiento:
   - >=9: `Sobresaliente`
   - >=7: `Notable`
   - >=5: `Aprobado`
   - <5: `Suspendido`
5. Guarde los datos en un archivo `alumnos.json`.

## Guía paso a paso

### 1. Variables y entrada de datos

```codice
variable nombre = leer("Nombre del alumno: ")
variable nota1 = entero(leer("Nota 1 (0-10): "))
variable nota2 = entero(leer("Nota 2 (0-10): "))
variable nota3 = entero(leer("Nota 3 (0-10): "))
```

### 2. Función para calcular promedio

```codice
funcion promedio(a, b, c)
    retornar (a + b + c) / 3
fin
```

### 3. Función para evaluación

```codice
funcion evaluar(nota)
    si nota >= 9
        retornar "Sobresaliente"
    sino si nota >= 7
        retornar "Notable"
    sino si nota >= 5
        retornar "Aprobado"
    sino
        retornar "Suspendido"
    fin
fin
```

### 4. Mostrar resultados

```codice
variable pro = promedio(nota1, nota2, nota3)
imprimir("El promedio de " + nombre + " es " + texto(pro))
imprimir(evaluar(pro))
```

### 5. Guardar en JSON

```codice
variable alumno = {
    "nombre": nombre,
    "notas": [nota1, nota2, nota3],
    "promedio": pro,
    "resultado": evaluar(pro)
}
escribir_archivo("alumnos.json", json_codificar(alumno))
imprimir("Datos guardados en alumnos.json")
```

## Solución completa

```codice
funcion promedio(a, b, c)
    retornar (a + b + c) / 3
fin

funcion evaluar(nota)
    si nota >= 9
        retornar "Sobresaliente"
    sino si nota >= 7
        retornar "Notable"
    sino si nota >= 5
        retornar "Aprobado"
    sino
        retornar "Suspendido"
    fin
fin

variable nombre = leer("Nombre del alumno: ")
variable nota1 = entero(leer("Nota 1 (0-10): "))
variable nota2 = entero(leer("Nota 2 (0-10): "))
variable nota3 = entero(leer("Nota 3 (0-10): "))

variable pro = promedio(nota1, nota2, nota3)
imprimir("El promedio de " + nombre + " es " + texto(pro))
imprimir(evaluar(pro))

variable alumno = {
    "nombre": nombre,
    "notas": [nota1, nota2, nota3],
    "promedio": pro,
    "resultado": evaluar(pro)
}
escribir_archivo("alumnos.json", json_codificar(alumno))
imprimir("Datos guardados en alumnos.json")
```

## Prueba

Ejecuta el programa y verifica que:

- El promedio es correcto.
- El mensaje de evaluación coincide.
- El archivo `alumnos.json` se crea y contiene los datos.

¡Felicitaciones! Has completado el curso.
