import os
from heapq import heappush as _push, heappop as _pop

INF = 1 << 62


def main():
    names = os.listdir('/input')
    fn = None
    for n in names:
        if n.endswith('.in'):
            fn = n
            break
    with open('/input/' + fn, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    N = nums[0]
    M = nums[1]
    Q = nums[2]
    # CSR adjacency: head/next chains over flat to/wt lists.
    head = [-1] * N
    to = []
    wt = []
    nxt = []
    k = 3
    for _ in range(M):
        u = nums[k]
        v = nums[k + 1]
        w = nums[k + 2]
        k += 3
        to.append(v)
        wt.append(w)
        nxt.append(head[u])
        head[u] = len(to) - 1
    ans = [-1] * Q
    bysrc = {}
    dups = []
    for i in range(Q):
        s = nums[k]
        t = nums[k + 1]
        k += 2
        if s == t:
            ans[i] = 0
        else:
            d = bysrc.get(s)
            if d is None:
                bysrc[s] = {t: i}
            else:
                prev = d.get(t, -1)
                if prev < 0:
                    d[t] = i
                else:
                    dups.append((i, prev))
    # dist holds exact integer distances; touched nodes are reset to INF
    # after each source so no O(N) clearing is paid per source.
    dist = [INF] * N
    tmark = [0] * N
    mark = 0
    push = _push
    pop = _pop
    for s, targets in bysrc.items():
        mark += 1
        dist[s] = 0
        touched = [s]
        for t in targets:
            tmark[t] = mark
        # Heap entries pack distance and node in one int, (d << 15) | u,
        # so no tuple is allocated per push (nodes are < 2**15).
        heap = [s]
        need = len(targets)
        while heap:
            key = pop(heap)
            d = key >> 15
            u = key & 32767
            if d != dist[u]:
                continue
            if tmark[u] == mark:
                ans[targets[u]] = d
                need -= 1
                if need == 0:
                    break
            e = head[u]
            while e != -1:
                v = to[e]
                nd = d + wt[e]
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd << 15) | v)
                e = nxt[e]
        for v in touched:
            dist[v] = INF
    for i, prev in dups:
        ans[i] = ans[prev]
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + fn[:-3] + '.out', 'w') as f:
        f.write('\n'.join(map(str, ans)))
        f.write('\n')


main()
