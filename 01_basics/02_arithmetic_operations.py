"""
Day 1 - Arithmetic Operations
------------------------------
Examples of arithmetic with real-world style calculations
(billing with GST/discount) and digit manipulation using
the modulus (%) and floor division (//) operators.
"""

# --- Final bill calculation with discount and GST ---
productprice = 100
gst = 18        # GST percentage
discount = 5    # discount percentage

dis = (productprice * (discount / 100))   # discount amount
cost = productprice - dis                 # price after discount
g = (cost * (gst / 100))                  # GST amount on discounted price
print(f"final amount:{cost + g}")

# --- Sum of digits of a number ---
# % gives the last digit, // (floor division) removes the last digit.
i = 10
s = 0
n = 89243
while n != 0:
    b = n % 10       # last digit
    s += b           # add it to the running sum
    n = n // 10      # remove the last digit
print(f"sum:{s}")

# --- Count how many "carry" operations happen when adding two numbers digit by digit ---
n1 = 8966
n2 = 785
s = c = t = 0   # s: digit sum, c: carry count, t: carry-in from previous digit
while (n1 != 0 or n2 != 0):
    re1 = n1 % 10
    re2 = n2 % 10
    s = re1 + re2 + t
    if s > 9:
        c += 1   # a carry occurred
        t = 1
    else:
        t = 0
    n1 = n1 // 10
    n2 = n2 // 10
print(f"carry: {c}")
