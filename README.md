# Energy Self-Consumption Analysis

Análisis de autoconsumo energético con generación fotovoltaica basado en datos reales de PVGIS y consumo eléctrico.

## Descripción

Este proyecto analiza la viabilidad y rendimiento de sistemas de autoconsumo fotovoltaico, comparando la generación solar con patrones de consumo eléctrico y evaluando el impacto económico bajo diferentes tarifas eléctricas.

**Características principales**:
- Análisis de datos horarios de generación fotovoltaica (PVGIS)
- Evaluación de patrones de consumo eléctrico
- Cálculo de métricas de autoconsumo (autosuficiencia, autoconsumo, excedentes)
- Análisis económico con diferentes tarifas eléctricas
- Visualizaciones interactivas con Plotly

## Datos del Sistema

**Ubicación**: Cerca de Toledo, España (39.792°N, -4.159°E, 662m)

**Sistema fotovoltaico**:
- Potencia pico: 7.0 kW
- Tecnología: Silicio cristalino (c-Si)
- Inclinación: 19°
- Azimut: 90° (orientación Este)
- Pérdidas del sistema: 14%
- Tipo: Integrado en edificio

**Período de datos**: 2022-2023 (2 años completos)

## Estructura del Proyecto

```
.
├── README.md                 # Este archivo
├── pyproject.toml            # Configuración del proyecto y dependencias (uv/pip)
├── requirements.txt          # Dependencias (legacy, usar pyproject.toml)
├── uv.lock                   # Lockfile de dependencias (generado por uv)
├── Makefile                  # Comandos útiles del proyecto
├── .python-version           # Versión de Python del proyecto
├── .gitignore                # Archivos ignorados por git
│
├── data/                     # Datos del proyecto
│   ├── raw/                  # Datos sin procesar
│   │   ├── generation.json   # Generación FV horaria (PVGIS)
│   │   └── consumption.csv   # Consumo eléctrico horario
│   └── tariffs/              # Configuración de tarifas
│       └── tariffs.yaml      # Definición de tarifas eléctricas
│
├── src/                      # Código fuente
│   ├── __init__.py
│   ├── data_loader.py        # Carga y preprocesamiento de datos
│   ├── metrics.py            # Cálculo de métricas de autoconsumo
│   └── tariffs.py            # Gestión de tarifas eléctricas
│
├── notebooks/                # Jupyter notebooks
│   └── solar_analysis.ipynb  # Análisis principal
│
├── examples/                 # Scripts de ejemplo
│   └── analyze_energy_balance.py  # Análisis completo con logging
│
├── docs/                     # Documentación
│   ├── pvgis-data-format.md  # Formato detallado de datos PVGIS
│   └── data-loader-guide.md  # Guía de uso del data loader
│
└── .claude/                  # Configuración de Claude Code
    ├── agents/
    ├── conventions/
    └── skills/
```

## Instalación

### Requisitos

