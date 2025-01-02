
from collections import deque
import demo  # Ensure this module provides the necessary bus routes

def find_route_change(bus_routes, start_stop, end_stop):
    # Normalize input by stripping spaces and converting to lowercase
    start_stop = start_stop.strip().lower()
    end_stop = end_stop.strip().lower()

    current_route_key = None
    current_route = None

    # Normalize bus routes to lowercase and stripped spaces for exact match
    normalized_routes = {key: [stop.strip().lower() for stop in route] for key, route in bus_routes.items()}

    # Check if both start and end stops are in the same route
    for key, route in normalized_routes.items():
        if start_stop in route and end_stop in route:
            print(f"Both stops '{start_stop}' and '{end_stop}' are in route '{key}'. No route change needed.")
            return {"bus_no": key}

    # Look for a transfer route if no direct route was found
    for key, route in normalized_routes.items():
        if start_stop in route:
            current_route_key = key
            current_route = route
            break

    if not current_route:
        print(f"Start stop '{start_stop}' not found in any route.")
        return None

    # Look for a route containing the end stop with a transfer
    for key, route in normalized_routes.items():
        if end_stop in route:
            # Identify the last common stop as a transfer point
            common_stop = None
            for stop in current_route:
                if stop in route:
                    common_stop = stop
                    break

            if common_stop:
                # Here, you would handle route transfer logic if needed
                return {"transfer_required": True}

    print(f"No route found connecting '{start_stop}' and '{end_stop}'.")
    return None

# Count stops function with normalization
def count_stops(start_stop, end_stop):
    import demo
    er = demo.info()  # Get bus routes from demo

    # Normalize stops to handle extra spaces or case differences
    start_stop = start_stop.strip().lower()
    end_stop = end_stop.strip().lower()

    normalized_routes = {key: [stop.strip().lower() for stop in route] for key, route in er.Routes.items()}

    # Find and count stops between start and end in the same route
    for route_key, route in normalized_routes.items():
        if start_stop in route and end_stop in route:
            start_index = route.index(start_stop)
            end_index = route.index(end_stop)
            return end_index - start_index if start_index < end_index else f"'{start_stop}' is after '{end_stop}' in '{route_key}'."
    return None

# Main block for testing
if __name__ == "__main__":
    start_stop = 'Colony Gate'
    end_stop = 'Model Mor'
    er = demo.info()

    # Check for route
    result = find_route_change(er.Route, start_stop, end_stop)
    if result and "bus_no" in result:
        print(f"Bus No: {result['bus_no']}")
    elif result and "transfer_required" in result:
        print("A route transfer is required.")
    else:
        print("No route found between the specified stops.")
