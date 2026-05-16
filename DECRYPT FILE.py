import os
from cryptography.fernet import Fernet

# === Paths ===
file_directory = "D:\\Keylogger\\Python"
key_path = os.path.join(file_directory, "encryption.key")

# Encrypted input and decrypted output mapping
encrypted_files = {
    "log.txt": "decrypted_log.txt",
    "clipboard.txt": "decrypted_clipboard.txt",
    "systeminfo.txt": "decrypted_systeminfo.txt",
    "audio.wav.enc": "decrypted_audio.wav",
    "screenshot.png.enc": "decrypted_screenshot.png"
}

# === Load Encryption Key ===
with open(key_path, "rb") as key_file:
    key = key_file.read()
fernet = Fernet(key)

# === Decrypt Function ===
def decrypt_file(input_file, output_file):
    input_path = os.path.join(file_directory, input_file)
    output_path = os.path.join(file_directory, output_file)

    try:
        with open(input_path, "rb") as f:
            encrypted_data = f.read()
        decrypted_data = fernet.decrypt(encrypted_data)

        # Write as binary for all file types
        with open(output_path, "wb") as f:
            f.write(decrypted_data)

        print(f"✅ Decrypted: {output_file}")
    except Exception as e:
        print(f"❌ Failed to decrypt {input_path}: {e}")

# === Run Decryption ===
for enc, dec in encrypted_files.items():
    decrypt_file(enc, dec)
