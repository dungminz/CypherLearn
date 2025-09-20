### Hill Cipher
import pwn as a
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
    return key


def decode(ciphertext, m, key):
    det_inv = pow(int(np.linalg.det(key)) + 26, -1, 26)
    key_inv = np.dot(det_inv, adj(m, key))
    print("inv key: ")
    print(key_inv)
    return encode(ciphertext, m, key_inv)

m = 2
k = np.array([[11, 8],
              [3, 7]])

if np.gcd(int(np.linalg.det(k)), 26) != 1:
    print("nope")

s = "hengapnhauvaochieuthubay"
print("Text:   " + s)

c = encode(s, m, k)
print("Encode: " + c)

p = decode(c, m, k)
print("Decode: " + p)