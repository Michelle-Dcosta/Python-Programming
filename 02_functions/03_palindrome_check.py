"""
Day 2 - Palindrome Check
-------------------------
Checks whether a number reads the same forwards and backwards
(e.g. 1221) by reversing its digits and comparing.
"""


def palindrome(a):
    b = 0       # will hold the reversed number
    c = a       # working copy of the original number
    while c != 0:
        n = c % 10          # take the last digit
        b = (b * 10) + n    # append it to the reversed number
        c = c // 10         # remove the last digit from c
    if a == b:
        print("true")
    else:
        print('false')


palindrome(1234)  # not a palindrome -> "false"
palindrome(1221)  # is a palindrome -> "true"
