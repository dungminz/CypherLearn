### Affine Cipher
import numpy as np

def mkdic(key):
    e = ""
    for i in range(26):
        e += chr((key[0]*i + key[1]) % 26 + ord('a'))
    print("e : " + e)
    return e

def encode(plaintext, key):
    e = mkdic(key)
    s = ""
    for i in plaintext:
        s += e[ord(i) - ord('a')]
    return s

def inv(x, mod):
    return pow(x, -1, 26)

def mkdicInv(key):
    d = ""
    for i in range(26):
        d += chr(inv(key[0], 26) * (i - key[1]) % 26 + ord('a'))
    print("d : " + d)
    return d

def decode(ciphertext, key):
    d = mkdicInv(key)
    s = ""
    for i in ciphertext:
        s += d[ord(i) - ord('a')]
    return s

a = 5
b = 8
k = (a, b)

if np.gcd(a, 26) != 1:
    print("Key has no modular inverse")
    exit(1)

s = "wewillmeetatmidnight"
print(s)

c = encode(s, k)
print("Encode: " + c)

p = decode(c, k)
print("Decode: " + p)