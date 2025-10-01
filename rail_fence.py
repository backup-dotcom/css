def rail_fence_cipher_encrypt(text, rails):
    fence = [""] * rails
    #fence = [ "", "" , ""]
    rail = 0
    step = 1
    for ch in text:
        fence[rail] += ch
        rail += step
        if rail == 0 or rail == rails - 1:
            step *= -1
    return "".join(fence) #no space


def rail_fence_cipher_decrypt(ciphertext, rails):
    pattern = [["\n" for _ in range(len(ciphertext))] for _ in range(rails)]
    rail, step = 0, 1
    for i in range(len(ciphertext)):
        pattern[rail][i] = "*"
        rail += step
        if rail == 0 or rail == rails - 1:
            step *= -1

    index = 0
    for r in range(rails):
        for c in range(len(ciphertext)):
            if pattern[r][c] == "*" and index < len(ciphertext):
                pattern[r][c] = ciphertext[index]
                index += 1
    print(pattern)

    result = []
    rail, step = 0, 1
    for i in range(len(ciphertext)):
        result.append(pattern[rail][i])
        rail += step
        if rail == 0 or rail == rails - 1:
            step *= -1

    return "".join(result)


# Verification
msg = "HELLO WORLD"
for r in [3, 4]:
    encrypted = rail_fence_cipher_encrypt(msg, r)
    decrypted = rail_fence_cipher_decrypt(encrypted, r)
    print(f"{r} rails -> Encrypted: {encrypted}, Decrypted: {decrypted}, Verified: {msg == decrypted}")
