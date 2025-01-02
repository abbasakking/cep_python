from collections import deque

def build_graph_with_routes(routes):
    graph = {}
    for route_no, route in routes.items():
        for i in range(len(route)):
            if route[i] not in graph:
                graph[route[i]] = []
            # Add neighbors with route number
            if i > 0:
                graph[route[i]].append((route[i - 1], route_no))  # Previous stop
            if i < len(route) - 1:
                graph[route[i]].append((route[i + 1], route_no))  # Next stop
    return graph

def bfs_with_switch_instructions(graph, start, end):
    if start == end:
        return [{"stop": start, "action": "Start at", "bus": None}]
    
    # Initialize BFS
    queue = deque([(start, None)])  # (current stop, route number used)
    visited = set()
    parent = {start: (None, None)}  # (previous stop, route number)
    
    while queue:
        current, current_route = queue.popleft()
        visited.add(current)
        
        # Check all neighbors
        for neighbor, route_no in graph.get(current, []):
            if neighbor not in visited:
                parent[neighbor] = (current, route_no)
                queue.append((neighbor, route_no))
                visited.add(neighbor)
                
                # Stop if destination is found
                if neighbor == end:
                    # Reconstruct the path
                    steps = []
                    stop = neighbor
                    prev_route = None
                    
                    while stop:
                        prev_stop, route_no = parent[stop]
                        if route_no != prev_route:
                            if prev_stop:
                                steps.append({
                                    "stop": stop,
                                    "action": "Switch to" if prev_route else "Board",
                                    "bus": route_no
                                })
                            prev_route = route_no
                        stop = prev_stop
                    
                    # Add the final step to indicate the end
                    steps.append({"stop": end, "action": "Reach destination", "bus": None})
                    return steps[::-1]  # Reverse for correct order
    
    # If no path exists
    return None

# Routes dictionary
routes = {
    "R1": ['Model Mor', 'Malir Halt', 'Colony Gate', 'Nata Khan Bridge',
           'Drigh Road Station', 'PAF Base Faisal', 'Laal Kothi', 'Karsaz',
           'Nursery', 'FTC', 'Regent Plaza', 'Metropole', 'Fawwara Chowk',
           'Arts Council', 'Shaheen Complex', 'I.I.Chundrigar', 'Tower',
           'Fisheries', 'Dockyard'],
    "R2": ['Surjani Town', 'North Karachi', 'UP Morr', 'Nagan Chowrangi',
           'Five Star Chowrangi', 'Hyderi', 'KDA Chowrangi', 'Nazimabad No. 7',
           'Liaquatabad No. 10', 'Gurumandir', 'Numaish', 'Saddar'],
    "R3": ['Orangi Town', 'Banaras', 'Baldia', 'SITE Area', 'Nazimabad No. 4',
           'Lasbela', 'Garden', 'Gurumandir', 'Numaish', 'Saddar', 'Cantt Station',
           'PIDC', 'Clifton', 'Dolmen Mall'],
    "R4": ['National Highway 5', 'Steel Mill More', 'Port Bin Qasim More',
           'Chowkundi More', 'Fast University', 'Bhains Colony More',
           'Manzil Pump', 'Quaidabad', 'Malir Halt', 'Colony Gate',
           'Nata Khan Bridge', 'Drigh Road Station', 'PAF Base Faisal',
           'Laal Kothi', 'Karsaz', 'Nursery', 'FTC', 'Regent Plaza', 'Metropole',
           'Saddar', 'Fawwara Chowk', 'Arts Council'],
    "R7": ['Bahria Town', 'Damba Goth', 'Toll Plaza', 'Main Gate Askari 6',
           'Baqai University', 'Askari 5 Malir cantt', 'OD Bus Stop',
           'Model Mor', 'Jinnah Ave', 'Malir Halt']
}

# Build the graph with routes
graph = build_graph_with_routes(routes)

# Find route from Damba Goth to Clifton
start = "Damba Goth"
end = "Clifton"
result = bfs_with_switch_instructions(graph, start, end)

# Print the result
if result:
    for step in result:
        if step["bus"]:
            print(f"{step['action']} bus {step['bus']} at {step['stop']}")
        else:
            print(f"{step['action']} at {step['stop']}")
else:
    print(f"No path exists between {start} and {end}.")
