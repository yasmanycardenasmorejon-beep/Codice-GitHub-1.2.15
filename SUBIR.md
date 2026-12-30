# Cómo publicar Códice (pasos exactos)

## 1. Qué subir y dónde

| Archivo | Qué es | Dónde |
| --- | --- | --- |
| `InstaladorCodice.exe` | instalador principal | GitHub Releases + `pagina_web/descargas/` |
| `CodiceDesigner.exe`, `CodiceIDE.exe`, `codice.exe`, `DesinstaladorCodice.exe` | programas sueltos | Releases (opcional) |
| `fuentes/` | código fuente | repositorio (GitHub) |
| `manual/`, `README.md`, `LICENCIA_SEMILIBRE.txt`, `.gitignore` | documentación y licencia | repositorio |
| `pagina_web/` | página web | GitHub Pages / Netlify |

Los `.exe` **no** van al repositorio (pesan cientos de MB); van en las
**Releases** y en `pagina_web/descargas/`.

## 2. Subir el repositorio

```
git init
git add .
git commit -m "Códice 1.1.0"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/codice.git
git push -u origin main
```

## 3. Publicar la página

- GitHub: **Settings → Pages → Source: main /(root)**.
- La URL será `https://TU_USUARIO.github.io/codice/`.
- El instalador ya está en `pagina_web/descargas/`.

## 4. Publicar la release

- GitHub: **Releases → Draft a new release**.
- Etiqueta `v1.1.0`, adjunta `InstaladorCodice.exe` y el ZIP.
- Copia las novedades de `CHANGELOG.md`.

## 5. Licencia

Uso personal/educativo gratis; uso comercial con licencia de pago
(`LICENCIA_SEMILIBRE.txt`). Revísala con un abogado antes de cobrar.
