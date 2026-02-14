#!/usr/bin/env python3
"""
Password Cracker - Educational Tool
A Python-based tool that attempts to crack hashed passwords using 
dictionary attacks or brute-force techniques with multi-threading support.

NOTE: This tool is for educational purposes only. 
Use only on systems you own or have explicit permission to test.
"""

import argparse
import hashlib
import itertools
import os
import string
import sys
import threading
import time
from datetime import datetime
from queue import Queue
from typing import Optional, Set

# ANSI color codes
class Colors:
    HEADER = '\033[95m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

# Global variables for thread control
stop_flag = threading.Event()
found_password = None
found_lock = threading.Lock()
attempts = 0
attempts_lock = threading.Lock()
start_time = None


def print_banner():
    """Print the tool banner"""
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print(r"""
   ____                  _      ____  ___ _____%s
  / ___| _ __ ___   __ _| |    |  _ \|_ _/ ___|%s
  \___ \| '_ ` _ \ / _` | |    | |_) || | |___ %s
   ___) | | | | | | (_| | |    |  __/ | | |___ %s
  |____/|_| |_| |_|\__,_|_|    |_|   |___|\____|%s
    """ % (Colors.ENDC, Colors.ENDC, Colors.ENDC, Colors.ENDC, Colors.ENDC))
    print(f"{Colors.ENDC}")
    print(f"{Colors.CYAN}Password Cracker v1.0 - Educational Tool{Colors.ENDC}")
    print(f"{Colors.CYAN}{'=' * 50}{Colors.ENDC}\n")


def hash_password(password: str, algorithm: str) -> str:
    """Hash a password using the specified algorithm"""
    password_bytes = password.encode('utf-8')
    
    algorithm = algorithm.lower()
    
    if algorithm == 'md5':
        return hashlib.md5(password_bytes).hexdigest()
    elif algorithm == 'sha1':
        return hashlib.sha1(password_bytes).hexdigest()
    elif algorithm == 'sha256':
        return hashlib.sha256(password_bytes).hexdigest()
    elif algorithm == 'sha512':
        return hashlib.sha512(password_bytes).hexdigest()
    elif algorithm == 'ntlm':
        # NTLM hash simulation (for educational purposes)
        return hashlib.md4(password_bytes).hexdigest()
    else:
        raise ValueError(f"Unsupported algorithm: {algorithm}")


def get_charset(charset_arg: str) -> str:
    """Get character set based on argument"""
    charset_arg = charset_arg.lower()
    
    charsets = {
        'lowercase': string.ascii_lowercase,
        'l': string.ascii_lowercase,
        'uppercase': string.ascii_uppercase,
        'u': string.ascii_uppercase,
        'letters': string.ascii_letters,
        'a': string.ascii_letters,
        'digits': string.digits,
        'd': string.digits,
        'alphanumeric': string.ascii_letters + string.digits,
        'alphanum': string.ascii_letters + string.digits,
        'special': string.punctuation,
        's': string.punctuation,
        'all': string.ascii_letters + string.digits + string.punctuation,
    }
    
    return charsets.get(charset_arg, string.ascii_letters + string.digits)


def worker_dictionary(target_hash: str, algorithm: str, queue: Queue, thread_id: int, verbose: bool):
    """Worker function for dictionary attack"""
    global found_password, attempts
    
    while not stop_flag.is_set():
        try:
            password = queue.get(timeout=0.1)
        except:
            continue
        
        if password is None:  # Poison pill
            queue.put(None)
            break
        
        # Hash and compare
        with attempts_lock:
            current_attempts = attempts
            attempts += 1
        
        try:
            hashed = hash_password(password.strip(), algorithm)
        except:
            queue.task_done()
            continue
        
        if hashed.lower() == target_hash.lower():
            with found_lock:
                if found_password is None:
                    found_password = password.strip()
                    stop_flag.set()
        
        if verbose and current_attempts % 100 == 0:
            print(f"{Colors.WARNING}[Thread {thread_id}]{Colors.ENDC} Attempted: {current_attempts}")
        
        queue.task_done()


