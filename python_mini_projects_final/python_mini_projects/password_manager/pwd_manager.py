"""
Password Manager
----------------
A simple encrypted password manager using Fernet symmetric encryption.
Passwords are stored encrypted at rest — the key file must be kept safe.

Usage:
    python pwd_manager.py

Requirements:
    pip install cryptography
"""

from pathlib import Path
from cryptography.fernet import Fernet

KEY_FILE = Path("key.key")
PASSWORDS_FILE = Path("passwords.txt")


# ── Key management ────────────────────────────────────────────────────────────

def load_or_create_key() -> bytes:
    """
    Load the encryption key from disk, creating one if it doesn't exist.

    Returns:
        The raw Fernet key bytes.
    """
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    print(f"🔑 New key generated and saved to '{KEY_FILE}'. Keep this file safe!")
    return key


def get_cipher() -> Fernet:
    """Return a Fernet cipher initialised with the stored key."""
    return Fernet(load_or_create_key())


# ── Core operations ───────────────────────────────────────────────────────────

def view_passwords(cipher: Fernet) -> None:
    """
    Decrypt and print all stored accounts and passwords.

    Args:
        cipher: Initialised Fernet cipher.
    """
    if not PASSWORDS_FILE.exists() or PASSWORDS_FILE.stat().st_size == 0:
        print("No passwords stored yet.")
        return

    print(f"\n{'Account':<20} {'Password'}")
    print("-" * 40)
    for line in PASSWORDS_FILE.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            account, encrypted_pwd = line.split("|", 1)
            password = cipher.decrypt(encrypted_pwd.encode()).decode()
            print(f"{account:<20} {password}")
        except Exception:
            print(f"  ⚠️  Could not decrypt entry: {line}")
    print()


def add_password(cipher: Fernet) -> None:
    """
    Prompt the user for an account name and password, encrypt, and save.

    Args:
        cipher: Initialised Fernet cipher.
    """
    account = input("Account name: ").strip()
    password = input("Password: ").strip()

    if not account or not password:
        print("Account name and password cannot be empty.")
        return

    encrypted_pwd = cipher.encrypt(password.encode()).decode()
    with PASSWORDS_FILE.open("a") as f:
        f.write(f"{account}|{encrypted_pwd}\n")
    print(f"✅ Password for '{account}' saved.")


# ── Main loop ─────────────────────────────────────────────────────────────────

def main() -> None:
    print("=== 🔐 Password Manager ===")
    cipher = get_cipher()

    while True:
        choice = input("\n[v]iew  [a]dd  [q]uit → ").strip().lower()
        if choice in ("q", "quit"):
            print("Goodbye!")
            break
        elif choice in ("v", "view"):
            view_passwords(cipher)
        elif choice in ("a", "add"):
            add_password(cipher)
        else:
            print("Unknown option. Enter v, a, or q.")


if __name__ == "__main__":
    main()
