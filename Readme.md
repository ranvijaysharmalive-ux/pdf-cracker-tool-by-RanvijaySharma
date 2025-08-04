# PDF Cracker Tool

This tool attempts to crack a password-protected PDF using either a provided wordlist or brute-force generated passwords.

## Features

- Supports wordlist-based and generated password cracking
- Uses multithreading to speed up brute-force attempts
- Shows progress using `tqdm`
- Handles incorrect password errors safely

## Requirements

- Python 3.7+
- Install dependencies with:

## COMMAND

- python pdf_cracker.py protected.pdf --wordlist wordlist.txt
- python pdf_cracker.py protected.pdf --generate --charset abcdets123 --max-length 4