def worker_bruteforce(target_hash: str, algorithm: str, charset: str, 
                      min_len: int, max_len: int, queue: Queue, thread_id: int, verbose: bool):
    """Worker function for brute force attack"""
    global found_password, attempts
    
    for length in range(min_len, max_len + 1):
        if stop_flag.is_set():
            break
            
        # Generate combinations for this length
        for password_tuple in itertools.product(charset, repeat=length):
            if stop_flag.is_set():
                break
            
            password = ''.join(password_tuple)
            
            with attempts_lock:
                current_attempts = attempts
                attempts += 1
            
            try:
                hashed = hash_password(password, algorithm)
            except:
                continue
            
            if hashed.lower() == target_hash.lower():
                with found_lock:
                    if found_password is None:
                        found_password = password
                        stop_flag.set()
                return
            
            if verbose and current_attempts % 10000 == 0:
                print(f"{Colors.WARNING}[Thread {thread_id}]{Colors.ENDC} Attempted: {current_attempts}")
    
    # Signal completion
    queue.put(None)


def dictionary_attack(target_hash: str, algorithm: str, wordlist: str, 
                      threads: int, verbose: bool) -> Optional[str]:
    """Perform dictionary attack using wordlist"""
    global found_password, attempts, start_time, stop_flag
    
    print(f"\n{Colors.CYAN}[*] Starting Dictionary Attack{Colors.ENDC}")
    print(f"{Colors.CYAN}[*] Wordlist: {wordlist}{Colors.ENDC}")
    print(f"{Colors.CYAN}[*] Threads: {threads}{Colors.ENDC}")
    
    # Check if wordlist exists
    if not os.path.exists(wordlist):
        print(f"{Colors.FAIL}[-] Error: Wordlist file not found: {wordlist}{Colors.ENDC}")
        return None
    
    # Count words in wordlist
    try:
        with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:
            word_count = sum(1 for _ in f)
        print(f"{Colors.CYAN}[*] Total words in wordlist: {word_count:,}{Colors.ENDC}")
    except Exception as e:
        print(f"{Colors.FAIL}[-] Error reading wordlist: {e}{Colors.ENDC}")
        return None
    
    # Reset global variables
    found_password = None
    attempts = 0
    stop_flag = threading.Event()
    start_time = time.time()
    
    # Create queue
    queue = Queue()
    
    # Fill queue with words
    print(f"\n{Colors.CYAN}[*] Loading wordlist...{Colors.ENDC}")
    word_count_loaded = 0
    try:
        with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                if stop_flag.is_set():
                    break
                queue.put(line)
                word_count_loaded += 1
    except Exception as e:
        print(f"{Colors.FAIL}[-] Error loading wordlist: {e}{Colors.ENDC}")
        return None
    
    print(f"{Colors.CYAN}[*] Loaded {word_count_loaded:,} words{Colors.ENDC}")
    
    # Add poison pills
    for _ in range(threads):
        queue.put(None)
    
    # Start threads
    thread_list = []
    for i in range(threads):
        t = threading.Thread(target=worker_dictionary, 
                             args=(target_hash, algorithm, queue, i, verbose))
        t.start()
        thread_list.append(t)
    
    # Monitor progress
    last_attempts = 0
    while not stop_flag.is_set():
        time.sleep(1)
        current_attempts = attempts
        elapsed = time.time() - start_time
        rate = current_attempts / elapsed if elapsed > 0 else 0
        
        # Progress calculation
        progress = (current_attempts / word_count) * 100 if word_count > 0 else 0
        
        print(f"\r{Colors.WARNING}[*] Progress: {progress:.1f}% | "
              f"Attempts: {current_attempts:,} | "
              f"Rate: {rate:.0f}/s | "
              f"Time: {elapsed:.1f}s{Colors.ENDC}", end='', flush=True)
        
        # Check if all words processed
        if current_attempts >= word_count:
            break
    
    print()  # New line after progress
    
    # Wait for threads to finish
    for t in thread_list:
        t.join(timeout=1)
    
    elapsed = time.time() - start_time
    
    if found_password:
        print(f"\n{Colors.GREEN}[+] PASSWORD FOUND: {found_password}{Colors.ENDC}")
        print(f"{Colors.GREEN}[+] Time taken: {elapsed:.2f} seconds{Colors.ENDC}")
        print(f"{Colors.GREEN}[+] Total attempts: {attempts:,}{Colors.ENDC}")
        return found_password
    else:
        print(f"\n{Colors.FAIL}[-] Password not found in wordlist{Colors.ENDC}")
        print(f"{Colors.FAIL}[-] Time taken: {elapsed:.2f} seconds{Colors.ENDC}")
        return None


