def kaarten(niveau):
    if niveau == 1:
        return 2
    else:
        return kaarten(niveau - 1) + niveau * 2 + niveau - 1
