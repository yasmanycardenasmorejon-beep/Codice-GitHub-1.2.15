# Librería `sistema` (verificado)

```codice
importar "sistema" como sistema
```

## Funciones

`sistema()` (plataforma), `directorio_actual()`, `ruta_script()`, `argumentos_programa()`, `variable_entorno(nombre)`, `variables_entorno()`, `correr(comando)`, `limpiar()`, `pausar(mensaje)`, `version_codice()`.

## Ejemplo ejecutado

```codice
importar "sistema" como sist
imprimir(sist.version_codice())
imprimir(tipo(sist.argumentos_programa()))
```

Salida real:

```
1.0.0
lista
```

> `argumentos_programa()` devuelve una lista con los argumentos que se pasaron al ejecutar el programa: `codice programa.codice a b c`.
