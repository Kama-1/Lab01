import math

def calculate_hypotenuse(a, b):
    """
    Calculates the hypotenuse from two given inputs.
    Inputs are assumed to be numerical.
    
    :param a: side A
    :param b: side B
    """
    return math.sqrt(a*a + b*b)
