# 🔐 Password Manager

A terminal-based encrypted password manager using **Fernet symmetric encryption** (AES-128-CBC under the hood).

## Features
- Passwords encrypted at rest — never stored in plaintext
- Auto-generates an encryption key on first run
- View all accounts with decrypted passwords
- Add new credentials interactively

## Setup

```bash
pip install cryptography
```

## Usage

```bash
python pwd_manager.py
```

On first run a `key.key` file is generated. **Back this up — losing it means losing access to your passwords.**

## Security Notes

> ⚠️ This is a learning project. For real passwords, use a dedicated manager like Bitwarden or 1Password.

- `key.key` — your encryption key. Never commit this to version control.
- `passwords.txt` — stores encrypted ciphertext. Safe to share (without the key), but best kept private.
- Add both files to `.gitignore`.

## Project Structure

```
password_manager/
├── pwd_manager.py   # Main script
├── key.key          # Generated on first run (gitignored)
├── passwords.txt    # Encrypted storage (gitignored)
└── README.md
```