def bruteforce_attack(target_hash: str, algorithm: str, charset: str,
                      min_len: int, max_len: int, threads: int, verbose: bool) -> Optional[str]:
    """Perform brute force attack"""
    global found_password, attempts, start_time, stop_flag
    
    print(f"\n{Colors.CYAN}[*] Starting Brute Force Attack{Colors.ENDC}")
    print(f"{Colors.CYAN}[*] Character set: {charset}{Colors.ENDC}")
    print(f"{Colors.CYAN}[*] Password length: {min_len} to {max_len}{Colors.ENDC}")
    print(f"{Colors.CYAN}[*] Threads: {threads}{Colors.ENDC}")
    
    # Calculate total combinations
    total_combinations = sum(len(charset) ** i for i in range(min_len, max_len + 1))
    print(f"{Colors.CYAN}[*] Total combinations to check: {total_combinations:,}{Colors.ENDC}")
    
    # Reset global variables
    found_password = None
    attempts = 0
    stop_flag = threading.Event()
    start_time = time.time()
    
    # Create queue (for coordination, though we'll use itertools directly)
    queue = Queue()
    
    # Start threads with different length ranges
    thread_list = []
    lengths_per_thread = (max_len - min_len + 1) // threads
    remaining = (max_len - min_len + 1) % threads
    
    for i in range(threads):
        start_len = min_len + i * lengths_per_thread
        if i < remaining:
            start_len += i
        else:
            start_len += remaining
        
        end_len = start_len + lengths_per_thread
        if i >= remaining:
            end_len = min(start_len + lengths_per_thread - 1, max_len)
        else:
            end_len = min(start_len + lengths_per_thread, max_len)
        
        if start_len > max_len:
            break
        
        t = threading.Thread(target=worker_bruteforce,
                            args=(target_hash, algorithm, charset, start_len, end_len, queue, i, verbose))
        t.start()
        thread_list.append(t)
    
    # Monitor progress
    while not stop_flag.is_set():
        time.sleep(1)
        current_attempts = attempts
        elapsed = time.time() - start_time
        rate = current_attempts / elapsed if elapsed > 0 else 0
        
        # Progress calculation
        progress = (current_attempts / total_combinations) * 100 if total_combinations > 0 else 0
        
        print(f"\r{Colors.WARNING}[*] Progress: {progress:.4f}% | "
              f"Attempts: {current_attempts:,} | "
              f"Rate: {rate:.0f}/s | "
              f"Time: {elapsed:.1f}s{Colors.ENDC}", end='', flush=True)
    
    print()  # New line after progress
    
    # Wait for threads to finish
    for t in thread_list:
        t.join(timeout=1)
    
    elapsed = time.time() - start_time
    
    if found_password:
        print(f"\n{Colors.GREEN}[+] PASSWORD FOUND: {found_password}{Colors.ENDC}")
        print(f"{Colors.GREEN}[+] Time taken: {elapsed:.2f} seconds{Colors.ENDC}")
        print(f"{Colors.GREEN}[+] Total attempts: {attempts:,}{Colors.ENDC}")
        return found_password
    else:
        print(f"\n{Colors.FAIL}[-] Password not found{Colors.ENDC}")
        print(f"{Colors.FAIL}[-] Time taken: {elapsed:.2f} seconds{Colors.ENDC}")
        return None


