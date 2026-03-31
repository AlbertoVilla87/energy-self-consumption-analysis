# Formato de Datos PVGIS - Generación Fotovoltaica Horaria

## Resumen

Este documento describe el formato de los datos de generación fotovoltaica obtenidos de **PVGIS (Photovoltaic Geographical Information System)** utilizados en este proyecto.

## Tipo de Datos: Hourly Generation Data (NO TMY)

### Diferencia con TMY (Typical Meteorological Year)

| Aspecto | TMY | Hourly Generation Data (Este proyecto) |
|---------|-----|----------------------------------------|
| **Propósito** | Año meteorológico "típico" sintético construido seleccionando meses de diferentes años | Datos reales hora a hora de un período específico |
| **Período** | Meses seleccionados de años 2005-2020 | 2022-2023 completos (datos reales) |
| **Contenido** | Solo variables meteorológicas | Generación FV calculada + meteorología |
| **Uso principal** | Simulaciones de edificios y diseño energético | Análisis de producción FV real y validación |

**Importante**: Nuestros datos **NO** son un TMY, sino series temporales reales de generación fotovoltaica calculadas por PVGIS para nuestra ubicación y configuración específica.

---

## Estructura del Archivo JSON

### 1. Sección `inputs`

Contiene la configuración utilizada para generar los datos de simulación.

#### 1.1 Ubicación (`location`)

```json
{
    "latitude": 39.792,
    "longitude": -4.159,
    "elevation": 662.0
}
```

- **Latitud**: 39.792° N (coordenada decimal)
- **Longitud**: -4.159° E (coordenada decimal)
- **Elevación**: 662 metros sobre el nivel del mar
- **Ubicación aproximada**: Cerca de Toledo, España

#### 1.2 Datos Meteorológicos (`meteo_data`)

```json
{
    "radiation_db": "PVGIS-SARAH3",
    "meteo_db": "ERA5",
    "year_min": 2022,
    "year_max": 2023,
    "use_horizon": true,
    "horizon_db": null,
    "horizon_data": "DEM-calculated"
}
```

| Campo | Valor | Descripción |
|-------|-------|-------------|
| `radiation_db` | `PVGIS-SARAH3` | Base de datos de radiación solar basada en satélite (Surface Solar Radiation Data Set - Heliosat) |
| `meteo_db` | `ERA5` | Base de datos meteorológica de reanálisis del ECMWF (temperatura, viento, etc.) |
| `year_min` | `2022` | Año inicial del período de datos |
| `year_max` | `2023` | Año final del período de datos |
| `use_horizon` | `true` | Se considera el horizonte local (montañas, edificios) |
| `horizon_data` | `DEM-calculated` | Horizonte calculado desde Modelo Digital de Elevación |

**Base de datos PVGIS-SARAH3**:
- Cobertura: Europa, África, parte de Asia y Sudamérica
- Resolución temporal: 30 minutos
- Resolución espacial: ~5 km
- Datos satelitales de alta calidad

**Base de datos ERA5**:
- Reanálisis global del ECMWF
- Variables meteorológicas (temperatura, viento, presión)
- Resolución temporal: 1 hora
- Resolución espacial: ~31 km

#### 1.3 Sistema de Montaje (`mounting_system`)

```json
{
    "fixed": {
        "slope": {
            "value": 19,
            "optimal": false
        },
        "azimuth": {
            "value": 90,
            "optimal": false
        },
        "type": "building-integrated"
    }
}
```

| Parámetro | Valor | Descripción |
|-----------|-------|-------------|
| **Tipo** | `fixed` | Sistema fijo (no seguidor solar) |
| **Inclinación** | `19°` | Ángulo con respecto a la horizontal |
| **Azimut** | `90°` | **Este** (0°=Sur, 90°=Este, -90°=Oeste, 180°=Norte) |
| **Montaje** | `building-integrated` | Integrado en edificio |
| **Optimal** | `false` | NO se calculó el ángulo óptimo, se usó configuración real |

**Nota importante sobre el azimut**: Un valor de 90° significa que los paneles están orientados hacia el **Este**, lo que afecta significativamente la producción (máxima generación por la mañana).

