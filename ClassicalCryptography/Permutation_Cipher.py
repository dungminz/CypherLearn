### Permutation Cipher

def encode(plaintext, m, key):
    s = ""
    i = 0
    while(i < len(plaintext)):
        s += plaintext[i - i % m + key[i % m] - 1].upper()
        i += 1
    return s

def invKey(m, key):
    A = [0] * m
    for i in range(m):
        A[key[i] - 1] = i + 1
    return A

def decode(ciphertext, m, key):
    key_inv = invKey(m, key)
    print("Key inv: ", key_inv)
    return encode(ciphertext, m, key_inv).lower()

m = 6
k = [3, 5, 1, 6, 4, 2]

s = "shesellsseashellsbytheseashore"
print("Text:   " + s)

c = encode(s, m, k)
print("Encode: " + c)

p = decode(c, m, k)
print("Decode: " + p)