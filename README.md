# 🗺️ Pathfinding Algorithm Visualizer

### Interactive Pathfinding & Algorithm Comparison Platform

A Python-based application that visualizes and compares multiple pathfinding algorithms through two interactive environments: **Map Mode** and **Grid Mode**.

## 📌 Overview

The Pathfinding Algorithm Visualizer demonstrates how different pathfinding algorithms explore search spaces and determine routes. It provides visual representations of explored nodes, final paths, and execution times, making algorithm comparison easier to understand.

## ✨ Features

### 🗺️ Map Mode

- Interactive real-world map powered by OpenStreetMap and Folium.
- Select source and destination locations directly on the map.
- Converts selected coordinates into the nearest graph nodes.
- Visualizes algorithm exploration and final routes.
- Compares the performance of multiple pathfinding algorithms.
- Displays execution time for each algorithm.
- Automatically starts a local HTTP server for map interaction.

### Custom Map Support

Map Mode requires an OpenStreetMap (`.osm`) dataset to construct the road network.

**The repository does not include the default `map.osm` dataset. You must download one before running Map Mode.**

1. Download an `.osm` map extract for your desired region from [OpenStreetMap](https://www.openstreetmap.org/export) or another OSM data provider.
2. Rename the downloaded file to `map.osm`.
3. Place it in the project's root directory, alongside `main.py`.
4. Run the application normally.

You can replace the dataset with another `.osm` extract whenever you want to explore a different geographical region.

*Note: Grid Mode does not require an OpenStreetMap dataset.*

### 🧩 Grid Mode

- Interactive 30 × 30 grid environment.
- Place source and destination nodes using mouse clicks.
- Draw walls and obstacles by clicking and dragging.
- Erase obstacles using right-click and drag.
- Runs six independent algorithm visualizations simultaneously.
- Displays exploration progress and execution time.
- Identifies unreachable destinations.

## 🧠 Algorithms Implemented

| Algorithm | Description |
|---|---|
| Dijkstra's Algorithm | Finds the shortest path using cumulative path cost. |
| A* Search | Uses path cost and a heuristic to guide exploration. |
| Breadth-First Search (BFS) | Explores nodes level by level. |
| Depth-First Search (DFS) | Explores one branch before backtracking. |
| Greedy Best-First Search | Prioritizes nodes based on heuristic distance. |
| Bidirectional Dijkstra | Searches from both source and destination. |

## 🎨 Visualization Legend

| Color | Meaning |
|---|---|
| White | Unvisited nodes |
| Red | Explored nodes |
| Green | Final path |
| Black | Walls / Obstacles |
| Orange | Source node |
| Turquoise | Destination node |

## 🛠️ Tech Stack

- **Language:** Python
- **Graph Algorithms:** NetworkX
- **Geographical Data:** OpenStreetMap, OSMnx
- **Map Visualization:** Folium, Leaflet.js
- **Grid Visualization:** Pygame
- **Frontend:** HTML, CSS, JavaScript

## 🏗️ Project Structure

```text
Pathfinding-Visualizer/
│
├── main.py
├── map_mode.py
├── grid_mode.py
├── map_algorithms.py
├── grid_algorithms.py
├── race.html
├── requirements.txt
├── README.md
└── map.osm                 # Download separately
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/himohit05/Pathfinding-Algorithm-Visualiser
cd Pathfinding-Visualizer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare Map Mode (Optional)

If you intend to use Map Mode, download an `.osm` dataset and place it in the project root directory with the filename:

```text
map.osm
```

Grid Mode can be used without this file.

### 4. Run the Application

```bash
python main.py
```

### 5. Select a Mode

The application provides two options:

- **Map Mode:** Select source and destination locations on the interactive map. Once the algorithms finish executing, open the comparison URL displayed in the terminal.
- **Grid Mode:** Configure the grid by placing source and destination nodes and drawing obstacles. Press **Space** to start the algorithm comparison.

## 🖼️ Screenshots

### 🗺️ Map Mode
- Interactive Map Selection
  
  <img width="1917" height="871" alt="Interactive Map Selection" src="https://github.com/user-attachments/assets/2f82bb3f-f206-4320-91d6-e9cef34d87f2" />

- Real-World Pathfinding Comparison
  
  <img width="1917" height="870" alt="Real-World Pathfinding Comparison" src="https://github.com/user-attachments/assets/a174f4a7-8e11-4ade-811e-cfe8f97acc86" />


### 🧩 Grid Mode
- Interactive Grid Editor
  
  <img width="1496" height="937" alt="Interactive Grid Editor" src="https://github.com/user-attachments/assets/769e116b-32e4-4272-9c67-409e4a636dd1" />

- Simultaneous Algorithm Comparison
  
  <img width="1751" height="1003" alt="Simultaneous Algorithm Comparison" src="https://github.com/user-attachments/assets/ca6d6ae4-58b3-4c67-975e-11c62ec67a50" />


## 🧪 Testing

The application has been tested on **Windows using Command Prompt (CMD)**.

Testing includes:
- Map Mode with different source and destination combinations.
- Grid Mode with different source, destination, and obstacle configurations.
- Blocked routes and unreachable destinations.
- Simultaneous visualization and execution-time comparison of all six algorithms.

**Environment note:** Execution through Python IDLE has not been verified. CMD is the tested execution environment.

## 🔮 Future Enhancements

- Additional pathfinding algorithms.
- Improved performance metrics and comparison tools.
- More interactive visualization controls.
- Enhanced map and grid customization.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository, make changes, and submit a pull request.

---

**If you find this project useful, consider giving the repository a ⭐!**
