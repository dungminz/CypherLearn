### Shift Cipher

def encode(plaintext, key):
    s = ""
    for i in plaintext:
        s += chr((ord(i.upper()) - ord('A') + key) % 26 + ord('A'))
    return s

def decode(ciphertext, key):
    s = ""
    for i in ciphertext:
        s += chr((ord(i.upper()) - ord('A') + 26 - key) % 26 + ord('A'))
    return s

k = 11
s = "wewillmeetatmidnight"
print(s)

c = encode(s, k)
print("Encode: " + c)

p = decode(c, k)
print("Decode: " + p)

### Brute force
for i in range(26):
    print(f"Key = {i} : {decode(c, i)}")