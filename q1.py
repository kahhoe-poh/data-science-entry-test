# def swap(x, y):
#     """
#     Task 1
#     - Create a function that would swap the value of x and y using only x and y as variables.
#     - x and y must be numeric.
#     - Return -1 if x and y is not numeric, and
#     - print the swapped values if both x and y are numeric.
#     """
#     return


# # Task 2
# # Invoke the function "swap" using the following scenarios:
# # - "Apple", 10
# # - 9, 17

def swap(x, y):
    # Check if both x and y are numeric 
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1
    
    # Swap values using only x and y
    x, y = y, x
    
    # Print swapped values
    print("Swapped values:")
    print("x =", x)
    print("y =", y)

#swap(10, 20)  

x = input("Enter x :")
y = input("Enter y :")

try:
    x = int(x)
    y = int(y)
except ValueError:
    print ("Value of x and y can only be swapped if both are numeric.")


swap(x, y)