- Python 3.8 o superior
- [uv](https://docs.astral.sh/uv/) (gestor de paquetes ultrarrápido)

### Instalación con uv (Recomendado)

[uv](https://github.com/astral-sh/uv) es un gestor de paquetes y entornos virtuales extremadamente rápido escrito en Rust, hasta 10-100x más rápido que pip y poetry.

#### 1. Instalar uv

**macOS y Linux**:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows**:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Con pip** (alternativa):
```bash
pip install uv
```

#### 2. Clonar el repositorio e instalar

```bash
# Clonar el repositorio
git clone <repository-url>
cd energy-self-consumption-analysis

# Crear entorno virtual e instalar dependencias (automático)
uv sync

# Verificar que todo está correctamente instalado
uv run python scripts/verify_installation.py

# Activar el entorno virtual (opcional, uv run no lo requiere)
source .venv/bin/activate  # macOS/Linux
# o
.venv\Scripts\activate     # Windows
```

**Ventajas de uv**:
- Instalación extremadamente rápida (10-100x más rápido que pip)
- Gestión automática de entornos virtuales
- Resolución de dependencias determinística
- Compatible con `pyproject.toml` y `requirements.txt`
- Sin necesidad de virtualenv/venv por separado

#### 3. Comandos útiles de uv

```bash
# Añadir una nueva dependencia
uv add nombre-paquete

# Añadir dependencia de desarrollo
uv add --dev pytest

# Actualizar todas las dependencias
uv sync --upgrade

# Ejecutar comando en el entorno virtual (sin activar)
uv run python script.py

# Ejecutar script de ejemplo
uv run python examples/analyze_energy_balance.py

# Activar Jupyter
uv run jupyter notebook

# Ver dependencias instaladas
uv pip list
```

**Nota sobre `uv.lock`**: uv genera automáticamente un archivo `uv.lock` que garantiza instalaciones reproducibles. Este archivo debe ser incluido en el control de versiones para que todos los colaboradores tengan exactamente las mismas versiones de dependencias.

#### 4. Usando Makefile (Atajos)

El proyecto incluye un `Makefile` con comandos útiles:

```bash
# Ver todos los comandos disponibles
make help

# Instalar/sincronizar dependencias
make install

# Verificar instalación
make verify

# Ejecutar script de ejemplo
make run-example

# Iniciar Jupyter
make jupyter

# Formatear código
make format

# Linter
make lint

# Limpiar entorno
make clean
```

### Instalación con pip (Alternativa)

Si prefieres usar pip tradicional:

```bash
# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
source .venv/bin/activate  # macOS/Linux
# o
.venv\Scripts\activate     # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### Dependencias principales

- **pandas** (≥2.0.0): Manipulación de datos
- **numpy** (≥1.24.0): Cálculos numéricos
- **plotly** (≥5.18.0): Visualizaciones interactivas
- **pyyaml** (≥6.0): Lectura de configuración de tarifas
- **jupyter** (≥1.0.0): Notebooks interactivos
- **ipywidgets** (≥8.0.0): Widgets interactivos en notebooks

## Uso

### 1. Ejecutar script de análisis de ejemplo

```bash
# Ejecutar script con logging
python examples/analyze_energy_balance.py

# El script generará:
# - Logs en consola (nivel INFO)
# - Archivo de log en logs/energy_analysis.log
# - Análisis completo de balance energético
```

El script `analyze_energy_balance.py` demuestra:
- Configuración de logging
- Carga y merge de datasets con año típico
- Agregación mensual y horaria
- Cálculo de métricas avanzadas
- Análisis de cobertura

### 2. Ejecutar notebooks interactivos

```bash
# Con uv (recomendado)
uv run jupyter notebook

# O con make
make jupyter

# Luego abrir notebooks/solar_analysis.ipynb
```

El notebook `solar_analysis.ipynb` contiene:
- Configuración de logging
- Carga y combinación de datos (JSON + CSV español)
- Creación de año típico promediando múltiples años
- Cálculo de métricas de autoconsumo
- Visualizaciones interactivas con Plotly:
  - Perfiles horarios de generación y consumo
  - Balance energético por hora
  - Distribución de energía (autoconsumo, excedentes, red)
  - Análisis mensual y semanal
  - Correlaciones con variables meteorológicas
- Resumen ejecutivo completo

### 3. Usar módulos de Python directamente

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

# Configurar logging (recomendado al inicio del script)
setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Cargar y combinar datos (logs automáticos del proceso)
df = load_energy_data(
    generation_path='data/raw/generation.json',
    consumption_path='data/raw/consumption.csv',
    typical_year_method='mean'  # Crear año típico
)

# El módulo logea automáticamente:
# - Carga de archivos
# - Creación de año típico
# - Merge de datasets
# - Resumen de balance energético

# Realizar análisis adicional
logger.info(f"Total records: {len(df):,}")
logger.info(f"Date range: {df.index.min()} to {df.index.max()}")
```

## Datos

### Datos de Generación Fotovoltaica

Los datos de generación provienen de **PVGIS (Photovoltaic Geographical Information System)** del Joint Research Centre de la Comisión Europea.

**Archivo**: `data/raw/generation.json`

**Contenido**:
- Datos horarios de generación fotovoltaica (2022-2023)
- Variables: Potencia (kW), irradiancia, temperatura, viento
- Formato: JSON con configuración del sistema e historial horario

**Para más detalles**: Ver [`docs/pvgis-data-format.md`](docs/pvgis-data-format.md)

### Datos de Consumo Eléctrico

**Archivo**: `data/raw/consumption.csv`

Contiene el registro horario de consumo eléctrico del hogar/instalación.

### Tarifas Eléctricas

**Archivo**: `data/tariffs/tariffs.yaml`

Define las diferentes tarifas eléctricas para análisis económico (PVPC, discriminación horaria, tarifa plana, etc.).

## Logging

El proyecto utiliza el módulo estándar `logging` de Python en lugar de `print` statements para mejor control y trazabilidad.

### Configuración Básica

```python
from src.logging_config import setup_logging

# Nivel INFO (recomendado para uso normal)
setup_logging(level="INFO")

# Nivel DEBUG (para desarrollo y debugging)
setup_logging(level="DEBUG", log_file="logs/debug.log")

# Nivel WARNING (para salida mínima)
setup_logging(level="WARNING")
```

### Niveles de Logging

- **DEBUG**: Información detallada para debugging (incluye detalles de procesamiento)
- **INFO**: Información general de progreso (recomendado para uso normal)
- **WARNING**: Advertencias y errores
- **ERROR**: Solo errores
- **CRITICAL**: Solo errores críticos

### Logging Automático

El módulo `data_loader.py` logea automáticamente:
- Carga de archivos (rutas, número de registros, períodos temporales)
- Creación de año típico (método usado, años originales, resultados)
- Merge de datasets (método de alineación, registros resultantes)
- Resumen de balance energético (generación, consumo, autoconsumo, excedentes, déficit)

**Ejemplo de salida con nivel INFO**:
```
2026-03-30 10:30:15 - src.data_loader - INFO - Loading PVGIS generation data from: data/raw/generation.json
2026-03-30 10:30:16 - src.data_loader - INFO - Loaded generation data: 17520 records from 2022-01-01 00:10:00+00:00 to 2023-12-31 23:10:00+00:00
2026-03-30 10:30:16 - src.data_loader - INFO - Loading consumption data from: data/raw/consumption.csv
2026-03-30 10:30:17 - src.data_loader - INFO - Loaded consumption data: 720 records from 2025-03-01 00:00:00+00:00 to 2025-03-30 23:00:00+00:00
2026-03-30 10:30:17 - src.data_loader - INFO - Creating typical year using method: mean
2026-03-30 10:30:18 - src.data_loader - INFO - Merging datasets using 'outer' method...
2026-03-30 10:30:18 - src.data_loader - INFO - Energy Balance Summary:
2026-03-30 10:30:18 - src.data_loader - INFO -   Total generation: 9,245.67 kWh
2026-03-30 10:30:18 - src.data_loader - INFO -   Total consumption: 12,450.32 kWh
2026-03-30 10:30:18 - src.data_loader - INFO -   Self-consumption: 6,789.45 kWh (73.4% of generation)
```

---

## Módulos Principales

### `src/logging_config.py`

Configuración centralizada de logging.

**Funciones**:
- `setup_logging(level, log_file, format_string)`: Configuración personalizada
- `setup_debug_logging(log_file)`: Configuración rápida para debugging
- `setup_production_logging(log_file)`: Configuración para producción
- `setup_quiet_logging()`: Salida mínima (solo warnings/errors)

### `src/data_loader.py`

Funciones para cargar y preprocesar datos de generación y consumo.

**Funciones principales**:
- `load_generation_data(filepath)`: Carga datos JSON de PVGIS
- `load_consumption_data(filepath)`: Carga datos CSV de consumo
- Conversión de timestamps y alineación temporal

### `src/metrics.py`

Cálculo de métricas de autoconsumo energético.

**Métricas calculadas**:
- **Tasa de autoconsumo**: % de generación consumida directamente
- **Tasa de autosuficiencia**: % de consumo cubierto por FV
- **Excedentes**: Energía exportada a la red
- **Déficit**: Energía importada de la red
- **Factor de capacidad**: Rendimiento del sistema FV

### `src/tariffs.py`

Gestión de tarifas eléctricas y cálculo de costes.

**Funcionalidades**:
- Carga de tarifas desde YAML
- Aplicación de precios por período horario
- Cálculo de facturación con y sin autoconsumo
- Análisis de ahorro económico

## Métricas de Autoconsumo

### Definiciones

```
Autoconsumo directo = min(Generación, Consumo)
Excedentes = max(0, Generación - Consumo)
Déficit = max(0, Consumo - Generación)
```

### Indicadores

- **Tasa de autoconsumo** = (Autoconsumo directo / Generación total) × 100%
  - Indica qué porcentaje de la energía generada se consume instantáneamente

- **Tasa de autosuficiencia** = (Autoconsumo directo / Consumo total) × 100%
  - Indica qué porcentaje del consumo se cubre con generación propia

- **Factor de capacidad** = (Energía generada / Potencia pico × Horas) × 100%
  - Indica el rendimiento del sistema FV respecto a su potencia nominal

## Análisis Económico

El proyecto permite evaluar:
- Coste de electricidad sin autoconsumo
- Coste con autoconsumo (considerando excedentes)
- Ahorro económico anual
- Retorno de inversión (ROI)
- Período de amortización

Se pueden configurar diferentes tarifas en `data/tariffs/tariffs.yaml` para comparar escenarios.

## Documentación Adicional

- **[Configuración de uv](docs/uv-setup.md)**: Guía completa de instalación y uso de uv, comparación con pip/poetry, troubleshooting y mejores prácticas.
- **[Guía del Data Loader](docs/data-loader-guide.md)**: Documentación completa del módulo de carga de datos con ejemplos de uso y logging.
- **[Formato de datos PVGIS](docs/pvgis-data-format.md)**: Documentación detallada del formato JSON de generación fotovoltaica, variables, bases de datos y ejemplos de uso.

## Referencias

### PVGIS

- **Web oficial**: [PVGIS - Joint Research Centre](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en)
- **Aplicación web**: [PVGIS Tools](https://re.jrc.ec.europa.eu/pvg_tools/en/)

### Bases de Datos Utilizadas

- **PVGIS-SARAH3**: Base de datos de radiación solar por satélite (Europa, África)
- **ERA5**: Reanálisis meteorológico del ECMWF (temperatura, viento)

### Publicaciones Científicas

- Huld, T., et al. (2018). "Assembling Typical Meteorological Year Data Sets for Building Energy Performance Using Reanalysis and Satellite-Based Data". *Atmosphere*, 9(2), 53. DOI: [10.3390/atmos9020053](https://doi.org/10.3390/atmos9020053)
- Huld, T., et al. (2012). "A new solar radiation database for estimating PV performance in Europe and Africa". *Solar Energy*, 86(6), 1803-1815.

## Notas

- Los datos de generación son **simulados** por PVGIS basándose en datos satelitales y reanálisis, no son mediciones directas
- Los datos corresponden a los años **2022-2023** específicamente, no representan un "año típico" (TMY)
- Los timestamps están en **UTC**, considerar conversión a hora local española (UTC+1/+2) para análisis
- El sistema tiene orientación **Este** (azimut 90°), lo que afecta el perfil de generación (máxima producción por la mañana)

## Contribuciones

Para contribuir al proyecto:
1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Añade nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

[Especificar licencia del proyecto]

## Contacto

[Información de contacto del autor/mantenedor]

---

**Última actualización**: Marzo 2026
