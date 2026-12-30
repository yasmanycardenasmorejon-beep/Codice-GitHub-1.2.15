# Librería `comandos` (verificado)

```codice
importar "comandos" como cmd
```

Atajos para trabajar desde la consola sin escribir rutas largas.

## Funciones

`ruta()`, `cambiar(directorio)`, `listar(directorio=".")`, `buscar(nombre, raiz=".")`, `ver(archivo)`, `nombre_plataforma()`, `ejecutar_orden(comando)`, `equivalencias()`.

## Ejemplo ejecutado

```codice
importar "comandos" como cmd
imprimir(cmd.nombre_plataforma())
imprimir(tipo(cmd.ruta()))
```

Salida real:

```
windows
texto
```
