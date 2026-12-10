def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    vals = set(samples)
    total = len(samples)
    nums = [samples.count(val) for val in vals]
    out = [(val, num/total) for val, num in zip(vals, nums)]
    return out