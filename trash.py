def find_route_change( start_stop, end_stop):
    # Normalize input by stripping spaces and converting to lowercase
    original_start_stop = start_stop
    original_end_stop = end_stop
    start_stop = start_stop.strip().lower()
    end_stop = end_stop.strip().lower()
    import demo
   
    er=demo.info()
   # bus_routes =bfs_shortest_path(er.Route, start_stop, end_stop)
    # Normalize bus routes to lowercase and stripped spaces for exact match
    normalized_routes = {key: [stop.strip().lower() for stop in route] for key, route in er.Route.items()}
    # Check if both start and end stops are in the same route
    for key, route in normalized_routes.items():
        if start_stop in route and end_stop in route: 
           # num=count_stops(start_stop,end_stop)
            num=0
            return {"bus_no": key,"routes":num,"route_Statement":f"Both stops '{start_stop}' and '{end_stop}' are in route '{key}'."}
        else:
           # value=find_route_change2(original_start_stop,original_end_stop)
            return 0