import rsa

public_key, private_key = rsa.newkeys(2028)

with open("publicKey", "wb") as i:
    i.write(public_key.save_pkcs1())

with open("privatekey", "wb") as j:
    j.write(private_key.save_pkcs1())
