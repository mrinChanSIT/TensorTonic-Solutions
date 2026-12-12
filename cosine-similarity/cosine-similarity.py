import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    pass
    #cosine similarity  :cosine(a,b) = a.b/||a||.||b||
    n = len(a)
    a = np.array(a)
    b = np.array(b)

    #1
    if np.all(a == 0) or np.all(b == 0):
        return 0.0

    dot_ab = np.dot(a,b)
    magA = 0
    for ai in a:
        magA += ai**2
    # print(magA)
    normA = math.sqrt(magA)
    magB = 0
    for bi in b:
        magB += bi**2
    normB = math.sqrt(magB)
    # # CS = dot_ab/normA * normB
    
    
    #2
    # norm_A = np.linalg.norm(a)
    # norm_B = np.linalg.norm(b)

    # print(norm_A, norm_B)
    CS = dot_ab/(normA*normB)
    return CS