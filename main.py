import os, bisect
file, = os.listdir('/input')
out = open('/output/' + file[:-2] + 'out', 'w')
for line in list(open('/input/' + file))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect_left(rows, value)
        rows[start:start + 1] = [value]
    print(len(rows), file=out)