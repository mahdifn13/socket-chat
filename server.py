import socket
from threading import Thread
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os


def receive_messages(conn, aesgcm):
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            nonce = data[:12]
            ciphertext = data[12:]
            plaintext = aesgcm.decrypt(nonce, ciphertext, None)
            print(f"\nPartner: {plaintext.decode()}")
        except Exception as e:
            print(f"\n[Error] {e}")
            break

def send_messages(conn, aesgcm):
    while True:
        try:
            msg = input("You: ")
            nonce = os.urandom(12)
            ciphertext = aesgcm.encrypt(nonce, msg.encode(), None)
            conn.send(nonce + ciphertext)
        except:
            break


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('127.0.0.1', 5555))
s.listen()
print("Waiting for client...")
conn, addr = s.accept()
print("Client connected!")


server_private_key = ec.generate_private_key(ec.SECP256R1())
server_public_key = server_private_key.public_key()

pub_bytes = server_public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
conn.send(len(pub_bytes).to_bytes(4, 'big'))
conn.send(pub_bytes)


client_pub_len = int.from_bytes(conn.recv(4), 'big')
client_pub_bytes = conn.recv(client_pub_len)
client_public_key = serialization.load_pem_public_key(client_pub_bytes)


shared_secret = server_private_key.exchange(ec.ECDH(), client_public_key) # type: ignore


derived_key = HKDF(
    algorithm=hashes.SHA256(),
    length=32,
    salt=None,
    info=b'chat encryption',
).derive(shared_secret)


aesgcm = AESGCM(derived_key)

print("\n✅ Secure channel established! You can chat now.\n")

Thread(target=receive_messages, args=(conn, aesgcm), daemon=True).start()
Thread(target=send_messages, args=(conn, aesgcm)).start()