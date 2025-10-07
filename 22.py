#!/bin/python3

import itertools
from mnemonic import Mnemonic
from eth_account import Account
from bip32 import BIP32

# Function to read bip39 wordlist
def load_wordlist(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file.readlines()]

# Function to validate a mnemonic
def is_valid_mnemonic(mnemonic):
    mnemo = Mnemonic("english")
    return mnemo.check(mnemonic)

# Function to derive Ethereum address from a mnemonic
def derive_eth_address(mnemonic):
    mnemo = Mnemonic("english")
    seed = mnemo.to_seed(mnemonic)  # Convert mnemonic to seed

    # Derive the key using BIP32 derivation path: 44'/60'/0'/0/0 (Ethereum path)
    bip32 = BIP32.from_seed(seed)
    bip32_key = bip32.get_privkey_from_path("m/44'/60'/0'/0/0")

    # Get the Ethereum address (public key converted to address)
    account = Account.privateKeyToAccount(bip32_key)
    return account.address

def main():
    # Load BIP39 wordlist
    wordlist = load_wordlist("bip39_words.txt")  # Ensure you have the BIP39 wordlist file
    print("BIP39 wordlist loaded.")
    
    # Take input (22 words)
    input_words = input("Enter the first 22 words of the mnemonic: ").split()

    if len(input_words) != 22:
        print("Invalid input! You must enter exactly 22 words.")
        return

    print(f"Input words: {input_words}")

    # Generate all possible combinations for the 23rd and 24th words
    combinations = itertools.product(wordlist, repeat=2)
    
    # Test each combination and store the valid mnemonics
    valid_mnemonics = []
    counter = 0
    valid_counter = 0
    for word23, word24 in combinations:
        counter += 1
        mnemonic = " ".join(input_words + [word23, word24])
        if is_valid_mnemonic(mnemonic):
            valid_mnemonics.append(mnemonic)
            valid_counter += 1
        
        # Print the counter for every 10000 tests (for tracking progress)
        if counter % 10000 == 0:
            print(f"Tested {counter} combinations so far, found {valid_counter} valid mnemonics...")

    # Write valid mnemonics and addresses to a file
    with open("valid_mnemonics_and_addresses.txt", "w") as file:
        if valid_mnemonics:
            for valid_mnemonic in valid_mnemonics:
                address = derive_eth_address(valid_mnemonic)
                file.write(f"Mnemonic: {valid_mnemonic} -> Address: {address}\n")
            print(f"\n{valid_counter} valid mnemonics and addresses written to 'valid_mnemonics_and_addresses.txt'")
        else:
            file.write("No valid mnemonics found.\n")
            print("No valid mnemonics found.")

    print(f"\nTotal combinations tested: {counter}")
    print(f"Total valid mnemonics found: {valid_counter}")

if __name__ == "__main__":
    main()

