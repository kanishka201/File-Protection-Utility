
import os
import sys
import hashlib
import base64
import argparse
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


ITERATIONS = 600000
SALT_SIZE = 16


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )

    return base64.urlsafe_b64encode(
        kdf.derive(password.encode())
    )


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def encrypt_file(input_file, output_file, password):
    if os.path.exists(output_file):
        print("Error: Output file already exists.")
        return

    salt = os.urandom(SALT_SIZE)
    key = derive_key(password, salt)
    fernet = Fernet(key)

    with open(input_file, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    with open(output_file, "wb") as file:
        file.write(salt + encrypted_data)

    print("\nFile encrypted successfully!")
    print("Encrypted file:", output_file)
    print("Original SHA-256:", calculate_hash(input_file))


def decrypt_file(input_file, output_file, password):
    if os.path.exists(output_file):
        print("Error: Output file already exists.")
        return

    try:
        with open(input_file, "rb") as file:
            data = file.read()

        if len(data) <= SALT_SIZE:
            print("Error: Invalid encrypted file.")
            return

        salt = data[:SALT_SIZE]
        encrypted_data = data[SALT_SIZE:]

        key = derive_key(password, salt)
        fernet = Fernet(key)

        decrypted_data = fernet.decrypt(encrypted_data)

        # Write only after successful decryption
        with open(output_file, "wb") as file:
            file.write(decrypted_data)

        print("\nFile decrypted successfully!")
        print("Restored file:", output_file)
        print("Restored SHA-256:", calculate_hash(output_file))

    except InvalidToken:
        print("\nError: Wrong password or corrupted encrypted file.")
    except OSError as error:
        print("File error:", error)


def main():
    parser = argparse.ArgumentParser(
        description="Password-Based File Protection Utility"
    )

    parser.add_argument(
        "command",
        choices=["encrypt", "decrypt"]
    )
    parser.add_argument("input")
    parser.add_argument("output")

    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print("Error: Input file not found.")
        return

    password = getpass("Enter password: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    if args.command == "encrypt":
        encrypt_file(args.input, args.output, password)
    else:
        decrypt_file(args.input, args.output, password)


if __name__ == "__main__":
    main()
