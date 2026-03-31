# Configuración de uv para el Proyecto

## ¿Qué es uv?

[uv](https://github.com/astral-sh/uv) es un gestor de paquetes y entornos virtuales Python extremadamente rápido desarrollado por Astral (creadores de Ruff). Está escrito en Rust y es hasta **10-100x más rápido** que pip y poetry.

## ¿Por qué uv en lugar de pip/poetry?

| Característica | pip | poetry | uv |
|----------------|-----|--------|-----|
| **Velocidad** | Lento | Moderado | Extremadamente rápido (10-100x) |
| **Resolución de dependencias** | Básica | Completa | Completa y rápida |
| **Lockfile** | No (manual con pip freeze) | Sí (poetry.lock) | Sí (uv.lock) |
| **Gestión de venvs** | Manual | Integrada | Integrada y automática |
| **Compatibilidad** | PyPI | PyPI | PyPI + compatible con pip/poetry |
| **Configuración** | requirements.txt | pyproject.toml | pyproject.toml |
| **Instalación** | Incluido con Python | Instalación separada | Instalación separada |

## Instalación de uv

### macOS y Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Alternativa con pip

```bash
pip install uv
```

### Verificar instalación

```bash
uv --version
```

## Configuración del Proyecto

### Archivos de Configuración

#### `pyproject.toml`

Este archivo define el proyecto y sus dependencias:

```toml
[project]
name = "energy-self-consumption-analysis"
version = "0.1.0"
requires-python = ">=3.8"
dependencies = [
    "pandas>=2.0.0",
    "numpy>=1.24.0",
    "plotly>=5.18.0",
    "pyyaml>=6.0",
    "jupyter>=1.0.0",
    "ipywidgets>=8.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "black>=23.0.0",
    "ruff>=0.1.0",
    "mypy>=1.0.0",
]
```

#### `.python-version`

Especifica la versión de Python del proyecto:

```
3.11
```

uv usará automáticamente esta versión al crear el entorno virtual.

#### `uv.lock`

Archivo generado automáticamente por uv que bloquea las versiones exactas de todas las dependencias (incluidas las transitivas). **Este archivo debe estar en el control de versiones** para garantizar reproducibilidad.

## Uso Básico

### 1. Crear Entorno Virtual e Instalar Dependencias

```bash
# Un solo comando hace todo
uv sync
```

Este comando:
- Crea `.venv/` si no existe
- Instala Python 3.11 si es necesario (usando la versión en `.python-version`)
- Resuelve todas las dependencias
- Genera/actualiza `uv.lock`
- Instala todas las dependencias

### 2. Ejecutar Comandos

**Opción A: Ejecutar sin activar el entorno** (recomendado)

```bash
# Ejecutar Python
uv run python script.py

# Ejecutar módulo
uv run python -m pytest

# Ejecutar comando instalado
uv run jupyter notebook
```

**Opción B: Activar entorno manualmente**

```bash
# Activar
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# Ejecutar normalmente
python script.py
jupyter notebook

# Desactivar
deactivate
```

### 3. Gestionar Dependencias

#### Añadir Dependencias

```bash
# Añadir dependencia de producción
uv add matplotlib

# Añadir dependencia de desarrollo
uv add --dev pytest-cov

# Añadir con versión específica
uv add "pandas>=2.0,<3.0"
```

Esto automáticamente:
- Actualiza `pyproject.toml`
- Resuelve dependencias
- Actualiza `uv.lock`
- Instala el paquete

#### Eliminar Dependencias

```bash
uv remove matplotlib
```

#### Actualizar Dependencias

```bash
# Actualizar todas las dependencias
uv sync --upgrade

# Actualizar paquete específico
uv add --upgrade pandas
```

### 4. Ver Información

```bash
# Listar dependencias instaladas
uv pip list

# Ver árbol de dependencias
uv pip list --tree

# Ver información de un paquete
uv pip show pandas
```

## Workflow de Desarrollo

### Configuración Inicial (Una sola vez)

```bash
# 1. Clonar repositorio
git clone <repo-url>
cd energy-self-consumption-analysis

# 2. Instalar todo con uv
uv sync

# ¡Listo para trabajar!
```

### Desarrollo Diario

```bash
# Ejecutar scripts
uv run python examples/analyze_energy_balance.py

# Ejecutar tests
uv run pytest

# Formatear código
uv run black src/

# Linter
uv run ruff check src/

# Jupyter
uv run jupyter notebook
```

### Añadir Nueva Funcionalidad

```bash
# 1. Necesitas nuevo paquete
uv add scikit-learn

# 2. Usar en tu código
# import sklearn

# 3. Commit con uv.lock actualizado
git add pyproject.toml uv.lock
git commit -m "Add scikit-learn for ML features"
```

## Comparación con Otros Gestores

### Migración desde pip

**Antes (pip + requirements.txt)**:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

**Ahora (uv + pyproject.toml)**:
```bash
uv sync
# ¡Listo! Todo en un comando
```

### Migración desde poetry

**Antes (poetry)**:
```bash
poetry install
poetry add requests
poetry run python script.py
```

**Ahora (uv)**:
```bash
uv sync
uv add requests
uv run python script.py
```

## Ventajas de uv en Este Proyecto

### 1. Velocidad

**Instalación inicial**:
- pip: ~2-3 minutos
- poetry: ~1-2 minutos
- **uv: ~10-20 segundos**

### 2. Reproducibilidad

El archivo `uv.lock` garantiza que todos los desarrolladores tengan exactamente las mismas versiones:

```bash
# En cualquier máquina
uv sync  # Instala versiones exactas de uv.lock
```

### 3. Gestión Simplificada

```bash
# Un solo comando para todo
uv sync

# vs múltiples comandos con pip
python -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Compatible con Ecosistema Python

- Funciona con PyPI sin problemas
- Compatible con `requirements.txt` existentes
- Compatible con `pyproject.toml` estándar
- No requiere cambios en el código

## Troubleshooting

### Error: "command not found: uv"

**Solución**: Instalar uv o añadir a PATH:

```bash
# Reinstalar
curl -LsSf https://astral.sh/uv/install.sh | sh

# Añadir a PATH (macOS/Linux)
export PATH="$HOME/.cargo/bin:$PATH"
```

### Error: "Python version not found"

**Solución**: uv puede instalar Python automáticamente:

```bash
uv python install 3.11
```

### Error: "Failed to resolve dependencies"

**Solución**: Conflicto de dependencias. Revisar `pyproject.toml`:

```bash
# Ver detalles del error
uv sync --verbose

# Forzar reinstalación
rm -rf .venv uv.lock
uv sync
```

### Quiero usar pip/poetry en su lugar

**Solución**: El proyecto sigue siendo compatible:

```bash
# Con pip
pip install -r requirements.txt

# Con poetry
poetry install
```

## Comandos Útiles con Makefile

El proyecto incluye un `Makefile` que simplifica comandos comunes:

```bash
make help          # Ver todos los comandos
make install       # uv sync
make update        # uv sync --upgrade
make run-example   # uv run python examples/analyze_energy_balance.py
make jupyter       # uv run jupyter notebook
make test          # uv run pytest
make format        # uv run black src/
make lint          # uv run ruff check src/
make clean         # Limpiar entorno
```

## Recursos Adicionales

- **Documentación oficial**: https://docs.astral.sh/uv/
- **GitHub**: https://github.com/astral-sh/uv
- **Guía de migración**: https://docs.astral.sh/uv/guides/migration/
- **Comparación con otras herramientas**: https://docs.astral.sh/uv/pip/compatibility/

## Preguntas Frecuentes

### ¿Debo usar uv o pip?

**Recomendamos uv** por velocidad y reproducibilidad, pero pip también funciona.

### ¿Qué pasa con requirements.txt?

Se mantiene por compatibilidad legacy, pero `pyproject.toml` es la fuente principal.

### ¿Debo commitear uv.lock?

**Sí**, `uv.lock` debe estar en git para garantizar reproducibilidad.

### ¿Puedo usar uv con Docker?

Sí, hay soporte oficial:

```dockerfile
FROM python:3.11
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
COPY . .
RUN uv sync
```

### ¿Es uv estable?

Sí, uv está en uso productivo por muchas empresas y es mantenido activamente por Astral.