#### 1.4 Módulo Fotovoltaico (`pv_module`)

```json
{
    "technology": "c-Si",
    "peak_power": 7.0,
    "system_loss": 14.0
}
```

| Parámetro | Valor | Descripción |
|-----------|-------|-------------|
| **Tecnología** | `c-Si` | Silicio cristalino (tecnología más común) |
| **Potencia pico** | `7.0 kW` | Potencia nominal del sistema en condiciones STC |
| **Pérdidas del sistema** | `14%` | Pérdidas totales estimadas |

**Pérdidas del sistema incluyen**:
- Pérdidas por temperatura
- Pérdidas por cableado
- Pérdidas del inversor
- Pérdidas por suciedad/sombreado
- Pérdidas por desajuste (mismatch)
- Pérdidas por reflexión

---

### 2. Sección `outputs`

Contiene los datos horarios de generación y meteorología.

#### 2.1 Array `hourly`

Cada elemento representa una hora y contiene las siguientes variables:

```json
{
    "time": "20220101:0010",
    "P": 0.0,
    "G(i)": 0.0,
    "H_sun": 0.0,
    "T2m": 5.61,
    "WS10m": 1.52,
    "Int": 0.0
}
```

| Variable | Unidad | Descripción |
|----------|--------|-------------|
| `time` | `YYYYMMDD:HHmm` | Timestamp UTC en formato PVGIS |
| **`P`** | **W** | **Potencia eléctrica generada por el sistema FV (en vatios)** |
| `G(i)` | W/m² | Irradiancia global en el plano inclinado (19°, azimut 90°) |
| `H_sun` | ° | Altura del sol sobre el horizonte (0° = horizonte, 90° = cenit) |
| `T2m` | °C | Temperatura del aire a 2 metros de altura |
| `WS10m` | m/s | Velocidad del viento a 10 metros de altura |
| `Int` | - | Variable interna PVGIS (interpolación/flag de calidad) |

#### 2.2 Formato del Timestamp

**Formato**: `YYYYMMDD:HHmm`

**Ejemplo**: `20220101:0010`
- **Año**: 2022
- **Mes**: 01 (enero)
- **Día**: 01
- **Hora**: 00
- **Minuto**: 10

**Importante sobre el timestamp**:
- **Zona horaria**: UTC (no horario local)
- **Offset de 10 minutos**: Representa el punto medio del período de integración
  - El valor reportado a las `00:10` corresponde a la integración entre `00:00` y `01:00`
  - Este offset proviene de la base de datos PVGIS-SARAH3

**Para convertir a hora local española**:
- Horario de invierno: UTC + 1 hora
- Horario de verano: UTC + 2 horas

#### 2.3 Variable Principal: Potencia (`P`)

La potencia `P` es la **variable más importante** y representa la salida eléctrica AC del sistema fotovoltaico.

**⚠️ IMPORTANTE: P está en VATIOS (W), no en kilovatios (kW)**

**Cálculo de PVGIS**:
```
P [W] = (Potencia_pico [Wp]) × (G(i) / G_STC) × η_total × factores_corrección
```

Donde:
- `G_STC = 1000 W/m²` (condiciones estándar)
- `η_total` incluye todas las pérdidas del sistema (14%)
- Los factores de corrección incluyen efectos de temperatura, ángulo de incidencia, etc.

**Características**:
- **Unidad**: Vatios (W) - **NO kilovatios**
- Ya incluye todas las pérdidas del sistema
- Representa la potencia AC a la salida del inversor
- Valor 0 durante la noche (cuando `G(i) = 0`)
- Máximo teórico: ~7000 W = 7.0 kW (potencia pico), pero en práctica rara vez se alcanza debido a pérdidas
- **Conversión a energía**: P (W) × 1 hora / 1000 = energía (kWh)

#### 2.4 Variable: Irradiancia en Plano Inclinado (`G(i)`)

**Irradiancia global en el plano de los paneles** (19° inclinación, 90° azimut).

```
G(i) = G_beam(i) + G_diffuse(i) + G_reflected(i)
```

