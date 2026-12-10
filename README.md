# Skills Hub Neblion

Catálogo de skills para el equipo de Neblion Code. Cada skill vive en su propio directorio.

## Skills disponibles

| Skill | Descripción |
|-------|-------------|
| [`equipo-convenciones`](./equipo-convenciones/) | Convenciones de código, estructura de repos, flujo Git, CI y seguridad del equipo. |

## Instalación

Cada skill se instala de forma independiente en el asistente de IA (Claude Code u OpenCode).

### Método 1: Copiar la skill (recomendado)

Copia el directorio de la skill que quieras usar a tu carpeta de skills local:

```bash
# Para Claude Code
cp -r skills-hub-neblion/equipo-convenciones ~/.claude/skills/

# Para OpenCode
cp -r skills-hub-neblion/equipo-convenciones ~/.opencode/skills/
```

### Método 2: Enlace simbólico (para desarrollo)

Si quieres que los cambios en el repo se reflejen automáticamente:

```bash
# Para Claude Code
ln -s $(pwd)/equipo-convenciones ~/.claude/skills/equipo-convenciones

# Para OpenCode
ln -s $(pwd)/equipo-convenciones ~/.opencode/skills/equipo-convenciones
```

## Uso

Una vez instalada, la skill se activa automáticamente cuando:

- Creas un proyecto desde las plantillas de la organización
- Auditas un proyecto existente
- Programas, pruebas o revisas código (Astro, FastAPI)
- Preparas commits o PRs
- Tocas Docker, CI, logs o datos de clientes

También puedes invocarla explícitamente con:

```
usa la skill equipo-convenciones
```

## Actualización

Cuando se publique una nueva versión de una skill:

1. **Actualiza el repo del catálogo:**

   ```bash
   cd skills-hub-neblion
   git pull origin main
   ```

2. **Sincroniza las skills instaladas:**

   - **Si copiaste** (método 1): repite el `cp -r` para sobreescribir.
   - **Si enlazaste** (método 2): los cambios se reflejan automáticamente.

### Ver la versión actual

Cada skill tiene un campo `version` en su frontmatter:

```bash
head -10 equipo-convenciones/SKILL.md
```

## Estructura del repo

```
skills-hub-neblion/
├── equipo-convenciones/     # Skill de convenciones del equipo
│   ├── SKILL.md
│   ├── references/
│   └── README.md
├── <otra-skill>/            # Futuras skills
└── README.md
```

## Contribuciones

1. Crea una rama desde `dev`: `git checkout -b feat/nueva-skill dev`
2. Desarrolla la skill en su propio directorio
3. Haz un PR hacia `dev` (no hacia `main`)
4. Sigue las convenciones de la skill `equipo-convenciones`

## Licencia

Ver `LICENSE` en cada skill individual.
