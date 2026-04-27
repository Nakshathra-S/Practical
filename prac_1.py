    result = int(a, 2) + int(b, 2)
    return bin(result)[2:]

# Example
print("Result :")
print(add_binary_string("101", "111"))   