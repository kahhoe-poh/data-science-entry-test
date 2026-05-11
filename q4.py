# def string_reverse(s):
#     """
#     Task 1
#     - Create a function that reverses a given string (s).
#     - s must be a string.
#     - Return the reversed string.
#     """
#     return


# # Task 2
# # Invoke the function "string_reverse" using the following scenarios:
# # - "Hello World"
# # - "Python"


def string_reverse(s):
    """
    Task 1
    - Reverses a given string
    - s must be a string
    - Returns the reversed string
    """
    
    # Check if input is a string
    if not isinstance(s, str):
        return -1
    
    # Reverse the string
    return s[::-1]


# Task 2: Invoke the function with given scenarios
print(string_reverse("Hello World"))
print(string_reverse("Python"))