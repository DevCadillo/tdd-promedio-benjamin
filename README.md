# Actividad 4 - Desarrollo guiado por pruebas (TDD)

## Autor

Benjamin Cadillo

## Descripción

Implementación de una función para calcular y validar el promedio
de notas utilizando los ciclos rojo, verde y refactorizar.

## Requisitos

- Python 3.10 o superior
- pytest

## Ejecutar con unittest

Desde la raíz del repositorio:

```bash
cd unittest
python -m unittest -v
```

## Ejecutar con pytest

Desde la raíz del repositorio:

```bash
cd pytest
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r ../requirements.txt
python -m pytest -v
```

## Reglas de validación

- Las notas deben estar entre 0 y 100.
- Una lista vacía genera ValueError.
- El promedio se redondea a dos decimales.

## Uso de inteligencia artificial

Se utilizó ChatGPT como apoyo para organizar el procedimiento.
Las pruebas y los resultados deben comprobarse de manera local.
