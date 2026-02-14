# 🔐 Password Cracker - Educational Tool

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/License-Educational-green?style=for-the-badge" alt="License">
</p>

## ⚠️ Important Disclaimer

> **This tool is for EDUCATIONAL PURPOSES ONLY!**
> 
> - Only use this tool on systems you own or have explicit written permission to test
> - Unauthorized access to computer systems is illegal and unethical
> - The developers assume no liability for misuse of this tool
> - This project is meant to help people understand password security and how hash algorithms work

---

## 📖 Table of Contents

1. [What is Password Cracker?](#what-is-password-cracker)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Quick Start Guide](#quick-start-guide)
5. [Understanding Hashes](#understanding-hashes)
6. [How to Use](#how-to-use)
   - [Dictionary Attack](#dictionary-attack)
   - [Brute Force Attack](#brute-force-attack)
7. [Command Line Options](#command-line-options)
8. [Examples](#examples)
9. [Understanding the Output](#understanding-the-output)
10. [Tips for Beginners](#tips-for-beginners)
11. [FAQ](#faq)

---

## 🔍 What is Password Cracker?

Password Cracker is a Python-based educational tool that demonstrates how password cracking works through two methods:

### 1. Dictionary Attack 🔤
- Uses a list of common passwords (wordlist)
- Checks each word against the hash
- Fast but limited to words in the list

### 2. Brute Force Attack 💪
- Systematically tries all possible combinations
- Can find any password within the specified criteria
- Takes longer but more thorough

### Supported Hash Algorithms:
| Algorithm | Description |
|-----------|-------------|
| MD5 | 128-bit hash, commonly used (not secure) |
| SHA1 | 160-bit hash (deprecated) |
| SHA256 | 256-bit hash (more secure) |
| SHA512 | 512-bit hash (most secure) |
| NTLM | Windows NT hash |

---

## 💻 Prerequisites

Before you begin, you need:

### 1. Python Installed
This tool requires **Python 3.7 or higher**.

**Windows:**
- Download Python from [python.org](https://www.python.org/downloads/)
- During installation, check ✅ "Add Python to PATH"
- Open Command Prompt and type: `python --version`

**macOS:**
- Open Terminal and type: `brew install python3`
- Or download from [python.org](https://www.python.org/downloads/)

**Linux:**
- Open terminal and type: `sudo apt install python3` (Debian/Ubuntu)
- Or: `sudo yum install python3` (Fedora/RHEL)

### 2. Verify Python Installation
```
bash
python --version
# Should output: Python 3.x.x
```

---

## 📦 Installation

### Step 1: Get the Files
Clone or download this project to your computer.

### Step 2: Navigate to the Project Folder
```
bash
cd "path/to/Password Cracker"
```

### Step 3: (Optional) Create a Sample Wordlist
```
bash
python password_cracker.py --create-wordlist
```
This creates a `wordlist.txt` file with common passwords.

---

## 🚀 Quick Start Guide

### Step 1: Create a Test Hash
First, let's create a hash to practice on:

```
bash
# Hash "password" using MD5
python -c "import hashlib; print(hashlib.md5('password'.encode()).hexdigest())"
```

Output: `5f4dcc3b5aa765d61d8327deb882cf99`

### Step 2: Crack the Hash
Now let's crack it:

```
bash
python password_cracker.py --hash 5f4dcc3b5aa765d61d8327deb882cf99 -a md5 -w wordlist.txt
```

**Congratulations!** You just cracked your first password! 🎉

---

## 🧠 Understanding Hashes

### What is a Hash?
A hash is like a digital fingerprint for data. It's a one-way function:
- **Input:** Any text (password)
- **Output:** A fixed-length string of characters

Example:
```
Input:  "password"
Hash:   5f4dcc3b5aa765d61d8327deb882cf99
```

### Why Can't We "Reverse" a Hash?
Think of it like mixing paint:
- You can mix colors → easy
- But you can't "unmix" to get original colors → hard/impossible

### Common Hash Algorithms:
```
MD5:    5f4dcc3b5aa765d61d8327deb882cf99 (32 chars)
SHA1:   5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8 (40 chars)
SHA256: 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8 (64 chars)
```

---

## 📋 How to Use

### Dictionary Attack (Recommended for Beginners)

This is the fastest way to crack passwords that are common words.

```
bash
python password_cracker.py -h <HASH> -a <ALGORITHM> -w <WORDLIST>
```

**Parameters:**
- `-h` or `--hash` : The hashed password you want to crack
- `-a` or `--algorithm` : Hash type (md5, sha1, sha256, sha512, ntlm)
- `-w` or `--wordlist` : Path to wordlist file

**Example:**
```
bash
python password_cracker.py --hash 5f4dcc3b5aa765d61d8327deb882cf99 --algorithm md5 --wordlist wordlist.txt
```

### Brute Force Attack

Tries all possible character combinations. Slower but more thorough.

```
bash
python password_cracker.py -h <HASH> -a <ALGORITHM> -b -min <MIN> -max <MAX> -c <CHARSET>
```

**Parameters:**
- `-b` or `--bruteforce` : Enable brute force mode
- `-min` : Minimum password length
- `-max` : Maximum password length
- `-c` : Character set (lowercase, uppercase, digits, etc.)

**Example:**
```
bash
python password_cracker.py -h e10adc3949ba59abbe56e057f20f883e -a md5 -b -min 1 -max 4 -c lower
```

---

## ⚙️ Command Line Options

| Option | Short | Description | Example |
|--------|-------|-------------|---------|
| `--hash` | `-h` | Target hash to crack | `-h 5f4dcc3b5aa765d61d8327deb882cf99` |
| `--algorithm` | `-a` | Hash algorithm | `-a md5` |
| `--wordlist` | `-w` | Path to wordlist | `-w wordlist.txt` |
| `--bruteforce` | `-b` | Use brute force | `-b` |
| `--min-length` | `-min` | Min password length | `-min 1` |
| `--max-length` | `-max` | Max password length | `-max 6` |
| `--charset` | `-c` | Character set | `-c lower` |
| `--threads` | `-t` | Number of threads | `-t 4` |
| `--verbose` | `-v` | Show detailed output | `-v` |
| `--create-wordlist` | - | Create sample wordlist | `--create-wordlist` |

### Character Sets:
| Value | Characters |
|-------|------------|
| `lower` or `l` | abcdefghijklmnopqrstuvwxyz |
| `upper` or `u` | ABCDEFGHIJKLMNOPQRSTUVWXYZ |
| `letters` or `a` | a-z + A-Z |
| `digits` or `d` | 0-9 |
| `alphanum` | a-z + A-Z + 0-9 |
| `special` or `s` | !@#$%^&*()_+-=[]{}|;':",./<>? |
| `all` | Everything above |

---

## 📝 Examples

### Example 1: Crack a Simple Password (Dictionary)

**Target:** Hash of "password"
```
bash
python password_cracker.py -h 5f4dcc3b5aa765d61d8327deb882cf99 -a md5 -w wordlist.txt
```

**Output:**
```
   ____                  _      ____  ___ _____ 
  / ___| _ __ ___   __ _| |    |  _ \|_ _/ ___|
  \___ \| '_ ` _ \ / _` | |    | |_) || | |___ 
   ___) | | | | | | (_| | |    |  __/ | | |___ 
  |____/|_| |_| |_|\__,_|_|    |_|   |___|\____|
    
Password Cracker v1.0 - Educational Tool
==================================================

[*] Starting Dictionary Attack
[*] Wordlist: wordlist.txt
[*] Threads: 4
[*] Total words in wordlist: 100
[*] Loading wordlist...
[*] Loaded 100 words

[*] Progress: 100.0% | Attempts: 100 | Rate: 1000/s | Time: 0.1s
[+] PASSWORD FOUND: password
[+] Time taken: 0.12 seconds
[+] Total attempts: 100

==================================================
[SUCCESS] Password cracked: password
==================================================
```

### Example 2: Brute Force (Short Password)

**Target:** Hash of "abc" (MD5)
```
bash
python password_cracker.py -h 900150983cd24fb0d6963f7d28e17f72 -a md5 -b -min 1 -max 3 -c lower
```

### Example 3: Using More Threads (Faster)

```
bash
python password_cracker.py -h <HASH> -a md5 -w wordlist.txt -t 8
```

### Example 4: SHA256 Hash

```
bash
python password_cracker.py -h 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8 -a sha256 -w wordlist.txt
```

### Example 5: Create Your Own Wordlist

```
bash
# First, create the wordlist
python password_cracker.py --create-wordlist

# Then use it
python password_cracker.py -h <YOUR_HASH> -a md5 -w wordlist.txt
```

---

## 📊 Understanding the Output

When you run the tool, you'll see:

```
[*] Starting Dictionary Attack     ← Attack mode started
[*] Wordlist: wordlist.txt         ← Wordlist being used
[*] Threads: 4                     ← Number of parallel threads
[*] Total words in wordlist: 100  ← How many words to check

[*] Progress: 50.0% | Attempts: 50 | Rate: 500/s | Time: 0.1s
     │              │              │         │
     │              │              │         └─ Time elapsed
     │              │              └─ Attempts per second
     │              └─ Total attempts so far
     └─ Percentage complete

[+] PASSWORD FOUND: password       ← Success!
[+] Time taken: 0.12 seconds       ← How long it took
[+] Total attempts: 100            ← Total tries

[SUCCESS] Password cracked: password  ← Final result
```

---

## 💡 Tips for Beginners

### 1. Start with Dictionary Attacks
- They're faster and work well for common passwords
- Most people use simple passwords like "password123"

### 2. Use Good Wordlists
- The included wordlist has ~100 common passwords
- For practice, you can download bigger wordlists online
- Good wordlist: rockyou.txt, crackstation.txt

### 3. Start with Short Passwords for Brute Force
```
bash
# Start small
-min 1 -max 3

# Then increase gradually
-min 1 -max 4
-min 1 -max 5
```

### 4. More Threads = Faster
```
bash
# Default is 4 threads
-t 4

# Try 8 for faster cracking (if you have a good CPU)
-t 8
```

### 5. Understanding Time Estimates
- 4 characters (lowercase): ~12 million combinations → seconds
- 6 characters (lowercase): ~300 million combinations → minutes/hours
- 8 characters (all): ~6 quadrillion combinations → YEARS

---

## ❓ FAQ

### Q: Why does cracking take so long?
**A:** The more characters and length, the more combinations exist. Each additional character multiplies the possibilities exponentially.

### Q: Is this tool illegal?
**A:** It's legal to own and study. However, using it on systems without permission is illegal. Only practice on passwords you create yourself!

### Q: Why can't some passwords be cracked?
**A:** Either:
- Password is not in the wordlist (dictionary attack)
- Password is too long (brute force would take too long)
- Different hash algorithm was used

### Q: What's the difference between MD5 and SHA256?
**A:** SHA256 is more secure (longer hash, harder to crack). MD5 is faster but has known vulnerabilities.

### Q: Can I crack any password?
**A:** In theory, yes (given enough time). But realistically:
- Dictionary: Limited to wordlist
- Brute Force: Limited by time/computing power

### Q: How do I create a hash to practice on?
```
bash
# Python one-liner
python -c "import hashlib; print(hashlib.md5('yourpassword'.encode()).hexdigest())"
```

---

## 🔒 Security Best Practices

Now that you understand how password cracking works, here's how to protect yourself:

1. **Use Strong Passwords**
   - At least 12 characters
   - Mix of uppercase, lowercase, numbers, symbols
   - Don't use dictionary words

2. **Use Unique Passwords**
   - Don't reuse passwords across sites

3. **Use a Password Manager**
   - Tools like Bitwarden, 1Password

4. **Enable Two-Factor Authentication**
   - Adds extra layer of security

---

## 📚 Learning More

Want to learn more about password security?

- Research: "password hashing"
- Study: Hash algorithms (MD5, SHA, bcrypt)
- Learn about: Salt, Pepper, Key Derivation Functions
- Explore: OWASP Password Storage Cheat Sheet

---

## 🙏 Acknowledgments

This tool is for educational purposes to help understand:
- How password hashing works
- Why using strong passwords matters
- The importance of proper password storage

---

## 📄 License

This project is provided for **educational purposes only**.

Use responsibly and only on systems you own or have permission to test.

---

<p align="center">
Made with ❤️ for educational purposes
</p>
