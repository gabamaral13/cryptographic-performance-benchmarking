import time
import os
import warnings
from cryptography.utils import CryptographyDeprecationWarning
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding as asym_padding
from cryptography.hazmat.primitives import hashes, padding as sym_padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Importa o 3DES do módulo "obsoleto" (decrepit) exigido pelas versões recentes da biblioteca
try:
    from cryptography.hazmat.decrepit.ciphers.algorithms import TripleDES
except ImportError:
    from cryptography.hazmat.primitives.ciphers.algorithms import TripleDES

# Ignora os avisos de depreciação do DES/3DES para limpar a saída do terminal
warnings.filterwarnings("ignore", category=CryptographyDeprecationWarning)

TEXTO_CLARO = b"RSA eh um algoritmo que leva o nome de 3 professores do MIT: Rivest, Shamir e Adleman"

# ==========================================
# FUNÇÕES DE CRIPTOGRAFIA
# ==========================================

def run_rsa(tamanho_chave):
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=tamanho_chave)
    public_key = private_key.public_key()
    
    # SHA-1 para caber o texto na chave 1024
    ciphertext = public_key.encrypt(
        TEXTO_CLARO,
        asym_padding.OAEP(
            mgf=asym_padding.MGF1(algorithm=hashes.SHA1()),
            algorithm=hashes.SHA1(),
            label=None
        )
    )
    return ciphertext

def run_ecc_256():
    alice_private = ec.generate_private_key(ec.SECP256R1())
    bob_private = ec.generate_private_key(ec.SECP256R1())
    
    alice_shared = alice_private.exchange(ec.ECDH(), bob_private.public_key())
    key = HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=b'ecdh').derive(alice_shared)
    
    iv = os.urandom(12)
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(TEXTO_CLARO) + encryptor.finalize()
    return ciphertext

def run_symmetric(modo_algoritmo, tamanho_chave_bytes):
    # 1. Geração de Chave Inicial
    key = os.urandom(tamanho_chave_bytes)
    
    # 2. Configuração Específica por Algoritmo
    if modo_algoritmo == 'AES':
        algo = algorithms.AES(key)
        tamanho_bloco = 16
    elif modo_algoritmo == 'DES':
        # Truque Matemático: 3DES com a mesma chave 3x é igual ao DES simples.
        algo = TripleDES(key * 3)
        tamanho_bloco = 8
    elif modo_algoritmo == '3DES':
        # Chaves de 112 bits (16 bytes) no 3DES moderno exigem 24 bytes no total.
        # Padrão criptográfico: replicar os primeiros 8 bytes no final.
        if tamanho_chave_bytes == 16:
            key = key + key[:8]
        algo = TripleDES(key)
        tamanho_bloco = 8

    iv = os.urandom(tamanho_bloco)
    
    # 3. Padding e Cifragem
    padder = sym_padding.PKCS7(tamanho_bloco * 8).padder()
    padded_data = padder.update(TEXTO_CLARO) + padder.finalize()
    
    cipher = Cipher(algo, modes.CBC(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return ciphertext

# ==========================================
# MENU INTERATIVO 
# ==========================================

def main():
    while True:
        print("\n" + "="*50)
        print(" ANALISADOR DE DESEMPENHO CRIPTOGRÁFICO")
        print("="*50)
        print("1. RSA - 1024 bits")
        print("2. RSA - 2048 bits")
        print("3. RSA - 4096 bits")
        print("4. RSA - 8192 bits (Aviso: Vai demorar!)")
        print("5. ECC - 256 bits (com AES)")
        print("6. AES - 128 bits")
        print("7. AES - 256 bits")
        print("8. DES - 56 bits")
        print("9. 3DES - 112 bits")
        print("10. 3DES - 168 bits")
        print("0. Sair")
        print("="*50)
        
        opcao = input("Escolha um algoritmo para testar: ")
        
        if opcao == '0':
            print("Encerrando experimento...")
            break
            
        inicio_timer = time.perf_counter()
        
        try:
            if opcao == '1': run_rsa(1024)
            elif opcao == '2': run_rsa(2048)
            elif opcao == '3': run_rsa(4096)
            elif opcao == '4': run_rsa(8192)
            elif opcao == '5': run_ecc_256()
            elif opcao == '6': run_symmetric('AES', 16)
            elif opcao == '7': run_symmetric('AES', 32)
            elif opcao == '8': run_symmetric('DES', 8)
            elif opcao == '9': run_symmetric('3DES', 16)
            elif opcao == '10': run_symmetric('3DES', 24)
            else:
                print("Opção inválida!")
                continue
                
            fim_timer = time.perf_counter()
            tempo_execucao_ms = (fim_timer - inicio_timer) * 1000
            
            print(f"\n[SUCESSO] Operação concluída.")
            print(f"Tempo total de execução (Geração de Chave + Cifragem): {tempo_execucao_ms:.4f} ms")
            
        except Exception as e:
            print(f"\n[ERRO] Ocorreu um problema: {e}")

if __name__ == "__main__":
    main()