# Git, PR y CI

## Ramas

`main` <-> `dev` <- `feat/`, `fix/`, `chore/`. La rama por defecto es `dev`.

| Paso | Cómo |
|---|---|
| Rama de trabajo hacia `dev` | Squash |
| `dev` hacia `main` | **Merge commit**, nunca squash |
| Versión | Tag `vX.Y.Z` en `main`. Re-etiqueta la imagen del segundo padre del merge (`:sha-xxxxxxx`), sin reconstruir |
| Hotfix | Desde `main`, PR a `main`, probar `:sha` en DEV y después back-merge de `main` a `dev` |

Squash de `dev` a `main` rompe el re-etiquetado, porque el SHA probado deja de existir.

## PR y commits

- PR pequeñas: como guía, menos de 400 líneas y 1 o 2 días de trabajo.
- Commits convencionales: `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `ci`. Ejemplo: `feat(scope): añadir formulario de contacto`. Con gitmoji: `feat(scope): ✨ añadir formulario`.
- SemVer en los tags: cambio incompatible sube MAJOR, funcionalidad nueva MINOR, arreglo PATCH.

## CI de imagen

Los pipelines genéricos de referencia están en el repo `Neblion-Code/template-pipelines` (carpetas `frontend/` y `backend/`). Se parte de ellos y se modifican según el proyecto. Contrato: llaman solo a las tareas `lint`, `test` y `build` de `mise.toml`.

- Tres jobs. `checks` (lint y tests) y `security` (escáneres), ambos con `contents: read` y sin permisos de escritura. `build` con `packages: write`, depende de `checks` y `security`, y no ejecuta tests.
- `permissions: {}` a nivel de workflow y permisos concretos en cada job.
- Actions fijadas por SHA completo, con la versión como comentario. No usar etiquetas como `@v4`.
- `persist-credentials: false` en los checkouts que no hagan push.
- Betterleaks con `fetch-depth: 0`. Además actionlint, zizmor, Semgrep CE y `trivy fs --ignore-unfixed` en cada PR.
- Trivy sobre la imagen, con fallo en HIGH y CRITICAL.
- Etiquetas de imagen: `:sha-<7 caracteres>` y `:dev` (se mueve). No usar `:latest`.

- SBOM CycloneDX con Trivy al etiquetar `v*` (`bom.json`), guardado con la release.
- Firma de imágenes con cosign: pendiente de valorar. Commits firmados: se dejan para cuando crezca el equipo.

## Despliegue

- DEV: GitHub Actions solo construye y publica en GHCR. Komodo consulta GHCR y despliega (Auto Update).
- PROD: manual desde Komodo, con la imagen etiquetada.
- GitHub no guarda claves SSH ni de VPN del servidor.
- Webs estáticas: `wrangler versions upload` en `dev` y `wrangler deploy` al etiquetar `v*`.

## Dependabot

Un `dependabot.yml` por repo con `github-actions`, `docker` y el gestor del proyecto (`npm` o `uv`), semanal y con `cooldown` de 7 días.

## CODEOWNERS

Las rutas sensibles exigen revisión de infraestructura: `.github/workflows/`, `.claude/`, `opencode.json`, `Dockerfile`, `compose*.yaml` e infraestructura.

## Pendiente

- Ruleset para ramas `hotfix/**`: limitar quién las crea y publica.
