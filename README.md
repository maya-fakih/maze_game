# Maze Solver — Interactive UI & Multiple Agents

An interactive maze solver that visualizes and compares search algorithms.  
Users can draw or generate mazes, place start/goal, and run different agents (BFS, DFS, Dijkstra, A*, Greedy Best-First). The UI shows the frontier, explored nodes, final path, and search metrics.

## Features
- Interactive GUI to draw walls, set start/goal, and control speed
- Maze generation (Depth-first backtracker, Prim's, random)
- Multiple search agents:
  - Breadth-First Search (BFS)
  - Depth-First Search (DFS)
  - Dijkstra (uniform-cost search)
  - A* (with selectable heuristics: Manhattan, Euclidean)
  - Greedy Best-First Search
- Step-through mode and full-speed mode
- Live metrics: nodes expanded, path length, path cost, elapsed time
- Save/load maze, export path snapshots

## Usage
Run the program and use the UI controls:

```bash
python main.py
