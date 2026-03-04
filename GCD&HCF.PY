#GCD and Hcf of two numbers
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a    
def hcf(a, b):
    return gcd(a, b)
print("GCD of 48 and 18 is:", gcd(48, 18))
print("HCF of 48 and 18 is:", hcf(48, 18))
#--------------------------------------------------------------------------------------------#GCD and LCM of two numbers
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def lcm(a, b):
    return a * b // gcd(a, b)
print("GCD of 48 and 18 is:", gcd(48, 18))
print("LCM of 48 and 18 is:", lcm(48, 18))
#--------------------------------------------------------------------------------------------#GCD of three numbers
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def gcd_of_three(x, y, z):
    return gcd(gcd(x, y), z)
print("GCD of 48, 18 and 30 is:", gcd_of_three(48, 18, 30))
#--------------------------------------------------------------------------------------------#LCM of three numbers
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