Componentes:
- **G_beam(i)**: Radiación directa proyectada en el plano inclinado
- **G_diffuse(i)**: Radiación difusa del cielo
- **G_reflected(i)**: Radiación reflejada del suelo (albedo)

**Diferencia con G(h)**:
- `G(h)` = irradiancia horizontal (no disponible en nuestros datos)
- `G(i)` = irradiancia en el plano específico de nuestros paneles

**Rango típico**:
- Noche: 0 W/m²
- Día nublado: 100-400 W/m²
- Día claro: 800-1100 W/m²

#### 2.5 Variable: Altura del Sol (`H_sun`)

Ángulo de elevación del sol sobre el horizonte.

| Valor | Significado |
|-------|-------------|
| `H_sun < 0°` | Sol bajo el horizonte (noche) |
| `H_sun = 0°` | Amanecer/atardecer |
| `H_sun = 90°` | Sol en el cenit (mediodía solar en ecuador) |
| `H_sun típico mediodía` | 40-60° en latitud 40°N (España central) |

**Importante**: Afecta directamente a:
- La irradiancia disponible
- El ángulo de incidencia en los paneles
- Las sombras proyectadas

#### 2.6 Variable: Temperatura (`T2m`)

Temperatura del aire a 2 metros sobre el suelo.

**Impacto en generación FV**:
- Las células fotovoltaicas pierden eficiencia con el calor
- Pérdida típica: ~0.4-0.5% por cada °C por encima de 25°C (STC)
- Este efecto **ya está incluido** en el cálculo de `P` de PVGIS

**Rango típico en España central**:
- Invierno: -5°C a 15°C
- Verano: 15°C a 40°C

#### 2.7 Variable: Velocidad del Viento (`WS10m`)

Velocidad del viento a 10 metros de altura.

**Impacto**:
- El viento ayuda a **enfriar los paneles** → mejora eficiencia
- Viento fuerte puede causar vibraciones y suciedad

**Escala de Beaufort**:
- 0-0.5 m/s: Calma
- 1.6-3.3 m/s: Brisa ligera
- 5.5-7.9 m/s: Brisa moderada
- 10.8-13.8 m/s: Viento fresco

---

## Características del Dataset

### Período Temporal

- **Inicio**: 1 de enero de 2022, 00:10 UTC
- **Fin**: 31 de diciembre de 2023, 23:10 UTC
- **Duración**: 2 años completos
- **Total de registros**: ~17,520 horas (365 × 24 × 2)
- **Frecuencia**: Horaria (1 registro/hora)

### Cobertura Temporal

Este dataset proporciona:
- Variación estacional completa (2 ciclos anuales)
- Datos de verano e invierno
- Todos los patrones meteorológicos del período 2022-2023

**No es un TMY**, por lo que:
- Incluye eventos meteorológicos reales de esos años específicos
- Puede no ser representativo de condiciones "típicas" a largo plazo
- Ideal para análisis de rendimiento real vs. condiciones históricas

### Limitaciones

1. **Solo 2 años de datos**: No captura variabilidad interanual completa
2. **Simulación, no medición**: Los valores son calculados, no medidos directamente
3. **Resolución temporal**: Horaria (no sub-horaria)
4. **Resolución espacial**: ~5 km (SARAH3), puede no capturar microclimas
5. **Pérdidas del sistema**: Valor fijo (14%), no dinámico

---

## Ejemplos de Uso

### Ejemplo 1: Registro Nocturno

```json
{
    "time": "20220101:0010",
    "P": 0.0,           // Sin generación
    "G(i)": 0.0,        // Sin radiación solar
    "H_sun": 0.0,       // Sol bajo el horizonte
    "T2m": 5.61,        // 5.61°C (temperatura nocturna)
    "WS10m": 1.52,      // Viento suave
    "Int": 0.0
}
```

**Interpretación**: Es medianoche en invierno, no hay radiación solar y por tanto no hay generación. La temperatura es baja (5.61°C) y hay viento ligero.

### Ejemplo 2: Registro de Día Soleado

