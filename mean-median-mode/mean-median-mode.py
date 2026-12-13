from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    pass

    #1
    # n = len(x)

    # x.sort()
    # count = Counter(x)
    # sorted_count = sorted(count.items(), key = lambda x: x[1], reverse = True )
    
    # MMM = {}
    # MMM['mean'] = sum(x)/n

    
    
    # if n % 2 == 0:
    #     MMM['median'] = (x[(n-1)//2] + x[(n-1)//2 + 1])/2
    # else:
    #     MMM['median'] = x[n//2]

    
    # print(sorted_count)
    # MMM['mode'] = sorted_count[0][0]
    
    # return(MMM)

    #2
    x = np.array(x)

    values, count = np.unique(x, return_counts = True)

    mode  = values[np.argmax(count)]

    MMM = {
        'mean' : np.mean(x),
        'median': np.median(x),
        'mode' : mode
    }
    return MMM

    