import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    mn = np.mean(data)
    md = np.median(data)
    vals, counts = np.unique(data, return_counts=True)
    mode = vals[np.argmax(counts)]
    variance = np.std(data) **2
    standard_deviation = np.std(data)
    percentile_25 = np.percentile(data, 25)
    percentile_50 = np.percentile(data, 50)
    percentile_75 = np.percentile(data, 75)
    interquartile_range = percentile_75 - percentile_25
    out = {"mean" : mn,
    "median" : md,
    "mode" : mode,
    "variance" : variance,
    "standard_deviation" : standard_deviation,
    "25th_percentile" : percentile_25,
    "50th_percentile" : percentile_50,
    "75th_percentile" : percentile_75,
    "interquartile_range" : interquartile_range}
    return out
