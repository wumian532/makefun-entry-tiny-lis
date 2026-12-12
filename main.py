import bisect, os
name, = os.listdir('/input')
out = open('/output/' + name[:-2] + 'out', 'w')
for row in list(open('/input/' + name))[2::2]:
    items = []
    for number in [int(token) for token in row.split()]:
        start = bisect.bisect_left(items, number)
        items[start:start + 1] = [number]
    print(len(items), file=out)