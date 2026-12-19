# Backend (FastAPI)

## Arquitectura

- Capas: router, servicio y repositorio. La lógica de negocio no va en el router.
- Organizar por dominio (`<dominio>/`), no por tipo de fichero. Cada dominio lleva su router, servicio, repositorio, esquemas y tests.
- Cada regla de negocio nueva lleva test.

## Documentación recomendada

Estructura condicional para proyectos backend:

```text
docs/
├── README.md
├── code-style.md
├── architecture.md
├── database-and-migrations.md
└── test-style.md
```

- `code-style.md`: principios KISS, YAGNI, DRY, SOLID adaptados al stack.
- `architecture.md`: capas, organización por dominio, contratos entre servicios.
- `database-and-migrations.md`: proceso de migraciones, reglas de idempotencia, transacciones. Las migraciones ejecutables viven donde las espera la herramienta (Alembic), no en `docs/`.
- `test-style.md`: qué tests escribir, cuándo, ejemplos.

Crea solo documentos pertinentes. Incluye ejemplos cuando aclaren una convención.

## Herramientas

| Para | Herramienta |
|---|---|
| Paquetes y entorno | uv, con `mise.toml` (Python 3.15 salvo que el proyecto fije otra) |
| Lint y formato | Ruff, con las reglas `S` (bandit) activadas |
| Tipos | mypy |
| Tests | pytest |
| Hooks | pre-commit y conventional-pre-commit |
| Migraciones | Alembic |
| Análisis estático | Semgrep CE en CI |

Tareas de mise: `setup`, `dev`, `lint` y `test`.

## Base de datos

- La aplicación nunca conecta como superusuario: usa un rol propio (`app_user`) dueño de su base de datos.
- Migraciones compatibles con la versión anterior de la aplicación.
- Operaciones que compiten por un mismo recurso: una transacción que bloquee la fila (`SELECT … FOR UPDATE`), compruebe y escriba.
- Peticiones repetidas (reintentos, doble clic): hacerlas idempotentes con una clave de idempotencia o una restricción única.
- Enlaces de gestión para usuarios finales: token aleatorio largo, no el ID.

## Logs y errores

- Sin datos personales en logs, trazas ni mensajes de error. Registrar el ID interno.
- Para depurar: depurador o consulta a la base de DEV con datos semilla.

## Protecciones del endpoint

- Validación en el servidor, no solo en el cliente.
- Límites de peticiones en rutas sensibles.
- Sin datos personales en logs ni en analítica.
- Estas protecciones las revisa la auditoría backend; la auditoría frontend solo revisa el contrato desde el cliente.

## Ficheros obligatorios del template

- `AGENTS.md` y `CLAUDE.md`, `.gitignore`, `.env.example`, `mise.toml`, `pyproject.toml`.
- `.pre-commit-config.yaml`, `.github/workflows/`, `.github/dependabot.yml` y `CODEOWNERS`.
- `.claude/settings.json` y `opencode.json`.
- `Dockerfile` en varias etapas: la imagen final no instala dependencias de desarrollo.
- Script de datos semilla.
