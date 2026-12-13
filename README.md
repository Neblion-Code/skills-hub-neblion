# Skills Hub Neblion

Catálogo de skills para el equipo de Neblion Code. Cada skill vive en su propio directorio dentro de `skills/`.

## Skills disponibles

| Skill | Versión | Descripción |
|-------|---------|-------------|
| [`equipo-convenciones`](./skills/equipo-convenciones/) | 0.2.1 | Convenciones de código, estructura de repos, flujo Git, CI y seguridad del equipo. |

## Instalación

Cada skill se instala de forma independiente en el asistente de IA (Claude Code u OpenCode).

### Método 1: Copiar la skill (recomendado)

Copia el directorio de la skill que quieras usar a tu carpeta de skills local:

```bash
# Para Claude Code
cp -r skills-hub-neblion/skills/equipo-convenciones ~/.claude/skills/

# Para OpenCode
cp -r skills-hub-neblion/skills/equipo-convenciones ~/.opencode/skills/
```

### Método 2: Enlace simbólico (para desarrollo)

Si quieres que los cambios en el repo se reflejen automáticamente:

```bash
# Para Claude Code
ln -s $(pwd)/skills/equipo-convenciones ~/.claude/skills/equipo-convenciones

# Para OpenCode
ln -s $(pwd)/skills/equipo-convenciones ~/.opencode/skills/equipo-convenciones
```

## Uso

Una vez instalada, la skill se activa automáticamente cuando:

- Creas un proyecto desde las plantillas de la organización
- Auditas un proyecto existente (frontend o backend)
- Programas, pruebas o revisas código (Astro, Nuxt, FastAPI)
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
head -10 skills/equipo-convenciones/SKILL.md
```

Los cambios de cada skill están registrados en su `CHANGELOG.md`:

```bash
cat skills/equipo-convenciones/CHANGELOG.md
```

## Estructura del repo

```
skills-hub-neblion/
├── .github/
│   └── workflows/
│       ├── validate-skills.yml   # Valida la estructura de las skills en cada PR
│       └── release-skills.yml    # Publica una skill (tag + versionado)
├── scripts/
│   └── validate_skills.py        # Comprobación local de frontmatter y SemVer
├── skills/
│   ├── equipo-convenciones/      # Skill de convenciones del equipo
│   │   ├── SKILL.md
│   │   ├── CHANGELOG.md
│   │   └── references/
│   └── <otra-skill>/             # Futuras skills
└── README.md
```

### Requisitos de una skill

Cada skill debe cumplir lo que comprueba `scripts/validate_skills.py`:

- Un directorio en `skills/` con el nombre de la skill.
- `SKILL.md` con frontmatter YAML válido: `name` (igual al nombre del directorio), `description` y `metadata.version` en SemVer estable.
- `CHANGELOG.md` con los cambios de cada versión.

## Validación local

```bash
pip install pyyaml
python scripts/validate_skills.py
```

El CI ejecuta la misma comprobación en cada PR que toque `skills/**` o `scripts/**`.

## Publicar una skill

1. Sube la versión en `metadata.version` del `SKILL.md` y anota los cambios en su `CHANGELOG.md`.
2. Mergea la PR en `dev` y de ahí a `main`.
3. Lanza el workflow **Release Skill** desde `main` con el nombre de la skill.

El workflow crea el tag `skill-<nombre>-v<version>`. Si el tag ya existe, falla.

## Contribuciones

1. Crea una rama desde `dev`: `git checkout -b feat/nueva-skill dev`
2. Desarrolla la skill en su propio directorio dentro de `skills/`
3. Ejecuta `python scripts/validate_skills.py` antes de abrir la PR
4. Haz un PR hacia `dev` (no hacia `main`)
5. Sigue las convenciones de la skill `equipo-convenciones`

## Licencia

Ver `LICENSE` en cada skill individual.
