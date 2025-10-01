p = int(input("Enter prime number p: "))
g = int(input("Enter generator number g: "))
A = int(input("Enter private key of A: "))
B = int(input("Enter private key of B: "))

#calculating public keys of A,B
public_key_A = g**A % p
public_key_B = g**B % p

#calculating shared secret key on both ends
secret_A = public_key_B**A % p
secret_B = public_key_A**B % p

print(f"Public key of A : {public_key_A}")
print(f"Shared secret A : {secret_A}")
print(f"Public key of B : {public_key_B}")
print(f"Shared secret B : {secret_B}")