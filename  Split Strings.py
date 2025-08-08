"""
Complete the solution so that it splits the string into pairs of two characters. If the string contains an odd number of characters then it should replace the missing second character of the final pair with an underscore ('_').

Examples:

* 'abc' =>  ['ab', 'c_']
* 'abcdef' => ['ab', 'cd', 'ef']

"""

from typing import List

def solution(s) -> List: 
    # More elegant solution using list comprehentions
    return [s[i:i+2] if i+1 < len(s) else s[i]+ '_' for i in range(0, len(s), 2)]


if __name__ == "__main__":
    print(solution("abcdef"))

    print(solution("abc"))
    print(solution("asdfadsf"))
    print(solution("x"))
    print(solution(""))

    