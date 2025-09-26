### Synchronous stream Cipher

import base64

def keyGen(k, m = 0):
    for i in range(8 - m):
        k = (k << 1) ^ ((k >> 3 & 1) ^ (k >> 2 & 1))
    return k & 0xff

def initKey(vt, m):
    k = 0
    for i in vt:
        k = (k << 1) ^ i
    return keyGen(k, m)

def encode(plaintext_bytes, key):
    b = bytearray()
    for i in plaintext_bytes:
        b.append(i ^ key)
        key = keyGen(key)
    return b

def decode(ciphertext, key):
    return encode(ciphertext, key)

# Algorim : fomula.png

m = 4 # fomula_4.png
vector_init = [1, 0, 0, 0]

k = initKey(vector_init, m)

s = "streamcipher"
print("Text:  ", s)

c = encode(s.encode(), k)
print("Encode:", c.hex(), "(hex)")
print("Encode:", base64.b64encode(c).decode(), "(base64)")

p = decode(c, k)
print("Decode:", p.decode())