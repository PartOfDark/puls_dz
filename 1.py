#!/usr/bin/env python3
import sys

def build_path(n: int, m: int) -> str:
    if n <= 0 or m <= 0:
        return ""
    step = (m - 1) % n
    start = 1
    curr = start
    path = []
    while True:
        path.append(str(curr))
        if step == 0:
            break
        curr = ((curr - 1) + step) % n + 1
        if curr == start:
            break
    return "".join(path)

def main():
    if len(sys.argv) != 5:
        print("n1 m1 n2 m2", file=sys.stderr)
        sys.exit(1)
    n1, m1, n2, m2 = map(int, sys.argv[1:5])
    result = build_path(n1, m1) + build_path(n2, m2)
    print(result)

if __name__ == "__main__":
    main()

