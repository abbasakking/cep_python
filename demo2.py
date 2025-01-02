from collections import deque              
def find_route_change2( start_stop, end_stop):
    import demo 
    er=demo.info()
    bus_routes =bfs_shortest_path(er.Route, start_stop, end_stop)
    current_route_key = None
    current_route = None
    total = 0
    statement = []
    common_stop=0
    # Identify the current route that contains the starting stop
    for key, route in bus_routes.items():
        if start_stop in route:
            current_route_key = key
            current_route = route
            break
    # Check if the end stop is in the same route
    if end_stop in current_route:
        statement.append(f"Both stops '{start_stop}' and '{end_stop}' are in route '{current_route_key}'.")
        return {"total_stops": count_stops(start_stop, end_stop), "statements": statement,"transfer_required": True}

    # Check for a route that contains the end stop
    for key, route in bus_routes.items():
        if end_stop in route:
            # Prioritize the earliest common stop (first occurrence in sequence)
            for stop in current_route:
                if stop in route:
                    common_stop = stop  # Stop loop once the first common stop is found
                    break

            # Calculate stops on the current route up to the common stop
            stops_count_current = count_stops(start_stop, common_stop)
            total += stops_count_current
            statement.append(f"Take bus '{current_route_key}' from '{start_stop}' to '{common_stop}' with {stops_count_current} stops.")

            # Calculate stops from the common stop to the end stop on the new route
            stops_count_next = count_stops(common_stop, end_stop)
            total += stops_count_next
            statement.append(f"Switch to route '{key}' from '{common_stop}' to '{end_stop}' with {stops_count_next} stops.")

            return {"total_stops": total, "statements": statement,"transfer_required": True}

    print(f"No direct route change detected from '{start_stop}' to '{end_stop}'.")
    return {"total_stops": total, "statements": statement,"transfer_required": True}            
def count_stops(start_stop, end_stop):
    import demo
    er = demo.info()  # Get bus routes from demo

    # Normalize stops to handle extra spaces or case differences
   
    original_start_stop = start_stop
    original_end_stop = end_stop
    normalized_routes = {key: [stop.strip().lower() for stop in route] for key, route in er.Route.items()}

    # Find and count stops between start and end in the same route
    for route_key, route in er.Route.items():
        if original_start_stop in route and original_end_stop in route:
            start_index = route.index(original_start_stop)
            end_index = route.index(original_end_stop)
            return end_index - start_index if start_index < end_index else start_index-end_index
    return None



def bfs_shortest_path(graph, start, end):
    visited = set()  # Track visited stops with route key
    queue = deque()  # Queue stores paths with (route_key, path_list)
    import demo
    routes=demo.info()
    # Initialize queue with each route containing the start stop
    for key, route in routes.Route.items():
        if start in route:
            queue.append((key, [(key, start)]))  # Start with path [(route_key, start_stop)]

    # Early exit if start is the same as end
    if start == end:
        return {None: [start]}

    while queue:
        route_key, path = queue.popleft()
        _, current_stop = path[-1]

        # If we've reached the destination, build and return the path dictionary
        if current_stop == end:
            route_path_dict = {}
            for key, stop in path:
                if key not in route_path_dict:
                    route_path_dict[key] = []
                route_path_dict[key].append(stop)
            return route_path_dict

        # If stop hasn't been visited on this route, explore neighboring stops
        if (route_key, current_stop) not in visited:
            visited.add((route_key, current_stop))  # Mark this stop as visited on this route

            # Retrieve the current route and the index of the current stop
            route = graph[route_key]
            idx = route.index(current_stop)

            # Check and add the next stop in the route if possible
            if idx + 1 < len(route):
                next_path = list(path)
                next_path.append((route_key, route[idx + 1]))
                queue.append((route_key, next_path))

            # Check and add the previous stop in the route if possible
            if idx - 1 >= 0:
                prev_path = list(path)
                prev_path.append((route_key, route[idx - 1]))
                queue.append((route_key, prev_path))

            # Explore transfer options by switching to different routes at the current stop
            for new_route_key, new_route in graph.items():
                if new_route_key != route_key and current_stop in new_route:
                    new_idx = new_route.index(current_stop)
                    transfer_path = list(path)
                    transfer_path.append((new_route_key, current_stop))
                    queue.append((new_route_key, transfer_path))

    # Return None if no path is found
    return None

# Find the shortest path on a single bus route
def print_route( start_stop, end_stop):
    import demo
    er = demo.info()
    route=[]
    stops=0
    result = find_route_change2(start_stop, end_stop)
    if result and "transfer_required" in result:
            route.append(f"Total stops: {result['total_stops']}")
            for i in result["statements"]:
                route.append(i)
            stops=result['total_stops']
    else:
        route.append("No route found between the specified stops.")
    return {"Routes":route,"Stops":stops}    
if __name__ == "__main__":
   start_stop = 'Damba Goth'
   end_stop = ' Clifton'
   import demo
   er = demo.info()
  # open=print_route(start_stop,end_stop)
  # for i in open["Routes"]:
  #    print(i)
 #  print(open["Stops"])    
    # Check for route
   fori= bfs_shortest_path(er.Route,start_stop,end_stop)  
   print(fori)
