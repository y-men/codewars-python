"""
Armstrong Number
"""
def narcissistic( value ) -> bool:
    # Break to sigle digit 
    digits = [int(d) for d in str(value)]
    l = len(digits)
    result = 0
    for i in range(l): 
        result += pow(digits[i],l)
    return result == value        


# TEST ME !
if __name__ == '__main__':
    print(narcissistic(153)) # -> True
    print(narcissistic(1652)) # -> False