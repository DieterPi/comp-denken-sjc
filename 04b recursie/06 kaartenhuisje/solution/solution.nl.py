def kaarten(h):
    if h == 1:
        return 2
    else:
        return kaarten(h - 1) + h * 2 + h - 1
