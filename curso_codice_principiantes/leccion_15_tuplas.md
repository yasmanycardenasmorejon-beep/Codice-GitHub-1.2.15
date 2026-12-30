# Lección 15: ¿Por qué no se explican las tuplas?

## ¿Qué es una tupla?

En lenguajes como Python o Rust, una **tupla** es una colección ordenada e **inmutable** (no se puede cambiar después de crearla) que puede contener valores de distintos tipos. Ejemplo en otro lenguaje:

```python
punto = (10, 20, "origen")
```

## ¿Por qué no hay una lección de tuplas en Códice?

**Porque Códice no tiene el tipo tupla.** El lenguaje fue diseñado para ser simple y fácil de aprender, y sus únicos tipos de colección son:

- **Lista** `[ ... ]` → colección ordenada y **mutable** (se puede modificar).
- **Diccionario** `{ ... }` → colección de pares clave-valor, también mutable.

Las tuplas son una característica que resuelve problemas que en Códice ya resuelven las listas. Añadir un tipo más habría duplicado conceptos sin aportar una capacidad nueva al principiante. Por eso el curso se enfoca solo en los tipos que realmente existen en el lenguaje.

## ¿Cómo hacer lo que harías con una tupla en Códice?

### 1. Agrupar valores fijos → usa una lista

```codice
# En otro lenguaje: punto = (10, 20)
# En Códice:
variable punto = [10, 20]
imprimir(punto[0])   # 10
imprimir(punto[1])   # 20
```

### 2. Devolver varios valores desde una función → lista o diccionario

```codice
funcion dividir(n)
    retornar [n div 2, n mod 2]   # cociente y resto
fin

variable resultado = dividir(7)
imprimir(resultado)               # [3, 1]
```

### 3. Valores que "no deben cambiar" → convención

Códice no tiene palabra `const`, pero puedes tratar una lista como si fuera fija: créala y no la modifiques.

```codice
variable colores = ["rojo", "verde", "azul"]   # se usa como tupla
```

### 4. Pares clave-valor → diccionario

```codice
variable datos = {"nombre": "Ana", "edad": 30}
```

## Detalle interno (no visible para el programador)

El intérprete de Códice está escrito en Python y **por dentro** usa tuplas de Python para algunas operaciones (por ejemplo, `maximo()` y `minimo()` convierten una lista en tupla internamente, y las fechas usan `timetuple()`). Pero eso es un detalle de implementación: **desde Códice no puedes crear ni usar tuplas**. Por eso no se mencionan en las lecciones de tipos de datos.

## En resumen

| Necesitas | En Códice usas |
|-----------|----------------|
| Grupo ordenado de valores | Lista `[ ... ]` |
| Devolver varios resultados | Lista o diccionario |
| Asociar nombres a valores | Diccionario `{ ... }` |
| Colección inmutable | Lista tratada como fija (convención) |

> **Conclusión:** Las tuplas no se explican porque no forman parte del lenguaje Códice. Con listas y diccionarios tienes todo lo que necesitas. Si algún día usas Python u otro lenguaje, ya sabrás qué son y para qué sirven.

## Ejercicio

Reescribe esta "tupla" de otro lenguaje como lista de Códice y muestra sus elementos:

```python
persona = ("Ana", 30, "Madrid")
```

> Solución: `variable persona = ["Ana", 30, "Madrid"]` y recórrela con `para cada`.
