def rgb(r, g, b) -> str:
    result: str = ""
    for n in [r,g,b]: 
       # Convert n to Hex
       if n < 0:
           n = 0
       if n > 255:
           n = 255
       hex_str = hex(n)[2:]
       result = result + hex_str.zfill(2)
    return result.upper()


if __name__ == "__main__":
    #print(rgb(255, 255, 255))
    # Some more test cases ...
    #print(rgb(0, 0, 0))
    #print(rgb(148, 0, 211))
    print(rgb(-20, 275, 125))





