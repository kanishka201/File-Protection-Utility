# File Protection Utility 🔐

A Python-based file encryption and decryption utility that protects files using password-based encryption. It allows users to securely encrypt files and restore them using the correct password.

## 📌 Project Overview

The File Protection Utility is designed to protect sensitive files from unauthorized access. It uses the Fernet symmetric encryption algorithm and PBKDF2HMAC key derivation to generate a secure encryption key from a user-provided password.

The application supports both text files and image files.

## ✨ Features

- Password-based file encryption.
- Secure file decryption.
- Fernet symmetric encryption.
- PBKDF2HMAC key derivation using SHA-256.
- Random 16-byte salt generation.
- 600,000 PBKDF2 iterations.
- Wrong-password detection.
- SHA-256 hash verification.
- Supports text files and image files.
- Prevents overwriting existing output files.
- Passwords are not stored in the source code.

## 🛠️ Technologies Used

- Python
- Cryptography Library
- Fernet Encryption
- PBKDF2HMAC
- SHA-256 Hashing

## 📂 Project Structure

```text
File-Protection-Utility/
│
├── file_protection.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the project folder**

```bash
cd File-Protection-Utility
```

**Step 3: Install the required library**

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

### 1. Encrypt a File

```bash
python file_protection.py encrypt sample.txt sample.txt.encrypted
```

Enter your password when prompted.

### 2. Decrypt a File

```bash
python file_protection.py decrypt sample.txt.encrypted restored_sample.txt
```

Enter the same password used during encryption.

### 3. Wrong Password Handling

If an incorrect password is entered, the application displays an error message and does not create the decrypted output file.

## 🔒 Security Implementation

The application follows these security practices:

1. Generates a random 16-byte salt for each encryption.
2. Derives a 256-bit encryption key using PBKDF2HMAC.
3. Uses SHA-256 as the key derivation hash algorithm.
4. Performs 600,000 PBKDF2 iterations.
5. Encrypts files using Fernet authenticated encryption.
6. Stores the salt alongside the encrypted file.
7. Handles incorrect passwords using InvalidToken exception handling.

## 🧪 Testing and Verification

The application was tested using:

- Text file encryption and decryption.
- Image file encryption and decryption.
- Incorrect password testing.
- SHA-256 hash comparison.

### SHA-256 Hash Verification

The original and decrypted files were compared using SHA-256 hashing.

**Result:** The original and decrypted file hashes matched exactly for both text and image tests.

This confirms that the decrypted files are identical to their original files.

## 🎯 Project Outcome

The File Protection Utility successfully encrypts and decrypts files using password-based encryption. It provides a simple and secure way to protect files and verifies file integrity through SHA-256 hash comparison.

## 👩‍💻 Author

**Kanishka G**

B.Tech – Artificial Intelligence and Data Science

## 📄 License

This project is developed for educational purposes.
