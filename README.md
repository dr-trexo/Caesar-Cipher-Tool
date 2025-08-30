# 🔐 Caesar Cipher Advanced Tool

A simple yet powerful **Caesar Cipher encryption & decryption tool** for both **text** and **files**.  
It features a **colorful command-line interface**, ASCII-art banner, and logging for operations.  

---

## ✨ Features
- Encrypt or decrypt **text** directly.
- Encrypt or decrypt entire **files** (saves output automatically).
- Fancy **ASCII banner** with author tag (`Made by l1quid`).
- **Color-coded UI** for better readability.
- Logs all operations to `caesar_tool.log`.

---

## 📦 Requirements

- **Python 3.6+**
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

### `requirements.txt` contents:
```
pyfiglet
colorama
```

---

## ⚙️ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/caesar-cipher-tool.git
   cd caesar-cipher-tool
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the tool:
   ```bash
   python3 caesar_cipher.py
   ```

---

## 🚀 Usage

After running, you’ll see a **banner** and menu:

```bash
  ____   ______   ______     ______     ______     ______  
 /\  ___\ /\  ___\ /\  == \   /\  ___\   /\  ___\   /\__  _\ 
 \ \  __\ \ \  __\ \ \  __<   \ \___  \  \ \ \____  \/_/\ \/ 
  \ \_\    \ \_____\ \ \_\ \_\  \/\_____\  \ \_____\    \ \_\ 
   \/_/     \/_____/  \/_/ /_/   \/_____/   \/_____/     \/_/ 

                                   Made by l1quid

🔐 Advanced Caesar Cipher Tool
=================================

Available Options:
  1) Encrypt Text
  2) Decrypt Text
  3) Encrypt File
  4) Decrypt File
  5) Exit
```

### Example (Encrypting text)
```
Choose an option [1-5]: 1
Enter shift value (number): 3
Enter your message: hello world

✅ Result:
khoor zruog
```

### Example (Decrypting a file)
```
Choose an option [1-5]: 4
Enter shift value (number): 5
Enter full path to file: sample.txt

✅ Success! Output saved to:
sample_dec.txt
```

---

## 📝 Logs

All operations (text or file encryption/decryption) are logged to:
```
caesar_tool.log
```

---

## 👨‍💻 Author
Made by **l1quid**  
