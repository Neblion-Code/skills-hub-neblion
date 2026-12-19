# Frontend

## Tipos

- **Landing** (`template-landing-astro`): Astro estático. La plantilla no trae despliegue por defecto: al crear el proyecto, la skill pregunta si va en Worker o en contenedor y configura el elegido (ver "Despliegue"). Lo que sigue describe esta plantilla.
- **A medida** (`template-frontend-custom`, para CRM, paneles de administración, ecommerce…): su estructura y framework se definen en esa plantilla. Hasta entonces, léete su `README.md` y su `AGENTS.md`, y aplica de este documento solo "Herramientas" y "Ficheros obligatorios". El manual prevé Nuxt o Vue en VPS para estos proyectos: confírmalo con el usuario.

## Landing (Astro)

## Estructura

Arquitectura de **Vertical Slicing** (un módulo aislado por sección o dominio), sin Content Collections:

```
src/
├── core/                 # infraestructura global
│   ├── config/site.ts    # nombre, URL, contacto y enlaces del sitio
│   ├── layouts/          # BaseLayout.astro (SEO)
│   └── styles/           # _tokens.scss, _mixins.scss, global.scss
├── shared/               # agnóstico, reutilizable entre features
│   ├── components/       # UI genérica (Button, Card, Container, Section) y Footer
│   └── types/, utils/, assets/   # solo si hacen falta
├── features/
│   └── <feature>/        # p. ej. home
│       ├── <Feature>View.astro   # composición visual de la vista
│       ├── components/   # componentes exclusivos (Hero, Features, ContactForm)
│       ├── services/     # contenido y datos del feature (copy.ts, features.ts)
│       ├── types/
│       └── assets/       # opcional
└── pages/                # solo enrutado
```

- `pages/` solo importa un layout de `@core/` y una `*View.astro` de `@features/` (menos de 20 líneas). Sin componentes, servicios ni tipos dentro de `pages/`.
- Dependencias: `pages` → `features` y `core`; `features` → `shared` y `core`; `shared` y `core` nunca importan de `features` ni de `pages`. **Un feature nunca importa de otro**: lo común se mueve a `shared/`.
- Alias obligatorios `@core/*`, `@shared/*` y `@features/*` (en `tsconfig.json`) en lugar de rutas relativas profundas.
- Los componentes de `shared/` no llevan contenido del cliente. Los textos y enlaces salen de `core/config/site.ts` o de `services/` del feature, no de los componentes (salvo el Hero, cuyas props pasa la `View`).
- Imágenes en `src/` con `<Image />` de `astro:assets`; `public/` solo para favicons, `robots.txt` y estáticos sin hash.
- Estilos con SCSS: colores, tipografía y espacios en `_tokens.scss`, y utilidades en `_mixins.scss`. No usar valores sueltos en los componentes.
- La paleta son los ~8 tokens semánticos `$color-*` de `_tokens.scss` (bg, surface, text, muted, primary, primary-contrast, error, success), sin escalas de color. Cada proyecto la define ahí, verificando contraste WCAG AA (4.5:1 texto normal, 3:1 texto grande); los componentes no llevan colores propios.
- No crees carpetas vacías: `shared/types`, `utils` y `assets` aparecen cuando hay algo que poner.

## Documentación recomendada

Estructura condicional para proyectos frontend:

```text
docs/
├── README.md
├── code-style.md
├── project-structure.md
├── theme-and-accessibility.md
└── forms-and-integrations.md
```

- `code-style.md`: principios KISS, YAGNI, DRY, SOLID adaptados al stack.
- `project-structure.md`: qué va en cada carpeta y por qué.
- `theme-and-accessibility.md`: tokens, paleta, accesibilidad.
- `forms-and-integrations.md`: contratos con servicios externos (APIs, formularios).

Crea solo documentos pertinentes. Incluye ejemplos cuando aclaren una convención.

## Herramientas

| Para | Herramienta | Fichero |
|---|---|---|
| Paquetes | pnpm | `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml` |
| Formato | Prettier con `prettier-plugin-astro` | `.prettierrc` |
| Lint | ESLint con `typescript-eslint` y `eslint-plugin-astro` | `eslint.config.mjs` |
| Estilos | Stylelint con `stylelint-config-standard-scss` | `.stylelintrc.json` |
| Tipos | `astro check` | `tsconfig.json` |
| Hooks | husky y lint-staged | `.husky/pre-commit` |

`.prettierrc` del template: `semi: true`, `singleQuote: true`, `trailingComma: "es5"`, `printWidth: 100`.

## Ficheros obligatorios del template

- `AGENTS.md` (reglas) y `CLAUDE.md` (solo apunta a `AGENTS.md`).
- `.gitignore` con `.env`, `.env.*` (permitiendo `.env.example`), `node_modules`, `dist` y `.astro`.
- `.env.example`, `mise.toml`, `README.md`.
- `.github/workflows/`, `.github/dependabot.yml` y `CODEOWNERS`.
- `.claude/settings.json` y `opencode.json` con las denegaciones de secretos y volcados.
- commitlint con `@commitlint/config-conventional` en el hook `commit-msg`.
- Tests: Vitest para lógica. Playwright para flujos clave (pendiente en la plantilla actual).

## Despliegue: Worker o contenedor

El proyecto debe tener **uno u otro, no ambos**. Durante la auditoría:

### Si el proyecto es Worker:

**Debe existir:**
- `wrangler.jsonc` en la raíz
- `wrangler` como dependencia de desarrollo
- Variable de repositorio `DEPLOY_TARGET=worker` (configurada automáticamente durante la creación)
- Secretos de repositorio: `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID` (solicitados y configurados automáticamente)

**NO debe existir** (borrado automáticamente durante la creación):
- `Dockerfile`
- `compose.yaml`, `compose.prod.yaml`
- `nginx.conf`

### Si el proyecto es contenedor (referencia):

**Debe existir:**
- `Dockerfile`
- `compose.yaml`, `compose.prod.yaml`
- `nginx.conf` (si sirve estáticos)
- Variable de repositorio `DEPLOY_TARGET=container` (configurada automáticamente durante la creación)

**NO debe existir** (borrado automáticamente si existe):
- `wrangler.jsonc`
- `wrangler` como dependencia

### Pipelines de CI/CD

Según el tipo de despliegue, los pipelines deben incluir solo lo pertinente:

**Worker:**
- `wrangler versions upload` en dev
- `wrangler deploy` al etiquetar `v*`
- Sin pasos de Docker build/push

**Contenedor:**
- Docker build y push a GHCR
- Sin referencias a Wrangler

## Formulario de contacto

El formulario envía un `POST` a `/api/contact`. En la plantilla Astro, el servicio que lo procesa es un proyecto aparte (`email-contact-api`). Por tanto:

- **Auditoría frontend:** revisa la integración desde la landing (validación de cliente, manejo de errores, UX del formulario).
- **Auditoría backend:** revisa las protecciones del endpoint (validación en servidor, límites de peticiones, Turnstile, etc.).

No mezcles ambos lados a menos que el usuario pida expresamente una auditoría completa.
