### Hill Cipher
import numpy as np

def encode(plaintext, m, key):
    s = ""
    A = []
    i = 0
    while(i < len(plaintext)):
        A.append(ord(plaintext[i]) - ord('a'))
        if len(A) == m:
            s += "".join([chr(x + ord('a')) for x in np.dot(np.array(A), key) % 26])
            A = []
        i += 1
    return s

def adj(m, key):
    A = np.zeros((m, m), dtype=int)
    for i in range(m):
        B = np.delete(key, i, axis=0)
        for j in range(m):
            x = np.linalg.det(np.delete(B, j, axis=1))
            x = int(round(x))
            x *= (-1) ** (i + j)
            A[j, i] = x % 26
    return A


def decode(ciphertext, m, key):
    det = int(round(np.linalg.det(key)))
    det_inv = pow(det + 26, -1, 26)
    key_inv = np.dot(det_inv, adj(m, key)) % 26
    print("inv key: ")
    print(key_inv)
    return encode(ciphertext, m, key_inv)

s = "hengapnhauvaochieuthubay"
print("Text:   " + s)

m = 2
k = np.array([[11, 8],
              [3, 7]])

m = 3
k = np.array([[3, 1, 2],
              [6, 1, 5],
              [7, 3, 1]])

# Permutation Cipher
# m = 6
# k = np.array([[0, 0, 1, 0, 0, 0],
#               [0, 0, 0, 0, 0, 1],
#               [1, 0, 0, 0, 0, 0],
#               [0, 0, 0, 0, 1, 0],
#               [0, 1, 0, 0, 0, 0],
#               [0, 0, 0, 1, 0, 0]])
# s = "shesellsseashellsbytheseashore"

if np.gcd(int(round(np.linalg.det(k))), 26) != 1:
    print("The key matrix has no inverse")
    exit(0)

c = encode(s, m, k)
print("Encode: " + c)

p = decode(c, m, k)
print("Decode: " + p)