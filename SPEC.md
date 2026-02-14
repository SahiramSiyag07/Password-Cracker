# Password Cracker - Specification Document

## 1. Project Overview

- **Project Name**: Password Cracker
- **Project Type**: Command-line Security Tool (Educational Purpose)
- **Core Functionality**: A Python-based tool that attempts to crack hashed passwords using dictionary attacks or brute-force techniques with multi-threading support
- **Target Users**: Students learning about cybersecurity, cryptographic hash functions, and ethical hacking concepts

## 2. UI/UX Specification

### Layout Structure

- **Command-line Interface**: Terminal-based interface with clear sections
- **Sections**:
  - Header: Tool name and version
  - Input Section: Hash, hash type, attack mode selection
  - Progress Section: Real-time progress updates
  - Result Section: Success/failure message with cracked password

### Visual Design

- **Color Palette**:
  - Primary: Cyan (#00FFFF) - for headers and important info
  - Success: Green (#00FF00) - for successful crack display
  - Error: Red (#FF0000) - for failure messages
  - Warning: Yellow (#FFFF00) - for progress indicators
  - Default: White (#FFFFFF) - for regular text

- **Typography**:
  - Font: Monospace (terminal-style)
  - Headers: Bold uppercase
  - Body: Regular weight

- **Spacing**:
  - Line breaks between sections
  - Indented output for readability

### Components

- **Hash Input**: Accepts any hash string
- **Hash Type Selector**: MD5, SHA-1, SHA-256, SHA-512, NTLM
- **Attack Mode**:
  - Dictionary Attack (-w for wordlist)
  - Brute Force Attack (-b with length range)
- **Thread Count**: Configurable (-t for threads, default: 4)
- **Progress Bar**: Shows attempts made
- **Result Display**: Shows cracked password or failure message

## 3. Functionality Specification

### Core Features

1. **Hash Input Handling**
   - Accept hash string as command-line argument
   - Support multiple hash algorithms: MD5, SHA-1, SHA-256, SHA-512, NTLM
   - Validate hash format

2. **Dictionary Attack**
   - Read wordlist from file
   - Hash each word and compare with target
   - Support custom character sets

3. **Brute Force Attack**
   - Generate passwords using letters, digits, special characters
   - Configurable length range (min-max)
   - Character set options: lowercase, uppercase, digits, special

4. **Multi-threading**
   - Configurable thread count
   - Distribute workload across threads
   - Thread-safe hash comparison

5. **Progress Tracking**
   - Real-time progress updates
   - Show attempts per second
   - Estimated time remaining

### User Interactions

- Command-line arguments:
  - `-h, --hash`: Target hash (required)
  - `-a, --algorithm`: Hash algorithm (required): md5, sha1, sha256, sha512, ntlm
  - `-w, --wordlist`: Path to wordlist file (for dictionary attack)
  - `-b, --bruteforce`: Enable brute force mode
  - `-min, --min-length`: Minimum password length (default: 1)
  - `-max, --max-length`: Maximum password length (default: 8)
  - `-c, --charset`: Character set (default: lowercase)
  - `-t, --threads`: Number of threads (default: 4)
  - `-v, --verbose`: Verbose output

### Data Handling

- Read wordlist line by line (memory efficient)
- Generate passwords on-the-fly (no pre-generation)
- Thread-safe result sharing

### Edge Cases

- Invalid hash format
- Empty wordlist
- Wordlist file not found
- Invalid character set
- No match found
- Keyboard interrupt (graceful exit)

## 4. Acceptance Criteria

### Success Conditions

- [ ] Accepts hash and algorithm via command-line
- [ ] Successfully cracks dictionary attack with wordlist
- [ ] Successfully cracks brute force within reasonable time
- [ ] Multi-threading improves performance
- [ ] Displays progress in real-time
- [ ] Shows cracked password on success
- [ ] Shows failure message on timeout/no match
- [ ] Handles keyboard interrupt gracefully

### Visual Checkpoints

- [ ] Header displays with proper formatting
- [ ] Progress bar updates correctly
- [ ] Success message shows in green
- [ ] Failure message shows in red
- [ ] Error messages are clear and helpful

### Performance Targets

- Dictionary attack: Process ~10,000 words/second
- Brute force: Should find common passwords within reasonable time
- Multi-threading: At least 2x speedup with 4 threads
