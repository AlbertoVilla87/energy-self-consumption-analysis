# Guía de Uso del Data Loader

## Descripción General

El módulo `src/data_loader.py` proporciona funciones para cargar, procesar y combinar datos de generación fotovoltaica (PVGIS) y consumo eléctrico (formato español).

## Características Principales

- Carga de datos PVGIS en formato JSON
- Carga de datos de consumo en formato CSV español
- Alineación temporal automática entre datasets
- Creación de años típicos a partir de datos multi-anuales
- Cálculo automático de métricas de balance energético

---

## Formatos de Entrada

### 1. Generación Fotovoltaica (PVGIS JSON)

**Archivo**: `data/raw/generation.json`

**Formato**:
```json
{
    "outputs": {
        "hourly": [
            {
                "time": "20220101:0010",
                "P": 0.0,
                "G(i)": 0.0,
                "H_sun": 0.0,
                "T2m": 5.61,
                "WS10m": 1.52,
                "Int": 0.0
            }
        ]
    }
}
```

**Características**:
- Timestamp en formato `YYYYMMDD:HHmm` (UTC)
- Potencia en kW
- Variables meteorológicas incluidas

### 2. Consumo Eléctrico (CSV Español)

**Archivo**: `data/raw/consumption.csv`

**Formato**:
```csv
CUPS;Fecha;Hora;Consumo_kWh;Metodo_obtencion
ES0021000043883530QX;01/03/2025;1;2,917;R
ES0021000043883530QX;01/03/2025;2;1,562;R
```

**Características**:
- Separador: punto y coma (`;`)
- Decimal: coma (`,`)
- Fecha: `DD/MM/YYYY`
- Hora: 1-24 (hora 1 = 00:00-01:00)
- Método: R (Real), E (Estimado)

---

## Funciones Principales

### 1. `load_generation(filepath)`

Carga datos de generación fotovoltaica desde archivo PVGIS JSON.

```python
from src.data_loader import load_generation

# Cargar datos de generación
generation_df = load_generation('data/raw/generation.json')

print(generation_df.head())
```

**Retorna DataFrame con columnas**:
- `generation_kwh`: Potencia generada (kWh por hora)
- `irradiance_w_m2`: Irradiancia en plano inclinado (W/m²)
- `sun_height_deg`: Altura del sol (grados)
- `temp_celsius`: Temperatura del aire (°C)
- `wind_speed_ms`: Velocidad del viento (m/s)

**Índice**: `datetime` (UTC)

### 2. `load_consumption(filepath)`

Carga datos de consumo eléctrico desde CSV español.

```python
from src.data_loader import load_consumption

# Cargar datos de consumo
consumption_df = load_consumption('data/raw/consumption.csv')

print(consumption_df.head())
```

**Retorna DataFrame con columnas**:
- `consumption_kwh`: Consumo eléctrico (kWh por hora)
- `cups`: Identificador CUPS
- `metodo`: Método de obtención (R/E)

**Índice**: `datetime` (UTC)

### 3. `load_energy_data()` - Función Principal

Carga y combina ambos datasets con alineación temporal y cálculo de métricas.

```python
from src.data_loader import load_energy_data

# Cargar y combinar datos
df = load_energy_data(
    generation_path='data/raw/generation.json',
    consumption_path='data/raw/consumption.csv',
    align_method='outer',
    typical_year_method=None,
    fill_value=0.0
)

print(df.head())
print(df.columns)
```

**Parámetros**:

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| `generation_path` | str/Path | `"data/raw/generation.json"` | Ruta al archivo PVGIS JSON |
| `consumption_path` | str/Path | `"data/raw/consumption.csv"` | Ruta al archivo CSV de consumo |
| `align_method` | str | `"outer"` | Método de combinación (ver tabla abajo) |
| `typical_year_method` | str/None | `None` | Método para crear año típico (ver tabla abajo) |
| `fill_value` | float | `0.0` | Valor para datos faltantes |

**Métodos de alineación (`align_method`)**:

