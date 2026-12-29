
def encrypt(data, key):
    return bytes(
        byte ^ key[i % len(key)]
        for i, byte in enumerate(data)
    )

message = input("Enter message to send: ")

shared_key = b"SECRET"
wrong_key = b"WRONG!"

# Convert message into bytes
data = message.encode()

# Encrypt the message
encrypted = encrypt(data, shared_key)

print("\nOriginal Message:", message)
print("Captured Encrypted Data:", encrypted.hex())

# Decrypt using incorrect key
wrong_decryption = encrypt(encrypted, wrong_key)
print("\nUsing Wrong Key:", wrong_decryption.decode(errors="replace"))

# Decrypt using correct key
decrypted = encrypt(encrypted, shared_key)
print("Using Correct Key:", decrypted.decode())

