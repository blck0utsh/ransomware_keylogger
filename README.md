![Banner Dark Tech](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExb20xbnM1bmMxZHEwYWo2NnRzOWJyOWV6ZGp2eWRpYWdyb3Y1aWVoNyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/mKAc6ZZqeE4Ao/giphy.gif)

# 💀 Offensive Python Lab

<p align="center">
  <img src="https://img.shields.io/badge/SECURITY-OFFENSIVE-red?style=for-the-badge&logo=kali-linux&logoColor=white" alt="Security">
  <img src="https://img.shields.io/badge/STATUS-OPERATIONAL-green?style=for-the-badge" alt="Status">
  <img src="https://img.shields.io/badge/PYTHON-3.12-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
</p>

> **"In the shadows of the code, only the optimized survive."**

---

## ⚡ OVERVIEW
O **BLCK_ARSENAL** é uma suíte de ferramentas desenvolvida para o desafio de Cibersegurança da Riachuelo. Este repositório demonstra a implementação técnica de vetores de ataque modernos, focando em criptografia assimétrica e interceptação de periféricos.

---

## 🛠️ THE CORE MODULES

### 1. 🔐 MODULE: RANSOM_ENC (The Lock)
Simulação de sequestro de dados utilizando o padrão **AES-128**.
* **Encrypter:** Varre diretórios recursivamente, transformando arquivos em blobs criptográficos.
* **Decrypter:** O único método de reversão via chave simétrica gerada em runtime.
* **Tech Stack:** `cryptography.fernet`.

### 2. 🕵️ MODULE: BLCK_SPY (The Ghost)
Keylogger furtivo projetado para persistência e monitoramento.
* **Interceptação:** Captura `KeyEvents` em baixo nível.
* **Furtividade:** Escrita em log oculto (`.sys_log.txt`) para evitar detecção imediata.
* **Tech Stack:** `pynput.keyboard`.

---

## 🚀 DEPLOYMENT (INSTRUCTIONS)

### 📥 Clone & Environment
```bash
# Clone the arsenal
git clone [https://github.com/blck0utsh/ransomware_keylogger.git](https://github.com/blck0utsh/ransomware_keylogger.git)
cd ransomware_keylogger

# Build the fortress (Virtual Env)
python3 -m venv venv
source venv/bin/activate

# Install ammunition
pip install -r requirements.txt
