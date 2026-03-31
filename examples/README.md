# Examples

Scripts de ejemplo que demuestran el uso de los módulos del proyecto.

## Scripts Disponibles

### `analyze_energy_balance.py`

Script completo de análisis de balance energético con logging configurado.

**Características**:
- Configuración automática de logging (consola + archivo)
- Carga y merge de datos con creación de año típico
- Análisis mensual agregado
- Perfil horario promedio
- Métricas de rendimiento del sistema
- Análisis de cobertura energética

**Ejecución**:
```bash
python examples/analyze_energy_balance.py
```

**Salida**:
- Logs en consola con nivel INFO
- Archivo de log: `logs/energy_analysis.log`
- Resumen completo de métricas energéticas

**Ejemplo de salida**:
```
2026-03-30 10:30:15 - __main__ - INFO - ================================================================================
2026-03-30 10:30:15 - __main__ - INFO - Energy Balance Analysis
2026-03-30 10:30:15 - __main__ - INFO - ================================================================================
2026-03-30 10:30:15 - __main__ - INFO -
[1] Loading and merging datasets...
2026-03-30 10:30:15 - src.data_loader - INFO - Loading PVGIS generation data from: data/raw/generation.json
2026-03-30 10:30:16 - src.data_loader - INFO - Loaded generation data: 17520 records from 2022-01-01 00:10:00+00:00 to 2023-12-31 23:10:00+00:00
...
2026-03-30 10:30:18 - src.data_loader - INFO - Energy Balance Summary:
2026-03-30 10:30:18 - src.data_loader - INFO -   Total generation: 9,245.67 kWh
2026-03-30 10:30:18 - src.data_loader - INFO -   Total consumption: 12,450.32 kWh
2026-03-30 10:30:18 - src.data_loader - INFO -   Self-consumption: 6,789.45 kWh (73.4% of generation)
...
```

## Creando tus Propios Scripts

### Plantilla Básica

```python
#!/usr/bin/env python3
"""Tu script de análisis."""

import logging
from pathlib import Path
import sys

# Añadir src al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.logging_config import setup_logging
from src.data_loader import load_energy_data


def main():
    """Función principal."""
    # Configurar logging
    setup_logging(level="INFO")
    logger = logging.getLogger(__name__)

    logger.info("Iniciando análisis...")

    # Cargar datos
    df = load_energy_data(typical_year_method='mean')

    # Tu análisis aquí
    logger.info(f"Total registros: {len(df):,}")

    # Más análisis...

    logger.info("Análisis completado!")


if __name__ == "__main__":
    main()
```

### Buenas Prácticas

1. **Siempre configura logging al inicio**:
   ```python
   from src.logging_config import setup_logging
   setup_logging(level="INFO", log_file="logs/mi_analisis.log")
   ```

2. **Usa logger en lugar de print**:
   ```python
   # ❌ No uses print
   print(f"Total: {total}")

   # ✓ Usa logger
   logger.info(f"Total: {total}")
   ```

3. **Niveles de logging apropiados**:
   ```python
   logger.debug("Información detallada para debugging")
   logger.info("Información general de progreso")
   logger.warning("Advertencia sobre situación anómala")
   logger.error("Error que debe ser atendido")
   logger.critical("Error crítico que detiene la ejecución")
   ```

4. **Manejo de excepciones**:
   ```python
   try:
       df = load_energy_data()
   except FileNotFoundError as e:
       logger.error(f"Archivo no encontrado: {e}")
       return
   except Exception as e:
       logger.exception(f"Error inesperado: {e}")
       raise
   ```

5. **Logging de progreso en loops largos**:
   ```python
   total = len(items)
   for i, item in enumerate(items):
       if i % 100 == 0:
           logger.info(f"Procesando: {i}/{total} ({i/total*100:.1f}%)")
       # procesar item
   ```

## Recursos Adicionales

- [Guía del Data Loader](../docs/data-loader-guide.md): Documentación completa del módulo de carga de datos
- [Formato PVGIS](../docs/pvgis-data-format.md): Especificación del formato de datos de generación
- [Logging Python](https://docs.python.org/3/howto/logging.html): Documentación oficial de logging
