"""Shortest Path Blitz — fast single-source shortest-path queries.

Reads one case from /input/<id>.in, writes one answer per query to
/output/<id>.out.  Dijkstra (binary heap, exact integers) once per
distinct query source, stopping as soon as every target asked from
that source is settled.  Standard library only.
"""

import os
from heapq import heappop, heappush

INF = 10 ** 18


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Queries: group by source, then by target (duplicate pairs share
    # one slot, so each distinct (source, target) is answered once).
    # by_src[s] = {t: [answer indices]}
    by_src = {}
    q0 = 3 + 3 * m
    for i in range(q):
        s = nums[q0 + 2 * i]
        t = nums[q0 + 2 * i + 1]
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for s, d in by_src.items():
            lst = d.get(s)
            if lst is not None:
                for i in lst:
                    ans[i] = 0
    else:
        # Adjacency as lists of (neighbour, weight) tuples.
        adj = [[] for _ in range(n)]
        for i in range(m):
            b = 3 + 3 * i
            adj[nums[b]].append((nums[b + 1], nums[b + 2]))

        push = heappush
        pop = heappop
        for s, targets in by_src.items():
            if len(targets) == 1 and s in targets:
                # The only query from s is s -> s.
                for i in targets[s]:
                    ans[i] = 0
                continue
            dist = [INF] * n
            dist[s] = 0
            heap = [(0, s)]
            remaining = len(targets)
            while heap:
                du, u = pop(heap)
                if du != dist[u]:
                    continue
                lst = targets.get(u)
                if lst is not None:
                    for i in lst:
                        ans[i] = du
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            # Targets never settled are unreachable: ans stays -1.

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
