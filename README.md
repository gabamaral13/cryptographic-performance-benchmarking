# Cryptographic Performance Benchmarking

## 📌 Overview
This project provides a technical environment to analyze and compare the performance of the most widely used cryptographic algorithms in the industry. By measuring the total execution time (Key Generation + Encryption), it demonstrates the computational trade-offs between symmetric and asymmetric cryptography.

## 🚀 Key Features

* **Asymmetric Testing (RSA & ECC):** Benchmark RSA with key sizes ranging from 1024 to 8192 bits and Elliptic Curve Cryptography (ECC) using the SECP256R1 curve.
* **Symmetric Testing (AES, DES, 3DES):** Comparison of modern standards like AES (128/256 bits) against legacy algorithms like DES and TripleDES.
* **Performance Metrics:** Real-time measurement in milliseconds (ms) using high-precision timers (`time.perf_counter`).
* **Security Best Practices:** Implementation uses the `cryptography.hazmat` layer, following modern industrial standards for padding (OAEP for RSA, PKCS7 for symmetric) and modes (GCM, CBC).

## 🧪 Algorithms Analyzed

| Category | Algorithms |
| :--- | :--- |
| **Asymmetric** | RSA (1024, 2048, 4096, 8192 bits), ECC (256 bits) |
| **Symmetric** | AES (128, 256 bits), DES (56 bits), 3DES (112, 168 bits) |

## 🛠️ Technologies
* **Language:** Python 3.x
* **Core Library:** `pyca/cryptography`
* **Concepts:** Key Exchange (ECDH), Asymmetric Encryption, Symmetric Block Ciphers, Initialization Vectors (IV).

## ⚙️ How to Run

1. Clone this repository:
```bash
git clone https://github.com/gabamaral13/cryptographic-performance-benchmarking.git
```

2. Install the required security library:
```bash
pip install cryptography
```

3. Run the benchmarking tool:
```bash
python crypto_bench.py
```

## 📈 Expected Results
When running the tests, you will notice that:
1. **RSA** is significantly slower than symmetric algorithms, especially as the key size increases.
2. **ECC** provides security equivalent to RSA but with much faster performance and smaller key sizes.
3. **AES** is the fastest and most efficient for large data encryption.
