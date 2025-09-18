### Vinegere Cipher

def encode(plaintext, m, key):
    s = ""
    i = 0
    while i < len(plaintext):
        s += chr((ord(plaintext[i]) - ord('a') + ord(key[i % m]) - ord('A')) % 26 + ord('a'))
        i += 1
    return s

def decode(ciphertext, m, key):
    s = ""
    i = 0
    while i < len(ciphertext):
        s += chr((ord(ciphertext[i]) - ord('a') - (ord(key[i % m]) - ord('A'))) % 26 + ord('a'))
        i += 1
    return s

m = 6
k = "CIPHER"

s = "thiscryptosystemisnotsecure"
print("Text:   " + s)

c = encode(s, m, k)
print("Encode: " + c)

p = decode(c, m, k)
print("Decode: " + p)