### Substitution Cipher

e = "XNYAHPOGZQWBTSFLRCVMUEKJDI"

def encode(plaintext):
    plaintext = plaintext.upper()
    s = ""
    for i in range(len(plaintext)):
        s += e[ord(plaintext[i]) - ord('A')]
    return s

def decode(ciphertext):
    s = ""
    for i in ciphertext:
        for j in range(len(e)):
            if i == e[j]:
                s += chr(j + ord('A'))
                break
    return s

s = "wewillmeetatmidnight"
print(s)

c = encode(s)
print("Encode: " + c)

p = decode(c)
print("Decode: " + p)