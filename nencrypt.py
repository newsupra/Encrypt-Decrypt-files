from cryptography.fernet import Fernet

key = b'YOUR KEY'
cipher = Fernet(key)

e_file = input("What is the name of your file: ")
encrypt_decrypt = input("Do you want to encrypt or decrypt? (E/D): ").upper()

with open(e_file, 'rb') as ef:
    data = ef.read()

if encrypt_decrypt == "E":
    edata = cipher.encrypt(data)
    
    with open(e_file + ".encrypted", 'wb') as ef:
        ef.write(edata)
    print(f"File encrypted as {e_file}.encrypted")

elif encrypt_decrypt == "D":
    ddata = cipher.decrypt(data)
    with open(e_file + ".decrypted", 'wb') as df:
        df.write(ddata)
    print(f"File decrypted as {e_file}.decrypted")
        
else:
    print("Please input a valid response (E or D)")