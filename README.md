# Skills Hub Neblion

Catálogo de skills para el equipo de Neblion Code. Cada skill vive en su propio directorio dentro de `skills/`.

## Skills disponibles

| Skill | Versión | Descripción |
|-------|---------|-------------|
| [`equipo-convenciones`](./skills/equipo-convenciones/SKILL.md) | 0.2.1 | Convenciones de código, estructura de repos, flujo Git, CI y seguridad del equipo. |

## Instalación

Cada skill se instala de forma independiente con [skills](https://skills.sh/), el gestor de skills para asistentes de IA (Claude Code, OpenCode, Cursor…).

### Instalación por tag (recomendado)

El tag fija la versión instalada, así que todo el equipo instala la misma versión y no les afecta un release posterior.

```bash
npx skills@latest add \
  Neblion-Code/skills-hub-neblion@skill-equipo-convenciones-v0.2.1 \
  --skill equipo-convenciones
```

El comando se puede partir en varias líneas con `\` para que sea más legible.

**Qué hace cada parte:**

| Parte | Significado |
|---|---|
| `Neblion-Code/skills-hub-neblion` | El repo del catálogo |
| `@skill-equipo-convenciones-v0.2.1` | El tag que fija la versión |
| `--skill equipo-convenciones` | La skill concreta a instalar del repo |

**Opciones útiles:**

```bash
# Instalar en todos los agentes detectados a la vez
npx skills@latest add Neblion-Code/skills-hub-neblion@skill-equipo-convenciones-v0.2.1 \
  --skill equipo-convenciones --agent '*'

# Instalación global (usuario) en vez de por proyecto
npx skills@latest add Neblion-Code/skills-hub-neblion@skill-equipo-convenciones-v0.2.1 \
  --skill equipo-convenciones --global

# Ver qué skills hay en el repo sin instalar nada
npx skills@latest add Neblion-Code/skills-hub-neblion --list
```

### Ejemplo de uso

Una vez instalada, la skill se activa automáticamente cuando:

- Creas un proyecto desde las plantillas de la organización
- Auditas un proyecto existente (frontend o backend)
- Programas, pruebas o revisas código (Astro, Nuxt, FastAPI)
- Preparas commits o PRs
- Tocas Docker, CI, logs o datos de clientes

Para invocar la skill explícitamente:

```
usa la skill equipo-convenciones
```

Para usar una skill sin instalarla, genera un prompt con `skills use`:

```bash
npx skills@latest use \
  Neblion-Code/skills-hub-neblion@skill-equipo-convenciones-v0.2.1 \
  --skill equipo-convenciones
```

### Instalación manual (sin `skills`)

Si prefieres gestionarlo a mano, copia el directorio de la skill a tu carpeta de skills local:

```bash
# Para Claude Code
cp -r skills-hub-neblion/skills/equipo-convenciones ~/.claude/skills/

# Para OpenCode
cp -r skills-hub-neblion/skills/equipo-convenciones ~/.opencode/skills/
```

Para desarrollo, un enlace simbólico hace que los cambios del repo se reflejen automáticamente:

```bash
# Para Claude Code
ln -s $(pwd)/skills/equipo-convenciones ~/.claude/skills/equipo-convenciones

# Para OpenCode
ln -s $(pwd)/skills/equipo-convenciones ~/.opencode/skills/equipo-convenciones
```

## Actualización

### Actualizar con `skills`

Si instalaste por tag, `skills` gestiona el versionado por ti:

```bash
# Actualizar todas las skills instaladas
npx skills@latest update

# Actualizar solo una
npx skills@latest update equipo-convenciones

# Solo las globales
npx skills@latest update --global
```

### Actualizar a una versión concreta

Para fijar o cambiar de versión, reinstala desde el tag que quieras:

```bash
npx skills@latest add \
  Neblion-Code/skills-hub-neblion@skill-equipo-convenciones-v0.2.1 \
  --skill equipo-convenciones --force
```

`--force` es necesario si la skill ya está instalada; sin él, `skills` no la reinstala.

### Actualizar una instalación manual

```bash
cd skills-hub-neblion
git pull origin main
```

Y después sincroniza la copia local:

- **Si copiaste**: repite el `cp -r` para sobreescribir.
- **Si enlazaste**: los cambios se reflejan automáticamente.

### Ver la versión instalada

```bash
# Con skills
npx skills@latest list

# Leyendo el frontmatter de la copia local
head -10 ~/.claude/skills/equipo-convenciones/SKILL.md
```

Los cambios de cada skill están registrados en su `CHANGELOG.md`:

```bash
cat skills/equipo-convenciones/CHANGELOG.md
```

## Desinstalar

Si no quieres usar la skill, quítala con:

```bash
# Vista general de las skills instaladas
npx skills@latest list

# Quitar una skill concreta
npx skills@latest remove equipo-convenciones

# Quitar todas las skills instaladas
npx skills@latest remove --all
```

Para una instalación manual, borra el directorio:

```bash
# Para Claude Code
rm -rf ~/.claude/skills/equipo-convenciones

# Para OpenCode
rm -rf ~/.opencode/skills/equipo-convenciones
```

Si usaste un enlace simbólico, borra el enlace (no el destino):

```bash
rm ~/.claude/skills/equipo-convenciones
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

El workflow crea el tag `skill-<nombre>-v<version>` y lo sube. Si el tag ya existe, falla. No hace falta crear el tag a mano.

Cada tag publicado se instala con:

```bash
npx skills@latest add \
  Neblion-Code/skills-hub-neblion@skill-<nombre>-v<version> \
  --skill <nombre>
```

## Contribuciones

1. Crea una rama desde `dev`: `git checkout -b feat/nueva-skill dev`
2. Desarrolla la skill en su propio directorio dentro de `skills/`
3. Ejecuta `python scripts/validate_skills.py` antes de abrir la PR
4. Haz un PR hacia `dev` (no hacia `main`)
5. Sigue las convenciones de la skill `equipo-convenciones`

## Licencia

Ver `LICENSE` en cada skill individual.
