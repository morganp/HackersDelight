

# Square root
def isqrt(x):
    """Compute the integer square root of a non-negative integer n."""
    if x < 0:
        raise ValueError("Square root not defined for negative numbers")
    if x == 0:
        return 0
    m = 32 # Initial guess mid point of largest n
    y = 0
    while (m != 0):
        b = y | m # y | m;
        y = y >> 1; #Bit shift 
        if (x >= b) :
            x = x - b
            y = y | m # y | m
        m = m >> 2; #2 Bit shift
    return y
    

    # Self test routine if called directly
if __name__ == "__main__":
    print("Integer Square Root Tests:")
    print(isqrt(0))
    #print(isqrt(1))
    #print(isqrt(4))
    #print(isqrt(5))
    #print(isqrt(6))
    #print(isqrt(7))
    #print(isqrt(8))
    #print(isqrt(9))
    #print(isqrt(10))
    #print(isqrt(35))
    #print(isqrt(43))
    #print(isqrt(44))
    #print(isqrt(45))
    #print(isqrt(46))
    #print(isqrt(47))
    #print(isqrt(48))
    #print(isqrt(49))
    #print(isqrt(169))