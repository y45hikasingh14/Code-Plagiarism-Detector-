def process(scores):   # calculates stuff
    s = 0
    top = scores[0]

    for x in scores:
        s = s + x
        if x > top:
            top = x
    avg = s / len(scores)
    return avg, top

print(process([10, 20, 30, 40]))