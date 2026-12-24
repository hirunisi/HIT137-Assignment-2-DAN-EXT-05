# HIT137 - Assignment 2
# Question 1: Text Encryption and Decryption
# Nguyen Thi Hong - S407686
# Dewa Putu Ferdi Yoga Pratama - S407781
# Group: DAN/EXT 05
#
# Contributions: every function in this file was planned, written and
# tested jointly by both group members.


import os


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Shift one character according to the encryption rules.
# Assumption: a character always wraps around inside its own group.
# For example a letter in 'a'-'n' stays inside 'a'-'n'. This keeps every
# rule a one-to-one mapping, so decryption can always recover the
# original character and the verification never fails.
def shift_character(char, shift1, shift2, decrypt=False):

    if 'a' <= char <= 'n':
        base = 'a'
        size = 14
        shift = shift1 * shift2

    elif 'o' <= char <= 'z':
        base = 'o'
        size = 12
        shift = -(shift1 + shift2)

    elif 'A' <= char <= 'M':
        base = 'A'
        size = 13
        shift = -shift1

    elif 'N' <= char <= 'Z':
        base = 'N'
        size = 13
        shift = shift2 ** 2

    elif '0' <= char <= '9':
        base = '0'
        size = 10
        shift = shift1 - shift2

    else:
        return char

    if decrypt:
        shift = -shift

    return chr(ord(base) +
               (ord(char) - ord(base) + shift) % size)


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Encrypt the original text file
def encrypt_file(shift1: int, shift2: int,
                 input_path: str, output_path: str) -> None:

    with open(input_path, 'r', encoding='utf-8',
              newline='') as source:
        text = source.read()

    encrypted = ''

    for char in text:
        encrypted += shift_character(char, shift1, shift2)

    with open(output_path, 'w', encoding='utf-8',
              newline='') as target:
        target.write(encrypted)


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Decrypt the encrypted text file
def decrypt_file(shift1: int, shift2: int,
                 input_path: str, output_path: str) -> None:

    with open(input_path, 'r', encoding='utf-8',
              newline='') as source:
        text = source.read()

    decrypted = ''

    for char in text:
        decrypted += shift_character(char, shift1, shift2, True)

    with open(output_path, 'w', encoding='utf-8',
              newline='') as target:
        target.write(decrypted)


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Verify the original and decrypted files
def verify_files(original_path: str, decrypted_path: str) -> bool:

    with open(original_path, 'rb') as original:
        original_text = original.read()

    with open(decrypted_path, 'rb') as decrypted:
        decrypted_text = decrypted.read()

    matches = original_text == decrypted_text

    if matches:
        print("Verification successful.")
        print("The original and decrypted files are identical.")
    else:
        print("Verification failed.")
        print("The original and decrypted files are different.")

    return matches


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Get a valid non-negative integer from the user
def get_shift(name: str) -> int:

    while True:
        try:
            value = int(input(f"Enter {name}: "))

            if value >= 0:
                return value

        except ValueError:
            pass

        print("Please enter a non-negative integer.")


# Written by: Nguyen Thi Hong & Dewa Putu Ferdi Yoga Pratama
# Main program
def main():

    print("Text Encryption and Decryption Program")

    # Define file paths
    original_path = "raw_text.txt"
    encrypted_path = "encrypted_text.txt"
    decrypted_path = "decrypted_text.txt"

    # Stop early if the input file is missing
    if not os.path.isfile(original_path):
        print(f"Error: '{original_path}' was not found.")
        print("Place the file in the same folder as this program.")
        return

    # Get shift values from the user
    shift1 = get_shift("shift1")
    shift2 = get_shift("shift2")

    # Encrypt the original file
    encrypt_file(shift1, shift2, original_path, encrypted_path)
    print("Encryption completed.")

    # Decrypt the encrypted file
    decrypt_file(shift1, shift2, encrypted_path, decrypted_path)
    print("Decryption completed.")

    # Verify the decrypted file
    verify_files(original_path, decrypted_path)


if __name__ == "__main__":
    main()