def validate_hash(hash_string: str, algorithm: str) -> bool:
    """Validate hash format"""
    algorithm = algorithm.lower()
    
    # Expected lengths for different algorithms
    expected_lengths = {
        'md5': 32,
        'sha1': 40,
        'sha256': 64,
        'sha512': 128,
    }
    
    if algorithm in expected_lengths:
        expected_len = expected_lengths[algorithm]
        if len(hash_string) != expected_len:
            print(f"{Colors.WARNING}[!] Warning: {algorithm} hash should be {expected_len} characters{Colors.ENDC}")
            print(f"{Colors.WARNING}[!] Provided hash length: {len(hash_string)}{Colors.ENDC}")
    
    # Check if hash contains only hex characters
    if not all(c in '0123456789abcdefABCDEF' for c in hash_string):
        print(f"{Colors.FAIL}[-] Error: Hash contains invalid characters{Colors.ENDC}")
        return False
    
    return True


def create_sample_wordlist():
    """Create a sample wordlist for testing"""
    sample_words = [
        'password', '123456', '12345678', 'qwerty', 'abc123', 'monkey', '1234567',
        'letmein', 'trustno1', 'dragon', 'baseball', 'iloveyou', 'master', 'sunshine',
        'ashley', 'bailey', 'passw0rd', 'shadow', '123123', '654321', 'superman',
        'qazwsx', 'michael', 'football', 'password1', 'password123', 'welcome',
        'hello', 'charlie', 'donald', 'admin', 'login', 'starwars', '121212',
        'flower', 'hottie', 'loveme', 'zaq1zaq1', 'password2', 'qwerty123',
        'admin123', 'root', 'toor', 'pass', 'test', 'guest', 'master123',
        'changeme', 'mustang', 'access', 'love', 'god', 'sex', 'money',
        'freedom', 'computer', 'internet', 'killer', 'hacker', 'gateway',
        'jordan', 'jennifer', 'michelle', 'nicole', 'daniel', 'jessica',
        'joshua', 'thomas', 'andrew', 'chris', 'matt', 'alex', 'john',
        'robert', 'michael', 'william', 'david', 'richard', 'joseph',
    ]
    
    filename = 'wordlist.txt'
    with open(filename, 'w') as f:
        for word in sample_words:
            f.write(word + '\n')
    
    return filename


def main():
    """Main function"""
    print_banner()
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description='Password Cracker - Educational Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Dictionary attack
  python password_cracker.py -h 5f4dcc3b5aa765d61d8327deb882cf99 -a md5 -w wordlist.txt
  
  # Brute force attack
  python password_cracker.py -h e10adc3949ba59abbe56e057f20f883e -a md5 -b -min 1 -max 4 -c lower
  
  # With verbose output
  python password_cracker.py -h <hash> -a md5 -w wordlist.txt -v

