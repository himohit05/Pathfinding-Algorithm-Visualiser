import heapq
import math
from collections import deque

# ------------------------------
# DIJKSTRA
# ------------------------------

def dijkstra_record(G, start, goal, inside_circle):

    queue = [(0, start)]
    visited = set()
    parent = {}
    explored_edges = []

    while queue:

        cost, node = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            break

        for neighbor in G.neighbors(node):

            if inside_circle(neighbor):
                explored_edges.append((node, neighbor))

            weight = G[node][neighbor].get("traffic_weight", 1)

            heapq.heappush(queue, (cost + weight, neighbor))

            if neighbor not in parent:
                parent[neighbor] = node

    return explored_edges, parent


# ------------------------------
# A*
# ------------------------------

def astar_record(G, start, goal, inside_circle):

    open_set = [(0, start)]
    visited = set()
    parent = {}

    explored_edges = []

    def heuristic(a, b):
        x1, y1 = G.nodes[a]["x"], G.nodes[a]["y"]
        x2, y2 = G.nodes[b]["x"], G.nodes[b]["y"]
        return 0.3 * math.sqrt((x1-x2)**2 + (y1-y2)**2)

    g_cost = {start: 0}

    while open_set:

        _, node = heapq.heappop(open_set)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            break

        for neighbor in G.neighbors(node):

            if inside_circle(neighbor):
                explored_edges.append((node, neighbor))

            weight = G[node][neighbor].get("traffic_weight", 1)

            new_cost = g_cost[node] + weight

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                g_cost[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)

                heapq.heappush(open_set, (priority, neighbor))

                parent[neighbor] = node

    return explored_edges, parent


# ------------------------------
# PATH RECONSTRUCTION
# ------------------------------

def reconstruct_path(parent, origin, destination):

    path = []
    node = destination

    while node != origin:
        path.append(node)
        node = parent.get(node, origin)

    path.append(origin)
    path.reverse()

    return path


# ------------------------------
# CONVERSIONS
# ------------------------------

def edges_to_coords(G, edges):

    return [
        [
            (G.nodes[u]['y'], G.nodes[u]['x']),
            (G.nodes[v]['y'], G.nodes[v]['x'])
        ]
        for u, v in edges
    ]


def path_to_coords(G, path):

    return [
        (G.nodes[n]['y'], G.nodes[n]['x'])
        for n in path
    ]




def bfs_record(G, start, goal, inside_circle):

    queue = deque([start])
    visited = {start}
    parent = {}
    explored_edges = []

    while queue:

        node = queue.popleft()

        if node == goal:
            break

        for neighbor in G.neighbors(node):

            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)

                if inside_circle(neighbor):
                    explored_edges.append((node, neighbor))

    return explored_edges, parent


def dfs_record(G, start, goal, inside_circle):

    stack = [start]
    visited = {start}
    parent = {}
    explored_edges = []

    while stack:

        node = stack.pop()

        if node == goal:
            break

        for neighbor in G.neighbors(node):

            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                stack.append(neighbor)

                if inside_circle(neighbor):
                    explored_edges.append((node, neighbor))

    return explored_edges, parent


def greedy_record(G, start, goal, inside_circle):

    import heapq

    def heuristic(a, b):
        x1, y1 = G.nodes[a]["x"], G.nodes[a]["y"]
        x2, y2 = G.nodes[b]["x"], G.nodes[b]["y"]
        return math.sqrt((x1-x2)**2 + (y1-y2)**2)

    open_set = [(0, start)]
    visited = set()
    parent = {}
    explored_edges = []

    while open_set:

        _, node = heapq.heappop(open_set)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            break

        for neighbor in G.neighbors(node):

            if inside_circle(neighbor):
                explored_edges.append((node, neighbor))

            if neighbor not in visited:
                priority = heuristic(neighbor, goal)
                heapq.heappush(open_set, (priority, neighbor))
                parent[neighbor] = node

    return explored_edges, parent


def bidirectional_dijkstra_record(G, start, goal, inside_circle):

    import heapq

    # Forward
    f_queue = [(0, start)]
    f_dist = {start: 0}
    f_parent = {}

    # Backward
    b_queue = [(0, goal)]
    b_dist = {goal: 0}
    b_parent = {}

    explored_edges = []

    meeting_node = None

    visited_f = set()
    visited_b = set()

    while f_queue and b_queue:

        # -------- Forward Step --------
        f_cost, f_node = heapq.heappop(f_queue)

        if f_node in visited_f:
            continue
        visited_f.add(f_node)

        if f_node in b_dist:
            meeting_node = f_node
            break

        for neighbor in G.neighbors(f_node):

            weight = G[f_node][neighbor].get("traffic_weight", 1)
            new_cost = f_cost + weight

            if neighbor not in f_dist or new_cost < f_dist[neighbor]:
                f_dist[neighbor] = new_cost
                f_parent[neighbor] = f_node
                heapq.heappush(f_queue, (new_cost, neighbor))
                explored_edges.append((f_node, neighbor))

        # -------- Backward Step --------
        b_cost, b_node = heapq.heappop(b_queue)

        if b_node in visited_b:
            continue
        visited_b.add(b_node)

        if b_node in f_dist:
            meeting_node = b_node
            break

        for neighbor in G.neighbors(b_node):

            weight = G[b_node][neighbor].get("traffic_weight", 1)
            new_cost = b_cost + weight

            if neighbor not in b_dist or new_cost < b_dist[neighbor]:
                b_dist[neighbor] = new_cost
                b_parent[neighbor] = b_node
                heapq.heappush(b_queue, (new_cost, neighbor))
                explored_edges.append((b_node, neighbor))

    # -------- If no meeting --------
    if meeting_node is None:
        print("Bidirectional failed → fallback to Dijkstra")
        return dijkstra_record(G, start, goal, inside_circle)

    # -------- Build SAFE parent --------
    parent = {}

    # Forward side (meeting → start)
    node = meeting_node
    while node != start:
        parent[node] = f_parent[node]
        node = f_parent[node]

    # Backward side (meeting → goal)
    node = meeting_node
    while node != goal:
        next_node = b_parent[node]
        parent[next_node] = node
        node = next_node

    return explored_edges, parent

