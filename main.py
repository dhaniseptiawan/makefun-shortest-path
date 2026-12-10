"""Single-source shortest path solver for large sparse directed graphs.

Reads one case and writes one answer per query (exact minimum total
weight, or -1 when unreachable).  Grading reads /input/<id>.in and
writes /output/<id>.out; when no /input file is present the program
falls back to standard input / standard output, which is handy for
local testing.

Method: Dijkstra with a binary heap (heapq), once per distinct query
source, with early exit as soon as every target of that source is
settled.  Queries are grouped by source and deduplicated, so repeated
pairs cost nothing.  Distances are exact Python integers (paths can
exceed 2**53), and zero-weight edges are handled naturally by Dijkstra
since all weights are non-negative.
"""

import os
import sys
from heapq import heappop, heappush


def _dijkstra(src, want, adj, dist, stamp, tag):
    """Dijkstra from src; returns {target: distance} for settled targets.

    Stops as soon as every target in `want` is settled.  `dist`/`stamp`
    are versioned arrays: a distance is valid only where stamp == tag,
    so no O(N) clearing is needed per source.  Exact integers only.
    """
    found = {}
    remaining = len(want)
    dist[src] = 0
    stamp[src] = tag
    heap = [(0, src)]
    if src in want:
        found[src] = 0
        remaining -= 1
    while heap and remaining:
        d, u = heappop(heap)
        if stamp[u] != tag or d != dist[u]:
            continue
        if u in want and u not in found:
            found[u] = d
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adj[u]:
            nd = d + w
            if stamp[v] != tag or nd < dist[v]:
                stamp[v] = tag
                dist[v] = nd
                heappush(heap, (nd, v))
    return found


def solve(data):
    """Solve one case given as bytes; return the answers as bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency lists: adj[u] is a list of (v, w).  Parallel edges are
    # kept as-is; Dijkstra picks the lightest one that matters.
    adj = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    # Group queries by source, then by target, remembering the original
    # order so answers come out in input order.
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        by_source.setdefault(s, {}).setdefault(t, []).append(qi)

    answers = [-1] * q

    # No edges at all: only s == t is reachable.
    if m == 0:
        for s, targets in by_source.items():
            if s in targets:
                for qi in targets[s]:
                    answers[qi] = 0
        return ("\n".join(str(a) for a in answers) + "\n").encode()

    # Versioned distance arrays: dist holds a distance only where
    # stamp equals the current run's tag, so each source's Dijkstra
    # touches only the nodes it reaches instead of clearing N entries.
    dist = [0] * n
    stamp = [0] * n
    tag = 0

    for src, targets in by_source.items():
        # A source with no outgoing edges reaches nothing but itself.
        if not adj[src]:
            if src in targets:
                for qi in targets[src]:
                    answers[qi] = 0
            continue

        tag += 1
        want = set(targets)
        found = _dijkstra(src, want, adj, dist, stamp, tag)

        for t, idxs in targets.items():
            d = found.get(t)
            if d is not None:
                for qi in idxs:
                    answers[qi] = d

    return ("\n".join(str(a) for a in answers) + "\n").encode()


def main():
    in_dir = "/input"
    in_files = []
    try:
        in_files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        in_files = []
    if len(in_files) == 1:
        in_path = os.path.join(in_dir, in_files[0])
        out_name = in_files[0][:-3] + ".out"
        with open(in_path, "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "wb") as fh:
            fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