Supported algorithms: md5, sha1, sha256, sha512, ntlm
Character sets: lowercase (l), uppercase (u), letters (a), digits (d), 
                alphanumeric (alphanum), special (s), all
        """
    )
    
    parser.add_argument('--hash',
                       dest='target_hash',
                       required=True,
                       help='Target hash to crack')
    
    parser.add_argument('-a', '--algorithm',
                       dest='algorithm',
                       required=True,
                       choices=['md5', 'sha1', 'sha256', 'sha512', 'ntlm'],
                       help='Hash algorithm (md5, sha1, sha256, sha512, ntlm)')
    
    parser.add_argument('-w', '--wordlist',
                       dest='wordlist',
                       help='Path to wordlist file (for dictionary attack)')
    
    parser.add_argument('-b', '--bruteforce', '--bf',
                       dest='bruteforce',
                       action='store_true',
                       help='Enable brute force attack')
    
    parser.add_argument('-min', '--min-length',
                       dest='min_length',
                       type=int,
                       default=1,
                       help='Minimum password length for brute force (default: 1)')
    
    parser.add_argument('-max', '--max-length',
                       dest='max_length',
                       type=int,
                       default=8,
                       help='Maximum password length for brute force (default: 8)')
    
    parser.add_argument('-c', '--charset',
                       dest='charset',
                       default='lower',
                       help='Character set for brute force: lowercase, uppercase, letters, digits, alphanumeric, special, all (default: lowercase)')
    
    parser.add_argument('-t', '--threads',
                       dest='threads',
                       type=int,
                       default=4,
                       help='Number of threads (default: 4)')
    
    parser.add_argument('-v', '--verbose',
                       dest='verbose',
                       action='store_true',
                       help='Verbose output')
    
    parser.add_argument('--create-wordlist',
                       dest='create_wordlist',
                       action='store_true',
                       help='Create a sample wordlist file')
    
    args = parser.parse_args()
    
    # Create sample wordlist if requested
    if args.create_wordlist:
        filename = create_sample_wordlist()
        print(f"{Colors.GREEN}[+] Created sample wordlist: {filename}{Colors.ENDC}")
        return
    
    # Validate hash
    if not validate_hash(args.target_hash, args.algorithm):
        print(f"\n{Colors.FAIL}[!] Hash validation failed{Colors.ENDC}")
        sys.exit(1)
    
    # Determine attack mode
    if args.wordlist and not args.bruteforce:
        # Dictionary attack
        result = dictionary_attack(
            args.target_hash,
            args.algorithm,
            args.wordlist,
            args.threads,
            args.verbose
        )
    elif args.bruteforce and not args.wordlist:
        # Brute force attack
        charset = get_charset(args.charset)
        
        # Validate length
        if args.min_length < 1:
            print(f"{Colors.FAIL}[-] Error: Minimum length must be at least 1{Colors.ENDC}")
            sys.exit(1)
        
        if args.max_length > 15:
            print(f"{Colors.WARNING}[!] Warning: Maximum length > 15 may take very long{Colors.ENDC}")
        
        if args.min_length > args.max_length:
            print(f"{Colors.FAIL}[-] Error: Minimum length must be less than or equal to maximum length{Colors.ENDC}")
            sys.exit(1)
        
        result = bruteforce_attack(
            args.target_hash,
            args.algorithm,
            charset,
            args.min_length,
            args.max_length,
            args.threads,
            args.verbose
        )
    elif args.wordlist and args.bruteforce:
        print(f"{Colors.FAIL}[-] Error: Please choose either dictionary or brute force attack, not both{Colors.ENDC}")
        sys.exit(1)
    else:
        # No attack mode specified
        print(f"{Colors.FAIL}[-] Error: Please specify either -w (wordlist) or -b (bruteforce){Colors.ENDC}")
        sys.exit(1)
    
    if result:
        print(f"\n{Colors.GREEN}{'=' * 50}{Colors.ENDC}")
        print(f"{Colors.GREEN}[SUCCESS] Password cracked: {result}{Colors.ENDC}")
        print(f"{Colors.GREEN}{'=' * 50}{Colors.ENDC}")
    else:
        print(f"\n{Colors.FAIL}{'=' * 50}{Colors.ENDC}")
        print(f"{Colors.FAIL}[FAILED] Could not crack the password{Colors.ENDC}")
        print(f"{Colors.FAIL}{'=' * 50}{Colors.ENDC}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}[!] Interrupted by user{Colors.ENDC}")
        stop_flag.set()
        sys.exit(0)
