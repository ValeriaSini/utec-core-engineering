#!/usr/bin/env python3
def uppercase(str):
    for char in str:
        code = ord(char)
        if code >= 97 and code <= 122:
            print("{:c}".format(code - 32), end="")
        else:
            print("{:c}".format(code), end="")
    print()
