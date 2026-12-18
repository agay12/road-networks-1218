import os
import heapq


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    fn = os.listdir(indir)[0]
    with open(os.path.join(indir, fn), "rb") as f:
        tok = f.read().split()
    pos = 0

    def nxt():
        nonlocal pos
        v = int(tok[pos]); pos += 1
        return v

    T = nxt()
    lines = []
    for _ in range(T):
        N = nxt(); M = nxt(); S = nxt()
        hubs = [nxt() for _ in range(S)]
        adj = [[] for _ in range(N)]
        for _ in range(M):
            u = nxt(); v = nxt(); w = nxt()
            adj[u].append((v, w))
        dist = [-1] * N
        heap = [(0, h) for h in hubs]
        for h in hubs:
            dist[h] = 0
        heapq.heapify(heap)
        push = heapq.heappush; pop = heapq.heappop
        while heap:
            d, u = pop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if dist[v] < 0 or nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        count = 0
        total = 0
        for d in dist:
            if d >= 0:
                count += 1
                total += d
        lines.append("%d %d" % (count, total))
    with open(os.path.join(outdir, fn[:-3] + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


main()