| Método | Descripción | Uso recomendado |
|--------|-------------|-----------------|
| `'inner'` | Solo timestamps presentes en **ambos** datasets | Análisis de períodos con datos completos |
| `'outer'` | **Todos** los timestamps de ambos datasets | Análisis completo (rellena con 0 o `fill_value`) |
| `'left'` | Todos los timestamps de **generación** | Análisis centrado en producción solar |
| `'right'` | Todos los timestamps de **consumo** | Análisis centrado en consumo |

**Retorna DataFrame con columnas**:

| Columna | Descripción | Unidad |
|---------|-------------|--------|
| `generation_kwh` | Energía generada | kWh/hora |
| `consumption_kwh` | Energía consumida | kWh/hora |
| `irradiance_w_m2` | Irradiancia solar | W/m² |
| `sun_height_deg` | Altura del sol | grados |
| `temp_celsius` | Temperatura | °C |
| `wind_speed_ms` | Velocidad del viento | m/s |
| `cups` | Identificador CUPS | - |
| `metodo` | Método obtención | R/E |
| **`net_balance_kwh`** | **Generación - Consumo** | **kWh/hora** |
| **`self_consumption_kwh`** | **min(Gen, Cons)** | **kWh/hora** |
| **`surplus_kwh`** | **Excedentes exportados** | **kWh/hora** |
| **`deficit_kwh`** | **Déficit importado** | **kWh/hora** |

---

## Creación de Año Típico

### 4. `create_typical_year(df, value_col, method)`

Cuando tus datos abarcan múltiples años (ej. generación 2022-2023, consumo 2025), puedes crear un "año típico" antes de combinarlos.

```python
from src.data_loader import create_typical_year, load_generation

# Cargar datos multi-anuales
generation_df = load_generation('data/raw/generation.json')

# Crear año típico promediando
typical_gen = create_typical_year(
    df=generation_df,
    value_col='generation_kwh',
    method='mean'
)

print(f"Original: {generation_df.index.min()} a {generation_df.index.max()}")
print(f"Típico: {typical_gen.index.min()} a {typical_gen.index.max()}")
```

**Métodos disponibles**:

| Método | Descripción | Resultado |
|--------|-------------|-----------|
| `'first_year'` | Usa el primer año completo | Año específico (ej. 2022) |
| `'last_year'` | Usa el último año completo | Año específico (ej. 2023) |
| `'mean'` | Promedia por día-del-año y hora | Año típico promedio (referencia: 2023) |

**Uso con `load_energy_data()`**:

```python
from src.data_loader import load_energy_data

# Crear año típico automáticamente al cargar
df = load_energy_data(
    typical_year_method='mean'  # Promedia ambos datasets
)

# Ahora df contiene un año típico (365 días × 24 horas)
print(f"Total registros: {len(df)}")  # ~8760 horas
print(f"Período: {df.index.min()} a {df.index.max()}")
```

---

## Configuración de Logging

Antes de ejecutar los ejemplos, configura el logging:

```python
from src.logging_config import setup_logging, setup_debug_logging

# Opción 1: Configuración básica (nivel INFO, solo consola)
setup_logging(level="INFO")

# Opción 2: Modo debug con archivo de log
setup_debug_logging(log_file="logs/analysis.log")

# Opción 3: Configuración personalizada
setup_logging(
    level="DEBUG",
    log_file="logs/custom.log",
    format_string="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
```

**Niveles de logging disponibles**:
- `DEBUG`: Información detallada para debugging
- `INFO`: Información general de progreso (recomendado)
- `WARNING`: Solo advertencias y errores
- `ERROR`: Solo errores
- `CRITICAL`: Solo errores críticos

---

## Ejemplos de Uso

### Ejemplo 1: Análisis Básico

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

# Configurar logging
setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Cargar y combinar datos (logs automáticos del módulo)
df = load_energy_data()

# Ver resumen
logger.info("Dataset info:")
logger.info(f"Shape: {df.shape}")
logger.info(f"Columns: {list(df.columns)}")
logger.info(f"Period: {df.index.min()} to {df.index.max()}")

