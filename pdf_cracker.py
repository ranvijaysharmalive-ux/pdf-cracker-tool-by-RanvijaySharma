import argparse
import itertools
import string
from concurrent.futures import ThreadPoolExecutor, as_completed
import pikepdf
from tqdm import tqdm

def generate_passwords(charset, max_length):
    for length in range(1, max_length + 1):
        for combo in itertools.product(charset, repeat=length):
            yield ''.join(combo)

def load_passwords(wordlist_file):
    with open(wordlist_file, "r") as f:
        for line in f:
            yield line.strip()

def try_password(pdf_file, password):
    try:
        with pikepdf.open(pdf_file, password=password):
            return password
    except pikepdf._core.PasswordError:
        return None

def decrypt_pdf(pdf_file, passwords, max_workers=4):
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(try_password, pdf_file, pwd): pwd for pwd in passwords}
        for future in tqdm(as_completed(futures), total=len(futures), desc="Cracking", unit="attempt"):
            result = future.result()
            if result:
                print(f"[+] Password found: {result}")
                return result
    print("[-] Password not found.")
    return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PDF Cracker Tool")
    parser.add_argument("pdf_file", help="Path to the password-protected PDF")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--wordlist", help="Path to wordlist file")
    group.add_argument("--generate", action="store_true", help="Generate passwords")
    parser.add_argument("--charset", default=string.ascii_lowercase, help="Character set for generated passwords")
    parser.add_argument("--max-length", type=int, default=3, help="Max password length (only for --generate)")
    parser.add_argument("--threads", type=int, default=4, help="Number of threads to use")
    
    args = parser.parse_args()

    if args.wordlist:
        passwords = list(load_passwords(args.wordlist))
    elif args.generate:
        passwords = list(generate_passwords(args.charset, args.max_length))

    decrypt_pdf(args.pdf_file, passwords, max_workers=args.threads)
