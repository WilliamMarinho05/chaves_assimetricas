import rsa

with open("publickey", "rb") as i:
    public_key = rsa.PublicKey.load_pkcs1(i.read())

arquivo = "textoClaro.txt"
with open(arquivo, "rb") as arq:
    conteudo_textoClaro = arq.read()

conteudo_textoCifrado = rsa.encrypt(conteudo_textoClaro, public_key)

with open(arquivo, "wb") as arquivo:
    arquivo.write(conteudo_textoCifrado)