# Estadísticas básicas
logger.info("\nBasic statistics:")
for col in ['generation_kwh', 'consumption_kwh', 'net_balance_kwh']:
    logger.info(f"{col}: mean={df[col].mean():.2f}, sum={df[col].sum():.2f}")
```

### Ejemplo 2: Crear Año Típico Promedio

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Crear año típico promediando todos los años disponibles
# (el módulo data_loader loguea el proceso automáticamente)
df_typical = load_energy_data(
    typical_year_method='mean',  # Promedia por día-hora
    align_method='outer',
    fill_value=0.0
)

# Analizar año típico
total_gen = df_typical['generation_kwh'].sum()
total_cons = df_typical['consumption_kwh'].sum()
total_self_cons = df_typical['self_consumption_kwh'].sum()

logger.info("Typical Year Summary:")
logger.info(f"  Annual generation: {total_gen:,.2f} kWh")
logger.info(f"  Annual consumption: {total_cons:,.2f} kWh")
logger.info(f"  Annual self-consumption: {total_self_cons:,.2f} kWh")
logger.info(f"  Self-consumption rate: {total_self_cons/total_gen*100:.1f}%")
```

### Ejemplo 3: Análisis Solo de Períodos Comunes

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Solo analizar timestamps donde hay datos de ambos
df_common = load_energy_data(
    align_method='inner',  # Solo períodos con ambos datos
    fill_value=0.0
)

logger.info(f"Records with complete data: {len(df_common)}")
logger.info(f"Period: {df_common.index.min()} to {df_common.index.max()}")

# Verificar valores faltantes
null_count = df_common.isnull().sum().sum()
logger.info(f"Null values: {null_count}")
if null_count == 0:
    logger.info("✓ No missing values in merged dataset")
```

### Ejemplo 4: Análisis Mensual

```python
from src.data_loader import load_energy_data

# Cargar datos con año típico
df = load_energy_data(typical_year_method='mean')

# Agregar por mes
monthly = df.resample('M').agg({
    'generation_kwh': 'sum',
    'consumption_kwh': 'sum',
    'self_consumption_kwh': 'sum',
    'surplus_kwh': 'sum',
    'deficit_kwh': 'sum'
})

# Calcular tasas mensuales
monthly['self_consumption_rate'] = (
    monthly['self_consumption_kwh'] / monthly['generation_kwh'] * 100
)
monthly['self_sufficiency_rate'] = (
    monthly['self_consumption_kwh'] / monthly['consumption_kwh'] * 100
)

print(monthly)
```

### Ejemplo 5: Análisis Horario (Perfil Diario)

```python
from src.data_loader import load_energy_data

# Cargar año típico
df = load_energy_data(typical_year_method='mean')

# Extraer hora del día
df['hour'] = df.index.hour

# Perfil horario promedio
hourly_profile = df.groupby('hour').agg({
    'generation_kwh': 'mean',
    'consumption_kwh': 'mean',
    'self_consumption_kwh': 'mean',
    'surplus_kwh': 'mean',
    'deficit_kwh': 'mean'
})

print("Perfil horario promedio:")
print(hourly_profile)

