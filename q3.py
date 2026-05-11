# def update_dictionary(dct, key, value):
#     """
#     Task 1
#     - Create a function that updates a dictionary (dct) with a new key-value pair.
#     - If the key already exists in dct, print the original value, then update its value.
#     - Return the updated dictionary.
#     """
#     return


# # Task 2
# # Invoke the function "update_dictionary" using the following scenarios:
# # - {}, "name", "Alice"
# # - {"age": 25}, "age", 26

def update_dictionary(dct, key, value):   
    """    Task 1    
    - Updates a dictionary with a new key-value pair    
    - If the key already exists, print the original value    
    - Return the updated dictionary    """      

    
    # Check if key already exists. 
    if key in dct: 
            print("Original value:", dct[key])        
    # Update dictionary    
    dct[key] = value        

    return dct

print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))
