## 0.3.0

- Renombrada de `equipo-convenciones` a `team-conventions`: quien la tenga instalada debe desinstalar la antigua y reinstalar con el nombre nuevo.
- Los pipelines se toman de la etiqueta fijada en `PIPELINES_TAG` (clon con `--branch`), no de la rama por defecto.
- Frontend Astro: estructura de Vertical Slicing (`core/`, `shared/`, `features/`, `pages/` solo enrutado) con alias `@core/*`, `@shared/*`, `@features/*`; sin Content Collections.
- Las plantillas de frontend no traen despliegue por defecto: al crear, la skill pregunta siempre Worker o contenedor.

## 0.2.1

- Corrige el ejemplo de commit convencional para que incluya el scope: `feat(scope): añadir formulario de contacto`.

## 0.2.0

- Primera versión compartida por el equipo.