# Visualizar
import plotly.graph_objects as go

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=hourly_profile.index,
    y=hourly_profile['generation_kwh'],
    name='Generación',
    mode='lines+markers'
))
fig.add_trace(go.Scatter(
    x=hourly_profile.index,
    y=hourly_profile['consumption_kwh'],
    name='Consumo',
    mode='lines+markers'
))
fig.update_layout(
    title='Perfil Horario Promedio',
    xaxis_title='Hora del día',
    yaxis_title='kWh',
    hovermode='x unified'
)
fig.show()
```

### Ejemplo 6: Calcular Métricas Anuales

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Cargar datos (el módulo ya logea el resumen automáticamente)
df = load_energy_data(typical_year_method='mean')

# El data_loader ya calcula y logea las métricas principales
# Pero puedes calcular métricas adicionales:

# Totales anuales
total_generation = df['generation_kwh'].sum()
total_consumption = df['consumption_kwh'].sum()
total_self_consumption = df['self_consumption_kwh'].sum()
total_surplus = df['surplus_kwh'].sum()
total_deficit = df['deficit_kwh'].sum()

# Tasas
self_consumption_rate = (total_self_consumption / total_generation) * 100
self_sufficiency_rate = (total_self_consumption / total_consumption) * 100

# Factor de capacidad (asumiendo 7 kWp instalados)
peak_power_kwp = 7.0
hours_per_year = len(df)
theoretical_max = peak_power_kwp * hours_per_year
capacity_factor = (total_generation / theoretical_max) * 100

# Logear resultados adicionales
logger.info("=" * 60)
logger.info("Additional Metrics:")
logger.info(f"  Self-consumption rate: {self_consumption_rate:.1f}%")
logger.info(f"  Self-sufficiency rate: {self_sufficiency_rate:.1f}%")
logger.info(f"  Capacity factor: {capacity_factor:.1f}%")
logger.info(f"  Peak sun hours equivalent: {total_generation/peak_power_kwp:.0f} h/year")
logger.info("=" * 60)
```

---

## Gestión de Períodos Diferentes

### Problema: Datos de Diferentes Años

Tus datos tienen períodos distintos:
- Generación: 2022-2023
- Consumo: 2025 en adelante

### Solución 1: Año Típico (Recomendado)

Crea un año típico promediando ambos datasets:

```python
df = load_energy_data(typical_year_method='mean')
```

Esto:
1. Extrae patrones por mes-día-hora de cada dataset
2. Promedia valores para cada combinación
3. Crea un año de referencia (2023) con datos típicos
4. Permite combinar datasets de diferentes períodos

### Solución 2: Usar Un Año Específico

Si prefieres usar un año real en lugar de promedios:

```python
# Opción A: Usar primer año de cada dataset
df = load_energy_data(typical_year_method='first_year')

# Opción B: Usar último año de cada dataset
df = load_energy_data(typical_year_method='last_year')
```

### Solución 3: Análisis Sin Alineación

Si quieres analizar cada dataset por separado:

```python
from src.data_loader import load_generation, load_consumption

# Cargar por separado
generation = load_generation('data/raw/generation.json')
consumption = load_consumption('data/raw/consumption.csv')

# Analizar generación (2022-2023)
print("Generación:")
print(generation['generation_kwh'].describe())

# Analizar consumo (2025)
print("\nConsumo:")
print(consumption['consumption_kwh'].describe())
```

---

## Gestión de Zona Horaria

### Timestamp UTC

Ambos datasets se cargan en **UTC** por defecto para consistencia.

### Convertir a Hora Local Española

```python
from src.data_loader import load_energy_data

# Cargar datos en UTC
df = load_energy_data()

# Convertir a hora local española (Europe/Madrid)
df.index = df.index.tz_convert('Europe/Madrid')

# Ahora los timestamps están en hora local española
# (Automáticamente aplica CET/CEST según fecha)
print(df.head())
```

**Importante**: España aplica horario de verano (CEST) automáticamente:
- Invierno: UTC+1 (CET)
- Verano: UTC+2 (CEST)

---

## Validación de Datos

### Verificar Datos Cargados

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging
import pandas as pd

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Cargar datos
df = load_energy_data()

