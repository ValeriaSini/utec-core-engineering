#!/usr/bin/env python3
def uppercase(str):
    result = ""
    for char in str:
        code = ord(char)
        code -= (97 <= code <= 122) * 32
        result += chr(code)
    print("{}".format(result))
