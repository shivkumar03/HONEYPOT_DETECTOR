# 🛡️ Python Honeypot Intrusion Detection System

A **cybersecurity honeypot system** built with **Python (Socket Programming)** and **Flask**.  
It simulates vulnerable network services to attract, detect, and log malicious traffic in real time.

The project helps analyze attacker behavior, capture brute-force attempts, and demonstrate practical skills in **network security and threat monitoring**.

---

## 📂 Project Structure

- **server/** → Core honeypot engine, detection logic, and Flask monitoring API  
- **honeypot.py** → Multi-port fake service listener  
- **logger.py** → Attack logging system  
- **detector.py** → Brute-force keyword detection  
- **app.py** → Flask API for monitoring captured attacks  
- **attacks.json** → Stored attack logs  

---

## 🚀 Features

- Multi-port honeypot simulation  
- Real-time attacker IP logging  
- Brute-force attempt detection  
- JSON-based attack storage  
- Flask monitoring API  
- Lightweight and modular design  
- Safe for cybersecurity lab environments  

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask  
- **Networking:** Socket Programming, Threading  
- **Languages:** Python  
- **Security Domain:** Threat Intelligence, Intrusion Detection  

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/python-honeypot-detector.git
cd python-honeypot-detector/server
