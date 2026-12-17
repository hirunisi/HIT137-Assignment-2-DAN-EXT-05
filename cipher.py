# HIT137 - Assignment 2
# Question 1: Text Encryption and Decryption
# Nguyen Thi Hong - S407686
# Dewa Putu Ferdi Yoga Pratama - 407781
# Group: DAN/EXT 05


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


# Main program
def main():

    print("Text Encryption and Decryption Program")

    # Get shift values from the user
    shift1 = get_shift("shift1")
    shift2 = get_shift("shift2")

    # Define file paths
    original_path = "raw_text.txt"
    encrypted_path = "encrypted_text.txt"
    decrypted_path = "decrypted_text.txt"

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



