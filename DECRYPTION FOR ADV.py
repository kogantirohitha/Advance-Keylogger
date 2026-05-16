import os
from cryptography.fernet import Fernet

# === Paths ===
file_directory = "D:\\Keylogger\\Python"
key_path = os.path.join(file_directory, "encryption.key")

# Files to decrypt (add more if needed)
encrypted_files = {
    "log.txt": os.path.join(file_directory, "log.txt"),
    "clipboard.txt": os.path.join(file_directory, "clipboard.txt"),
    "audio.wav": os.path.join(file_directory, "audio.wav"),
    "screenshot.png": os.path.join(file_directory, "screenshot.png"),
    "systeminfo.txt": os.path.join(file_directory, "systeminfo.txt"),
}

# === Load Key ===
with open(key_path, "rb") as key_file:
    key = key_file.read()
fernet = Fernet(key)

# === Decrypt Function ===
def decrypt_file(file_path, output_name=None):
    try:
        if output_name is None:
            output_name = "decrypted_" + os.path.basename(file_path)

        with open(file_path, "rb") as f:
            encrypted_data = f.read()
        decrypted_data = fernet.decrypt(encrypted_data)

        out_path = os.path.join(file_directory, output_name)

        with open(out_path, "wb") as f:
            f.write(decrypted_data)

        print(f"✅ Decrypted: {output_name}")
    except Exception as e:
        print(f"❌ Failed to decrypt {file_path}: {e}")

# === Decrypt All ===
for name, path in encrypted_files.items():
    decrypt_file(path)
