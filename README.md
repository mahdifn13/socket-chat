# 📡 Secure ECDH Encrypted Chat

A simple but fully **end-to-end encrypted** chat system using:

- Elliptic Curve Diffie-Hellman (ECDH)
- HKDF (Key Derivation Function)
- AES-256-GCM (Authenticated Encryption)
- Python sockets + threading

The project includes two components: **Client** and **Server**, both establishing a secure channel and exchanging encrypted messages.

---

## 🔐 Features

- Secure key exchange via **ECDH (SECP256R1)**
- Key derivation using **HKDF-SHA256**
- Message encryption via **AES-256-GCM**
- Authenticated encryption (integrity + confidentiality)
- Real-time communication with multi-threading
- Clean and extensible design

---

## 📁 Project Structure

├── client.py
├── server.py
└── README.md


---

## ⚙️ Requirements

Python 3.8+  
Install dependencies:

```bash
pip install cryptography
```


🚀 Usage
1. Run the Server

Start the server first:
```bash
python server.py
```

Expected output:

Waiting for client...
Client connected!
✅ Secure channel established! You can chat now.

2. Run the Client

Open another terminal:
```bash
python client.py
```

Output:

Connected to server!
✅ Secure channel established! You can chat now.


Now both sides can securely chat.