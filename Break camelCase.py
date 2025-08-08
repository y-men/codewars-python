"""
Complete the solution so that the function will break up camel casing, using a space between words.

Example
"camelCasing"  =>  "camel Casing"
"identifier"   =>  "identifier"
""             =>  ""
"""
def solution(s:str):
    return ''.join([' ' + c if c.isupper() else c for c in s])


if __name__ == '__main__':
    print(solution('camelCasing'))
    print(solution('breakCamelCase'))
    print(solution('')) 
    
