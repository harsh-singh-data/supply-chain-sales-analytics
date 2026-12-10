"""2-opt + Or-opt route solver (demo on synthetic data).

The production version prices field-sales beats across India and matches Google OR-Tools within 1%
on 308 of 311 days. This standalone copy uses random points so anyone can run it:
    python route_solver.py            # solver vs nearest-neighbour
    pip install ortools && python route_solver.py   # also compares with OR-Tools
"""
import math, random, time

def length(route, d):
    return sum(d[a][b] for a, b in zip(route, route[1:] + route[:1]))

def nearest_neighbour(d):
    route, left = [0], set(range(1, len(d)))
    while left:
        nxt = min(left, key=lambda j: d[route[-1]][j])
        route.append(nxt); left.remove(nxt)
    return route

def two_opt(route, d):
    n, improved = len(route), True
    while improved:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b, c, e = route[i - 1], route[i], route[j], route[(j + 1) % n]
                if d[a][c] + d[b][e] < d[a][b] + d[c][e] - 1e-9:
                    route[i:j + 1] = reversed(route[i:j + 1]); improved = True
    return route

def or_opt(route, d):
    """Move segments of 1-3 stops to a better position."""
    improved = True
    while improved:
        improved = False
        for k in (1, 2, 3):
            for i in range(1, len(route) - k):
                seg, rest = route[i:i + k], route[:i] + route[i + k:]
                best, pos = length(route, d), None
                for p in range(1, len(rest) + 1):
                    cand = rest[:p] + seg + rest[p:]
                    if length(cand, d) < best - 1e-9:
                        best, pos = length(cand, d), p
                if pos is not None:
                    route[:] = rest[:pos] + seg + rest[pos:]; improved = True
    return route

def local_search(route, d):
    while True:
        before = length(route, d)
        two_opt(route, d); or_opt(route, d)
        if length(route, d) >= before - 1e-9:
            return route

def solve(d, restarts=20, seed=0):
    """Nearest-neighbour start, then random restarts; keep the shortest route."""
    rng, best = random.Random(seed), local_search(nearest_neighbour(d), d)
    for _ in range(restarts):
        r = [0] + rng.sample(range(1, len(d)), len(d) - 1)
        r = local_search(r, d)
        if length(r, d) < length(best, d): best = r
    return best

def ortools_length(d):
    from ortools.constraint_solver import pywrapcp, routing_enums_pb2
    m = pywrapcp.RoutingIndexManager(len(d), 1, 0); r = pywrapcp.RoutingModel(m)
    cb = r.RegisterTransitCallback(lambda i, j: int(d[m.IndexToNode(i)][m.IndexToNode(j)] * 1000))
    r.SetArcCostEvaluatorOfAllVehicles(cb)
    p = pywrapcp.DefaultRoutingSearchParameters()
    p.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    p.time_limit.seconds = 5
    s = r.SolveWithParameters(p); i, total = r.Start(0), 0
    while not r.IsEnd(i):
        j = s.Value(r.NextVar(i)); total += d[m.IndexToNode(i)][m.IndexToNode(j)]; i = j
    return total

if __name__ == "__main__":
    random.seed(7)
    pts = [(random.uniform(0, 50), random.uniform(0, 50)) for _ in range(25)]  # 25 shops = one rep-day beat, km grid
    d = [[math.dist(p, q) for q in pts] for p in pts]
    t = time.time(); route = solve(d)
    print(f"nearest neighbour : {length(nearest_neighbour(d), d):7.1f} km")
    print(f"2-opt + Or-opt    : {length(route, d):7.1f} km  ({time.time() - t:.2f} s)")
    try:
        print(f"OR-Tools (GLS 5s) : {ortools_length(d):7.1f} km")
    except ImportError:
        print("OR-Tools not installed (pip install ortools) - skipping comparison")
