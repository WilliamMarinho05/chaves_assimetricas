import rsa

with open("privatekey", "rb") as i:
    private_key = rsa.PrivateKey.load_pkcs1(i.read())

nome_arq = "textoClaro.txt"
with open(nome_arq, "rb") as arq:
    textoCifrado = arq.read()

conteudoDec = rsa.decrypt(textoCifrado, private_key)

with open(nome_arq, "wb") as arq:
    arq.write(conteudoDec)