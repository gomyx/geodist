import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src'))
from geodist.core import distance, bearing, midpoint
d = distance(51.5074, -0.1278, 48.8566, 2.3522)
assert 342 < d < 345, d
assert bearing(0, 0, 0, 10) == 90.0 and bearing(0, 0, 10, 0) == 0.0
assert midpoint(0, 0, 0, 90) == [0.0, 45.0]
print("ok")
