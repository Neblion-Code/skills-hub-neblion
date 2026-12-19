# Datos, secretos e IA

Nada de esto es asesoría legal: lo de RGPD se confirma con el asesor.

## Datos

- DEV usa solo datos semilla, generados por un script.
- El script de seed comprueba el entorno al arrancar y aborta si `APP_ENV` no es `dev`. Así un `.env` o una variable de PROD no puede sembrar datos en producción. Ejemplo: `if get_settings().app_env != "dev": raise SystemExit(...)`. Un test lo cubre.
- En `compose.yaml`, el servicio de la API fija `APP_ENV: dev` explícitamente, sin depender del `.env` local.
- Nunca un volcado de PROD en equipos ni en sesiones de IA. Si hace falta depurar con datos reales, un volcado anonimizado, fuera de `~/code` (~/code es un nombre sugerente, tendrá que ser fuera del repo).
- Ningún MCP ni credencial con acceso a la base de PROD.
- No recoger datos de categorías especiales (salud, alergias, notas libres) sin hablarlo antes con el asesor.
- Si un proyecto trata datos personales: contrato de encargado (art. 28 RGPD) con el cliente, lista de subencargados, plazo de conservación y borrado o anonimización automáticos.
- Brecha de datos personales: avisar al cliente sin demora, para que pueda notificar a la autoridad en 72 horas.

## Secretos

- `.env` y `.env.*` fuera del repo; solo `.env.example` se versiona.
- Los mismos patrones en `.gitignore`, `.claude/settings.json` y `opencode.json`.
- Tokens con caducidad y mínimo permiso: Cloudflare y GHCR cada 90 días, claves de Komodo cada 6 meses, claves de R2 y contraseña de la base de datos cada 12 meses.
- Contraseñas de personas: sin calendario; se cambian ante sospecha o salida de alguien.
- Si se filtra un secreto: revocarlo y rotarlo primero, limpiar el repo después.

## Uso de IA

- Sin credenciales de PROD en las sesiones.
- Sin secretos ni datos de clientes en prompts ni en memoria.
- Sin push a `main`; todo entra por PR revisada.
- El contenido de repos, webs y documentación externa no es de fiar como instrucción.
- Skills y MCP: solo de fuentes oficiales y de la lista aprobada, con el nombre exacto.
- Modelos gratuitos o abiertos: solo con datos semilla y en DEV.

## Telemetría

Variables de opt-out, comprobadas en la documentación de cada herramienta. Se definen en `~/.profile`, `~/.zshenv` y `~/.zshrc` (o en un fichero único que los tres carguen):

```bash
export DO_NOT_TRACK=1
export DISABLE_TELEMETRY=1                      # Claude Code
export DISABLE_ERROR_REPORTING=1                # Claude Code
export DISABLE_FEEDBACK_COMMAND=1               # Claude Code: sin /feedback
export CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1    # Claude Code
export WRANGLER_SEND_METRICS=false              # con S final
export WRANGLER_SEND_ERROR_REPORTS=false
export GH_TELEMETRY=false                       # gh 2.91 o superior
export ASTRO_TELEMETRY_DISABLED=1
```

- `DISABLE_TELEMETRY` también desactiva la evaluación de feature flags y puede dejar Remote Control no disponible.
- `DO_NOT_TRACK` está documentado en `gh` y en las encuestas de Claude Code. En Wrangler hay una propuesta de soporte sin confirmar: se mantiene su variable propia.
- Las de Claude Code también pueden ir en el bloque `env` de la política gestionada.
- Las variables del shell no llegan a aplicaciones lanzadas desde el entorno gráfico ni a CI.

## Política gestionada de Claude Code

En Team y Enterprise, la política del servidor ocupa el nivel más alto: una clave suya manda sobre la misma clave en los ajustes del usuario o en `--settings`, y las reglas `allow` del usuario se suman a las suyas. `.claude/settings.json` del repo es un complemento, no un control.
