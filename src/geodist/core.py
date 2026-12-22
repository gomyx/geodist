"""Pure functions behind the geodist tools (no MCP dependency, easy to test)."""
from math import radians, degrees, sin, cos, asin, atan2, sqrt

R_KM = 6371.0088

def distance(lat1: float, lon1: float, lat2: float, lon2: float, unit: str = "km") -> float:
    """Haversine distance between two points; unit km, mi or nmi."""
    p1, p2 = radians(lat1), radians(lat2)
    a = sin((p2 - p1) / 2) ** 2 + cos(p1) * cos(p2) * sin(radians(lon2 - lon1) / 2) ** 2
    d = 2 * R_KM * asin(sqrt(a))
    return round(d / {"km": 1, "mi": 1.609344, "nmi": 1.852}[unit], 3)

def bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Initial compass bearing in degrees from point 1 to point 2."""
    p1, p2, dl = radians(lat1), radians(lat2), radians(lon2 - lon1)
    y = sin(dl) * cos(p2); x = cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl)
    return round((degrees(atan2(y, x)) + 360) % 360, 2)

def midpoint(lat1: float, lon1: float, lat2: float, lon2: float) -> list[float]:
    """Point halfway along the great circle, as [lat, lon]."""
    p1, p2, l1, dl = radians(lat1), radians(lat2), radians(lon1), radians(lon2 - lon1)
    bx, by = cos(p2) * cos(dl), cos(p2) * sin(dl)
    lat = atan2(sin(p1) + sin(p2), sqrt((cos(p1) + bx) ** 2 + by ** 2)); lon = l1 + atan2(by, cos(p1) + bx)
    return [round(degrees(lat), 5), round((degrees(lon) + 540) % 360 - 180, 5)]
