from datetime import timedelta

from src.config import SERVICE_TIME
from src.getrouteOSMR import get_route_details

HALF_SERVICE = SERVICE_TIME / 2


def plan_route(courier_location, start_time, bundle):
    if not bundle:
        return None
    waypoints = [bundle[0].restaurant.location] + [o.dropoff_loc for o in bundle]
    route = get_route_details(courier_location, waypoints)
    if not route or len(route.get('legs') or []) != len(waypoints):
        return None
    legs = route['legs']

    arrival_restaurant = start_time + timedelta(seconds=legs[0]['duration'])
    bundle_ready = max(o.ready_time for o in bundle)
    pickup_time = max(bundle_ready, arrival_restaurant + HALF_SERVICE)

    t = pickup_time + HALF_SERVICE
    dropoff_times = []
    for leg in legs[1:]:
        dropoff = t + timedelta(seconds=leg['duration']) + HALF_SERVICE
        dropoff_times.append(dropoff)
        t = dropoff + HALF_SERVICE

    return {
        'route': route,
        'waypoints': waypoints,
        'arrival_restaurant': arrival_restaurant,
        'pickup_time': pickup_time,
        'dropoff_times': dropoff_times,
        'completion_time': t,
    }


def final_route(plan, bundle, start_time):
    return {
        'orders': list(bundle),
        'route': plan['route'],
        'waypoints': plan['waypoints'],
        'start_time': start_time,
        'pickup_time': plan['pickup_time'],
        'dropoff_times': plan['dropoff_times'],
        'completion_time': plan['completion_time'],
        'commitment_type': 'final',
    }

