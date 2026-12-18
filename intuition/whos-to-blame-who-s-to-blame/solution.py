def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    out = []
    val = 1
    for path in paths:
        start = 1
        for pa in path:
            start *= pa
        out.append(start)
    return sum(out)
