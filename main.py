"""MST solver: Kruskal + union-find (path halving, union by size).
Python 3.13, stdlib only, no network.
Reads graph from /input/<id>.in, writes answer to /output/<id>.out.
"""
import os

def main():
    input_dir = "/input"
    out_dir = "/output"

    # Find the input file
    in_name = None
    for f in os.listdir(input_dir):
        if f.endswith(".in"):
            in_name = f
            break

    # Read and parse
    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    lines = data.split(b"\n")
    first = lines[0].split()
    n = int(first[0])
    m = int(first[1])

    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    if n == 1:
        with open(out_path, "w") as fh:
            fh.write("0\n")
        return

    if m == 0:
        with open(out_path, "w") as fh:
            fh.write("-1\n")
        return

    if m < n - 1:
        with open(out_path, "w") as fh:
            fh.write("-1\n")
        return

    # Parse edges into (weight, u, v) tuples
    edges = []
    append = edges.append
    for i in range(1, m + 1):
        parts = lines[i].split()
        append((int(parts[2]), int(parts[0]), int(parts[1])))

    # Sort by weight
    edges.sort(key=lambda e: e[0])

    # Union-find with path halving + union by size
    parent = list(range(n))
    size = [1] * n

    total = 0
    count = 0
    for w, u, v in edges:
        # Find root of u with path halving
        x = u
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        ru = x
        # Find root of v with path halving
        x = v
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        rv = x
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            count += 1
            if count == n - 1:
                break

    ans = str(total) if count == n - 1 else "-1"
    with open(out_path, "w") as fh:
        fh.write(ans + "\n")

main()
