#!/usr/bin/env python3
"""
Test script for Password Cracker
This script tests the password cracker functionality by:
1. Creating test hashes
2. Running dictionary attack
3. Verifying results
"""

import hashlib
import subprocess
import sys
import os

# Test cases: (password, algorithm)
TEST_CASES = [
    ('password', 'md5'),
    ('123456', 'md5'),
    ('admin', 'md5'),
    ('test', 'md5'),
    ('password', 'sha256'),
    ('admin', 'sha256'),
]


def create_hash(password: str, algorithm: str) -> str:
    """Create a hash of the password"""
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
        return hashlib.md4(password_bytes).hexdigest()
    else:
        raise ValueError(f"Unsupported algorithm: {algorithm}")


def test_dictionary_attack():
    """Test dictionary attack"""
    print("\n" + "=" * 60)
    print("Testing Dictionary Attack")
    print("=" * 60 + "\n")
    
    for password, algorithm in TEST_CASES:
        target_hash = create_hash(password, algorithm)
        
        print(f"\nTest: Password='{password}', Algorithm={algorithm}")
        print(f"Hash: {target_hash}")
        
        # Run password cracker
        cmd = [
            sys.executable,
            'password_cracker.py',
            '--hash', target_hash,
            '-a', algorithm,
            '-w', 'wordlist.txt',
            '-t', '2'  # Use 2 threads for faster testing
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Check output
        if f"Password cracked: {password}" in result.stdout or f"PASSWORD FOUND: {password}" in result.stdout:
            print(f"✓ SUCCESS: Found password '{password}'")
        elif "not found in wordlist" in result.stdout:
            # Check if password is in wordlist
            if password in open('wordlist.txt').read():
                print(f"✗ FAILED: Password should have been found")
            else:
                print(f"⚠ SKIPPED: Password not in wordlist")
        else:
            print(f"✗ FAILED: Unexpected result")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")


def test_bruteforce():
    """Test brute force attack"""
    print("\n" + "=" * 60)
    print("Testing Brute Force Attack")
    print("=" * 60 + "\n")
    
    # Test simple passwords with short length
    test_cases = [
        ('abc', 'md5'),
        ('123', 'md5'),
        ('a1', 'md5'),
    ]
    
    for password, algorithm in test_cases:
        target_hash = create_hash(password, algorithm)
        
        print(f"\nTest: Password='{password}', Algorithm={algorithm}")
        print(f"Hash: {target_hash}")
        
        # Run password cracker with brute force
        # Length is set to exact password length for faster testing
        cmd = [
            sys.executable,
            'password_cracker.py',
            '-hash', target_hash,
            '-alg', algorithm,
            '-b',
            '-min', str(len(password)),
            '-max', str(len(password)),
            '-c', 'lower',
            '-t', '2'
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Check output
        if f"Password cracked: {password}" in result.stdout or f"PASSWORD FOUND: {password}" in result.stdout:
            print(f"✓ SUCCESS: Found password '{password}'")
        else:
            print(f"✗ FAILED: Password not found")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")


def test_hash_validation():
    """Test hash validation"""
    print("\n" + "=" * 60)
    print("Testing Hash Validation")
    print("=" * 60 + "\n")
    
    # Valid MD5 hash
    valid_hash = '5f4dcc3b5aa765d61d8327deb882cf99'  # password
    cmd = [
        sys.executable,
        'password_cracker.py',
        '--hash', valid_hash,
        '-a', 'md5',
        '-w', 'wordlist.txt',
        '-t', '1'
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if "PASSWORD FOUND: password" in result.stdout or "Password cracked: password" in result.stdout:
        print(f"✓ SUCCESS: Hash validation works correctly")
    else:
        print(f"✗ FAILED")
        print(f"STDOUT: {result.stdout}")


def test_help():
    """Test help message"""
    print("\n" + "=" * 60)
    print("Testing Help Message")
    print("=" * 60 + "\n")
    
    cmd = [sys.executable, 'password_cracker.py', '-h']
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if 'Password Cracker' in result.stdout or 'usage:' in result.stdout:
        print(f"✓ SUCCESS: Help message displays correctly")
    else:
        print(f"✗ FAILED")
        print(f"STDOUT: {result.stdout}")


def main():
    """Main test function"""
    print("\n" + "=" * 60)
    print("Password Cracker Test Suite")
    print("=" * 60)
    
    # Run tests
    test_help()
    test_hash_validation()
    test_dictionary_attack()
    test_bruteforce()
    
    print("\n" + "=" * 60)
    print("All Tests Completed")
    print("=" * 60 + "\n")


if __name__ == '__main__':
    main()
