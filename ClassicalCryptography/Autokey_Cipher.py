### Autokey Cipher

mkKey = lambda text, key: (key + text)[:len(text)]

def encode(plaintext, key):
    s = ""
    for i in range(len(plaintext)):
        s += chr((ord(plaintext[i]) - ord('a') + ord(key[i]) - ord('a')) % 26 + ord('a'))
    return s

def decode(ciphertext, key):
    s = ""
    for i in range(len(ciphertext)):
        s += chr((ord(ciphertext[i]) - ord(key[i]) + 26) % 26 + ord('a'))
    return s

initial_key = "autokey"

s = "classicalcryptography"
print("Text:  ", s)

autokey = mkKey(s, initial_key)
print("Key:   ", autokey)

c = encode(s, autokey)
print("Encode:", c)

p = decode(c, autokey)
print("Decode:", p)