```json
{
    "time": "20220621:1210",
    "P": 5.82,          // Generando 5.82 kW
    "G(i)": 892.4,      // Irradiancia alta
    "H_sun": 68.5,      // Sol alto en el cielo
    "T2m": 28.3,        // Temperatura elevada
    "WS10m": 2.4,       // Brisa ligera
    "Int": 0.0
}
```

**Interpretación**: Mediodía de verano (21 junio), el sol está muy alto (68.5°), hay buena irradiancia (892 W/m²) y el sistema genera 5.82 kW. Nota que no alcanza los 7 kW nominales debido a las pérdidas del sistema y temperatura elevada.

### Ejemplo 3: Registro de Día Nublado

```json
{
    "time": "20221115:1210",
    "P": 1.23,          // Generación reducida
    "G(i)": 245.8,      // Irradiancia baja (nubes)
    "H_sun": 32.1,      // Sol bajo (noviembre)
    "T2m": 12.4,        // Temperatura moderada
    "WS10m": 5.2,       // Viento moderado
    "Int": 0.0
}
```

**Interpretación**: Mediodía de noviembre con nubes. A pesar de ser mediodía, la irradiancia es baja (245 W/m²) por nubosidad, resultando en solo 1.23 kW de generación.

---

## Procesamiento y Análisis

### Conversión de Formato

El timestamp PVGIS puede convertirse a datetime de Python:

```python
from datetime import datetime

def parse_pvgis_time(time_str):
    """
    Convierte timestamp PVGIS a datetime.
    Ejemplo: '20220101:0010' -> datetime(2022, 1, 1, 0, 10)
    """
    return datetime.strptime(time_str, "%Y%m%d:%H%M")
```

### Cálculo de Energía Generada

La potencia `P` está en kW. Para obtener energía (kWh) por hora:

```python
# Como cada registro representa 1 hora
energia_hora = P  # kWh = kW × 1 hora
```

Para energía diaria:
```python
energia_diaria = sum(P_horarias)  # suma de 24 valores horarios
```

### Agregaciones Útiles

- **Energía mensual**: Suma de `P` para cada mes
- **Factor de capacidad**: `P_promedio / P_pico`
- **Horas de sol equivalente**: `Energía_total / P_pico`
- **Producción específica**: `kWh / kWp` (kWh generados por kWp instalado)

---

## Referencias

### PVGIS

- **Web oficial**: [https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en)
- **Aplicación web**: [https://re.jrc.ec.europa.eu/pvg_tools/en/](https://re.jrc.ec.europa.eu/pvg_tools/en/)

### Bases de Datos

- **SARAH-3**: Pfeifroth, U., et al. (2022). Surface solar radiation data record - Heliosat (SARAH) - Edition 3. DOI: 10.5676/EUM_SAF_CM/SARAH/V003
- **ERA5**: Hersbach, H., et al. (2020). The ERA5 global reanalysis. DOI: 10.1002/qj.3803

### Publicaciones Científicas

- Huld, T., et al. (2012). "A new solar radiation database for estimating PV performance in Europe and Africa". Solar Energy, 86(6), 1803-1815.
- Huld, T., et al. (2018). "Assembling Typical Meteorological Year Data Sets for Building Energy Performance Using Reanalysis and Satellite-Based Data". Atmosphere, 9(2), 53. DOI: 10.3390/atmos9020053

---

## Notas Adicionales

### Zona Horaria y Horario de Verano

Los datos están en **UTC**. Para análisis con hora local española:

```python
import pytz
from datetime import datetime

# Convertir UTC a hora local española
utc_time = datetime(2022, 1, 1, 0, 10, tzinfo=pytz.UTC)
spain_tz = pytz.timezone('Europe/Madrid')
local_time = utc_time.astimezone(spain_tz)
```

España automáticamente aplica horario de verano (CEST) desde último domingo de marzo hasta último domingo de octubre.

### Calidad de Datos

PVGIS proporciona datos de alta calidad, pero siempre hay incertidumbre:
- **Radiación**: ±5-10% (datos satelitales)
- **Temperatura**: ±1-2°C (reanálisis)
- **Potencia generada**: ±10-15% vs. mediciones reales

Para validación precisa, comparar con datos medidos in-situ.
