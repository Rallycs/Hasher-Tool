# Hasher by Rallycs

import hashlib

def main():
    print("User needs to input string, select hashing algorithm, and what output type for readability")
    print("-----------------------------------------------------------------------------------------")

    data_hash = input("What string would you like to encode? ").strip()
    hash_type = input("What hashing algorithm do you want to use? (SHA-256/SHA-3/MD5): ").strip().lower()
    num_digest = input("What numbering system do you want it encoded to? (Hex/Byte): ").strip().capitalize()
    
    # Select hashing algorithm
    if hash_type == 'sha-256':
        hash_obj = str_to_sha256(data_hash)
    elif hash_type == 'sha-3':
        hash_obj = str_to_sha_3(data_hash)
    elif hash_type == 'md5':
        hash_obj = str_to_md5(data_hash)
    else:
        print("Invalid hash type.")
        return
    
    # Get digest output
    digest = to_digest(hash_obj, num_digest, hash_type)

    # Ask about file output
    out_file = input("Would you like to write this to a file? (Yes/No): ").strip().lower()
    if out_file == 'yes':
        name_file = input("What file would like to write to? ").strip()
        write_hash_to_file(name_file, data_hash, hash_type, num_digest, digest)


# --- Hashing Functions ---

def str_to_sha256(data_hash):
    sha256_hash = hashlib.sha256()
    sha256_hash.update(data_hash.encode('utf-8'))
    return sha256_hash

def str_to_sha_3(data_hash):
    sha_3 = hashlib.sha3_256()
    sha_3.update(data_hash.encode('utf-8'))
    return sha_3

def str_to_md5(data_hash):
    md5 = hashlib.md5()
    md5.update(data_hash.encode('utf-8'))
    return md5


# --- Digest Output ---

def to_digest(hash_obj, num_digest, hash_type):
    if num_digest == 'Hex':
        digest = hash_obj.hexdigest()
    elif num_digest == 'Byte':
        digest = hash_obj.digest()
    else:
        print("Invalid numbering system.")
        return None

    print(f"{hash_type.upper()} {num_digest} Digest: {digest}")
    return digest


# --- File Writing Function ---

def write_hash_to_file(filename, input_text, hash_type, num_digest, digest):
    try:
        with open(filename, 'w') as file:
            file.write(f"Input: {input_text}\n")
            file.write(f"Hash Type: {hash_type.upper()}\n")
            file.write(f"Output Type: {num_digest}\n")
            file.write(f"Digest: {digest}\n")
        print(f"Output written to {filename}")
    except Exception as e:
        print(f"Error writing to file: {e}")


if __name__ == "__main__":
    main()
