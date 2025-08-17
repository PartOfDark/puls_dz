#!/usr/bin/env python3
import sys

ellipse_file, points_file = sys.argv[1], sys.argv[2]

with open(ellipse_file) as f:
    xc, yc = map(float, f.readline().split())
    a, b   = map(float, f.readline().split())

for line in open(points_file):
    x, y = map(float, line.split())
    s = ((x - xc) / a) ** 2 + ((y - yc) / b) ** 2
    if abs(s - 1) < 1e-9:
        print(0)
    elif s < 1:
        print(1)
    else:
        print(2)
