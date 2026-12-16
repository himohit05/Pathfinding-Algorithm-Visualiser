import osmnx as ox
import networkx as nx
import random
import json
import folium
import math
import time
import os
import webbrowser
from folium import Element
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from map_algorithms import *
from functools import partial

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class PointHandler(SimpleHTTPRequestHandler):

    def do_POST(self):

        if self.path == "/save-points":

            length = int(self.headers["Content-Length"])
            data = self.rfile.read(length)

            with open(os.path.join(BASE_DIR, "points.json"), "wb") as f:
                f.write(data)

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Points saved successfully")

def main():

# ------------------------------
# CLEAN OLD FILE
# ------------------------------

    points_file = os.path.join(BASE_DIR, "points.json")

    if os.path.exists(points_file):
        os.remove(points_file)

    # ------------------------------
    # LOAD MAP
    # ------------------------------

    print("Loading map...")

    G = ox.graph_from_xml(os.path.join(BASE_DIR, "map.osm"))
    G = nx.Graph(G)

    print("Nodes:", len(G.nodes))
    print("Edges:", len(G.edges))

    # ------------------------------
    # ADD TRAFFIC
    # ------------------------------

    for u, v, data in G.edges(data=True):
        base_length = data.get("length", 1)
        data["traffic_weight"] = base_length * random.uniform(1, 3)

    # ------------------------------
    # CREATE MAP UI
    # ------------------------------

    node = list(G.nodes())[0]
    center = (G.nodes[node]['y'], G.nodes[node]['x'])

    m = folium.Map(location=center, zoom_start=13)

    custom_js = f"""
    <script>
    let step = 1;
    let source = null;
    let destination = null;

    function setupMap() {{
        var map = {m.get_name()};

        if (!map) {{
            setTimeout(setupMap, 100);
            return;
        }}

        let statusBox = document.createElement("div");

        statusBox.innerHTML = "Select Source";

        statusBox.style.position = "absolute";
        statusBox.style.top = "10px";
        statusBox.style.left = "50%";
        statusBox.style.transform = "translateX(-50%)";

        statusBox.style.zIndex = "1000";
        statusBox.style.background = "white";
        statusBox.style.padding = "8px 25px";
        statusBox.style.borderRadius = "6px";

        statusBox.style.fontWeight = "bold";
        statusBox.style.fontSize = "16px";

        statusBox.style.boxShadow = "0 2px 6px rgba(0,0,0,0.3)";
        statusBox.style.border = "1px solid #ccc";

        document.body.appendChild(statusBox);

        map.on('click', function(e){{

            if(step === 1){{
                source = e.latlng;
                L.marker(source).addTo(map);
                statusBox.innerHTML = "Select Destination";
                step = 2;
            }}

            else if(step === 2){{
                destination = e.latlng;
                L.marker(destination).addTo(map);

                let data = {{
                    start: [source.lat, source.lng],
                    end: [destination.lat, destination.lng]
                }};

                fetch("/save-points", {{
                    method: "POST",
                    headers: {{
                        "Content-Type": "application/json"
                    }},
                    body: JSON.stringify(data)
                }})
                .then(response => {{
                    if (response.ok) {{
                        statusBox.innerHTML = "Points Saved Successfully!";
                    }} else {{
                        statusBox.innerHTML = "Error Saving Points!";
                    }}
                }})
                .catch(error => {{
                    statusBox.innerHTML = "Connection Error!";
                }});
            }}
        }});
    }}

    setTimeout(setupMap, 500);
    </script>
    """

    m.get_root().html.add_child(Element(custom_js))
    m.save(os.path.join(BASE_DIR, "select_points.html"))

    server = HTTPServer(
        ("localhost", 1000),
        partial(PointHandler, directory=BASE_DIR)
    )

    threading.Thread(target=server.serve_forever, daemon=True).start()

    webbrowser.open("http://localhost:1000/select_points.html")

    print("\nSelect source and destination on map...")

    # ------------------------------
    # WAIT FOR FILE
    # ------------------------------

    while not os.path.exists(points_file):
        print("Waiting for points.json...")
        time.sleep(2)

    print("File detected!")

    with open(points_file) as f:
        data = json.load(f)

    lat1, lon1 = data["start"]
    lat2, lon2 = data["end"]

    origin = ox.nearest_nodes(G, lon1, lat1)
    destination = ox.nearest_nodes(G, lon2, lat2)

    print("Origin:", origin)
    print("Destination:", destination)

    # ------------------------------
    # CIRCLE LIMIT
    # ------------------------------

    lat1, lon1 = G.nodes[origin]['y'], G.nodes[origin]['x']
    lat2, lon2 = G.nodes[destination]['y'], G.nodes[destination]['x']

    center_lat = (lat1 + lat2) / 2
    center_lon = (lon1 + lon2) / 2
    radius = math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2) * 0.75

    def inside_circle(node):
        lat = G.nodes[node]['y']
        lon = G.nodes[node]['x']
        return math.sqrt((lat - center_lat)**2 + (lon - center_lon)**2) <= radius

    # ------------------------------
    # RUN ALGORITHMS
    # ------------------------------

    print("Running algorithms...")

    start_d = time.time()
    d_edges, d_parent = dijkstra_record(G, origin, destination, inside_circle)
    end_d = time.time()
    
    start_a = time.time()
    a_edges, a_parent = astar_record(G, origin, destination, inside_circle)
    end_a = time.time()

        # BFS
    start_bfs = time.time()
    bfs_edges, bfs_parent = bfs_record(G, origin, destination, inside_circle)
    end_bfs = time.time()

    # DFS
    start_dfs = time.time()
    dfs_edges, dfs_parent = dfs_record(G, origin, destination, inside_circle)
    end_dfs = time.time()

    # Greedy
    start_g = time.time()
    g_edges, g_parent = greedy_record(G, origin, destination, inside_circle)
    end_g = time.time()

    # Bellman-Ford
    start_bd = time.time()
    bd_edges, bd_parent = bidirectional_dijkstra_record(G, origin, destination, inside_circle)
    end_bd = time.time()



    d_path = reconstruct_path(d_parent, origin, destination)
    a_path = reconstruct_path(a_parent, origin, destination)
    bfs_path = reconstruct_path(bfs_parent, origin, destination)
    dfs_path = reconstruct_path(dfs_parent, origin, destination)
    g_path = reconstruct_path(g_parent, origin, destination)
    bd_path = reconstruct_path(bd_parent, origin, destination)
    

    # ------------------------------
    # CONVERT
    # ------------------------------

    d_explored = edges_to_coords(G, d_edges)
    a_explored = edges_to_coords(G, a_edges)
    bfs_explored = edges_to_coords(G, bfs_edges)
    dfs_explored = edges_to_coords(G, dfs_edges)
    g_explored = edges_to_coords(G, g_edges)
    bd_explored = edges_to_coords(G, bd_edges)

    d_path_coords = path_to_coords(G, d_path)
    a_path_coords = path_to_coords(G, a_path)
    bfs_path_coords = path_to_coords(G, bfs_path)
    dfs_path_coords = path_to_coords(G, dfs_path)
    g_path_coords = path_to_coords(G, g_path)
    bd_path_coords = path_to_coords(G, bd_path)

    # ------------------------------
    # SAVE
    # ------------------------------

    with open(os.path.join(BASE_DIR, "dijkstra_exploration.json"), "w") as f:
        json.dump({
            "explored": d_explored,
            "path": d_path_coords,
            "start": d_path_coords[0],
            "end": d_path_coords[-1],
            "time": end_d - start_d
        }, f)

    with open(os.path.join(BASE_DIR, "astar_exploration.json"), "w") as f:
        json.dump({
            "explored": a_explored,
            "path": a_path_coords,
            "start": a_path_coords[0],
            "end": a_path_coords[-1],
            "time": end_a - start_a
        }, f)


    with open(os.path.join(BASE_DIR, "bfs_exploration.json"), "w") as f:
        json.dump({
            "explored": bfs_explored,
            "path": bfs_path_coords,
            "start": bfs_path_coords[0],
            "end": bfs_path_coords[-1],
            "time": end_bfs - start_bfs
        }, f)


    with open(os.path.join(BASE_DIR, "dfs_exploration.json"), "w") as f:
        json.dump({
            "explored": dfs_explored,
            "path": dfs_path_coords,
            "start": dfs_path_coords[0],
            "end": dfs_path_coords[-1],
            "time": end_dfs - start_dfs
        }, f)


    with open(os.path.join(BASE_DIR, "greedy_exploration.json"), "w") as f:
        json.dump({
            "explored": g_explored,
            "path": g_path_coords,
            "start": g_path_coords[0],
            "end": g_path_coords[-1],
            "time": end_g - start_g
        }, f)


    with open(os.path.join(BASE_DIR, "bidirectional_exploration.json"), "w") as f:
        json.dump({
            "explored": bd_explored,
            "path": bd_path_coords,
            "start": bd_path_coords[0],
            "end": bd_path_coords[-1],
            "time": end_bd - start_bd
        }, f)


    print(f"Dijkstra Time: {end_d - start_d:.4f} seconds")
    print(f"A* Time: {end_a - start_a:.4f} seconds")
    print(f"BFS Time: {end_bfs - start_bfs:.4f} seconds")
    print(f"DFS Time: {end_dfs - start_dfs:.4f} seconds")
    print(f"Greedy Time: {end_g - start_g:.4f} seconds")
    print(f"Bidirectional Dijkstra Time: {end_bd - start_bd:.4f} seconds")

    print("\nDone! Server is running.")
    print("Open: http://localhost:1000/race.html")

    input("\nPress Enter to return to the main menu...")
    server.shutdown()
    server.server_close()


if __name__ == "__main__":
    main()
