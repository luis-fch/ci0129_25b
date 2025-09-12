# Tarea 3

<!-- TOC -->

- [Tarea 3](#tarea-3)
  - [Descripción de la tarea](#descripci%C3%B3n-de-la-tarea)
    - [Algoritmos a implementar](#algoritmos-a-implementar)
    - [Comparativa a realizar](#comparativa-a-realizar)
  - [Prerrequisitos](#prerrequisitos)
  - [Uso](#uso)

<!-- /TOC -->

## Descripción de la tarea

Implemente cuatro versiones de solución para el juego 8 Puzzle.

### Algoritmos a implementar

Sin limitación de memoria usando lista abierta (frontera) y lista cerrada:

- Ancho primero.
- Greedy (ancho primero con heurística).

Con limitación de memoria (memory bounded) iterativo sin lista abierta ni lista cerrada:

- Solucionador IDS.
- Solucionador IDS * iterativo con uso de heurística para definir el siguiente nivel de exploración.

### Comparativa a realizar

Compare en términos de tiempos y espacio promedio al menos 20 ejecuciones para cada combinación de los 4 solucionadores construidos. Utilice estados iniciales aleatorios o predefinidos diferentes en cada ejecución.  

No mida tiempos de entrada y salida, solo de procesamiento.

## Prerrequisitos

- Python 3.12 o superior.
- uv 0.8.11 o superior.

Esta tarea utiliza *uv* como gestor de paquetes y dependencias. Para instalar *uv*, puede referirse a la [documentación oficial](https://docs.astral.sh/uv/) o ejecutar el siguiente comando:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Uso

Para instalar las dependencias del proyecto y crear el entorno virtual, ejecute:

```bash
uv sync
```

Para probar la implementación de los algoritmos, ejecute:

```bash
cd tareas/tarea3
# BFS y BFS con heurística
uv run bfs_main.py
# IDS e IDS* con heurística
uv run ids_main.py
```