# Información general
logger.info("=" * 60)
logger.info("Dataset Information:")
logger.info(f"  Shape: {df.shape}")
logger.info(f"  Columns: {len(df.columns)}")
logger.info(f"  Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# Verificar valores nulos
null_counts = df.isnull().sum()
total_nulls = null_counts.sum()
logger.info(f"\nNull values: {total_nulls}")
if total_nulls > 0:
    logger.warning("Columns with null values:")
    for col, count in null_counts[null_counts > 0].items():
        logger.warning(f"  {col}: {count}")

# Verificar período temporal
logger.info(f"\nTemporal Coverage:")
logger.info(f"  Start: {df.index.min()}")
logger.info(f"  End: {df.index.max()}")
logger.info(f"  Total records: {len(df):,}")
logger.info(f"  Duration: {(df.index.max() - df.index.min()).days} days")

# Detectar gaps temporales
time_diff = df.index.to_series().diff()
gaps = time_diff[time_diff > pd.Timedelta(hours=1)]
if len(gaps) > 0:
    logger.warning(f"⚠️  Detected {len(gaps)} temporal gaps")
    for timestamp, gap_size in gaps.head().items():
        logger.warning(f"  Gap at {timestamp}: {gap_size}")
else:
    logger.info("✓ No temporal gaps detected")

logger.info("=" * 60)
```

### Verificar Consistencia de Métricas

```python
from src.logging_config import setup_logging
from src.data_loader import load_energy_data
import logging

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

df = load_energy_data()

# Verificar fórmulas
logger.info("=" * 60)
logger.info("Metrics Consistency Validation:")

# net_balance = generation - consumption
balance_check = (df['net_balance_kwh'] ==
                 df['generation_kwh'] - df['consumption_kwh'])
if balance_check.all():
    logger.info("✓ Net balance formula is correct")
else:
    logger.error(f"✗ Net balance formula fails in {(~balance_check).sum()} records")

# self_consumption = min(gen, cons)
self_cons_check = (df['self_consumption_kwh'] ==
                   df[['generation_kwh', 'consumption_kwh']].min(axis=1))
if self_cons_check.all():
    logger.info("✓ Self-consumption formula is correct")
else:
    logger.error(f"✗ Self-consumption formula fails in {(~self_cons_check).sum()} records")

# surplus - deficit = net_balance (or very close due to rounding)
check_sum = df['surplus_kwh'] - df['deficit_kwh'] - df['net_balance_kwh']
max_error = abs(check_sum).max()
if max_error < 1e-10:
    logger.info("✓ Surplus/deficit balance is correct")
else:
    logger.warning(f"⚠️  Surplus/deficit balance has max error: {max_error}")

# Check non-negative values
for col in ['generation_kwh', 'consumption_kwh', 'self_consumption_kwh', 'surplus_kwh', 'deficit_kwh']:
    negative_count = (df[col] < 0).sum()
    if negative_count == 0:
        logger.info(f"✓ {col}: All values non-negative")
    else:
        logger.error(f"✗ {col}: {negative_count} negative values found")

logger.info("=" * 60)
```

---

## Troubleshooting

### Error: "FileNotFoundError"

**Problema**: No encuentra el archivo de datos.

**Solución**:
```python
from pathlib import Path

# Verificar que existe
filepath = Path('data/raw/generation.json')
print(f"¿Existe? {filepath.exists()}")

# Usar ruta absoluta
from src.data_loader import load_energy_data

df = load_energy_data(
    generation_path='/absolute/path/to/generation.json',
    consumption_path='/absolute/path/to/consumption.csv'
)
```

### Error: "KeyError" en JSON

**Problema**: El formato JSON no coincide con el esperado.

**Solución**: Verificar estructura del JSON:
```python
import json

with open('data/raw/generation.json') as f:
    data = json.load(f)

print(data.keys())  # Ver claves principales
print(data['outputs'].keys())  # Ver claves de outputs
```

### Error: Separador CSV incorrecto

**Problema**: El CSV no usa `;` como separador.

**Solución**: Editar `load_consumption_spanish()` en `src/data_loader.py` y cambiar el parámetro `sep`.

### Warning: Fechas inválidas (Feb 29 en año no bisiesto)

**Comportamiento esperado**: Al crear año típico con `method='mean'`, el 29 de febrero se descarta automáticamente si el año de referencia (2023) no es bisiesto.

---

## Referencias

- [Documentación formato PVGIS](pvgis-data-format.md)
- [Pandas Time Series Documentation](https://pandas.pydata.org/docs/user_guide/timeseries.html)
- [Pandas Merge Documentation](https://pandas.pydata.org/docs/user_guide/merging.html)
