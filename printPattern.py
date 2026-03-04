# Print the following pattern for n=5  
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*", end="")
    print()
# Output:
# *                   
# **
# ***
# ****
# *****
# Explanation: The outer loop runs from 1 to n (inclusive) and the inner loop runs from 1 to i (inclusive) for each iteration of the outer loop. This way, the number of asterisks printed increases with each row.
# The end="" parameter in the print function is used to avoid moving to the next line after printing each asterisk. After the inner loop completes, a print() statement is used to move to the next line for the next row of asterisks.
#--------------------------------------------------------------------------------------------#box pattern
n=5
for i in range(n):
    for j in range(n):
        print("*", end="")
    print()
# Output:
# ***** 
# *****
# *****
# *****
# *****
# Explanation: The outer loop runs n times (for each row) and the inner loop also runs n times (for each column in that row). This results in a square pattern of asterisks.
#--------------------------------------------------------------------------------------------#reverse pattern
n=5
for i in range(1,n+1):
    for j in range(i,n+1):
        print("*", end="")
    print()
# Output:
# *****
# ****
# ***
# **
# *
# Explanation: The outer loop runs from n down to 1 (inclusive) and the inner loop runs from 0 to i-1 for each iteration of the outer loop. This way, the number of asterisks printed decreases with each row.
# The end="" parameter in the print function is used to avoid moving to the next line after printing each asterisk. After the inner loop completes, a print() statement is used to move to the next line for the next row of asterisks.
#--------------------------------------------------------------------------------------------#pyramid pattern
n=5 
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")
    for k in range(2*i+1):
        print("*", end="")
    print()
# Output:
#     *
#    ***
#   *****
#  *******
# *********
# Explanation: The outer loop runs n times (for each row). The first inner loop prints
# spaces to center the asterisks, and the second inner loop prints the asterisks. The number of spaces decreases and the number of asterisks increases with each row.
# The end="" parameter in the print function is used to avoid moving to the next line after
# printing each space or asterisk. After both inner loops complete, a print() statement is used to move to the next line for the next row of the pyramid.
#--------------------------------------------------------------------------------------------#diamond pattern
n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")
    for k in range(2*i+1):
        print("*", end="")
    print()
for i in range(n-1):
    for j in range(i+1):
        print(" ", end="")
    for k in range(2*(n-i-1)-1):
        print("*", end="")
    print()
# Output:
#     *
#    ***
#   *****
#  *******
# *********
# *********
# *******
# *****
# ***
# *
# Explanation: The outer loop runs n times (for each row). The first inner loop prints
# spaces to center the asterisks, and the second inner loop prints the asterisks. The number of spaces decreases and the number of asterisks increases with each row.