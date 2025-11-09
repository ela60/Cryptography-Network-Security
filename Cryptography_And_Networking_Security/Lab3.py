def encrypt_transposition(plaintext, width):
    # Create matrix row-wise
    matrix = [plaintext[i:i+width] for i in range(0, len(plaintext), width)]
    
    # Read column-wise
    ciphertext = ''
    for col in range(width):
        for row in matrix:
            if col < len(row):
                ciphertext += row[col]
    return ciphertext

def decrypt_transposition(ciphertext, width):
    # Calculate number of rows
    n_rows = len(ciphertext) // width
    if len(ciphertext) % width != 0:
        n_rows += 1
    
    # Create empty matrix
    matrix = ['' for _ in range(n_rows)]
    
    # Fill column-wise
    index = 0
    for col in range(width):
        for row in range(n_rows):
            if index < len(ciphertext):
                matrix[row] += ciphertext[index]
                index += 1
                
    # Read row-wise
    plaintext = ''.join(matrix)
    return plaintext

# Example usage
plaintext = "DEPARTMENT OF COMPUTER SCIENCE AND TECHNOLY UNIVERSITY OF RAJSHAHI BANGLADESH"
width = 8

ciphertext = encrypt_transposition(plaintext, width)
print("Ciphertext:", ciphertext)

decrypted = decrypt_transposition(ciphertext, width)
print("Decrypted:", decrypted)
