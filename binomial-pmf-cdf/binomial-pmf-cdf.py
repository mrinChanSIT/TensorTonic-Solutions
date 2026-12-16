import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    pass
    # BNC = math.factorial(n)/(math.factorial(k)*math.factorial(n - k))

    # pmf = BNC * (p**k * (1 - p)**(n - k))

    # cdf = 0
    # for i in range(k+1):
    #     BNCi = math.factorial(n)/(math.factorial(i)*math.factorial(n - i))

    #     cdf += (BNCi * (p**i * (1 - p)**(n - i)))

    # return( {"pmf": pmf, "cdf":cdf})
    q = 1 - p

    cdf = 0.0

    for i in range(k + 1):
        pmf = math.comb(n, i) * p**i * q**(n-i)
        cdf += pmf

    return {"pmf": pmf, "cdf": cdf}
        