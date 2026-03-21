<h1 align="center"> TERRA-SYNC | Integrated Geospatial System </h1>
<p align="center">
  <b>Modular System for Geospatial Asset Management and Security</b><br>
  <i>(Security & Data Core: TERRA-VAULT)</i>
</p>

```text
██████ ██████ █████▄  █████▄  ▄████▄     ▄█████ ██  ██ ███  ██ ▄█████ 
  ██   ██▄▄   ██▄▄██▄ ██▄▄██▄ ██▄▄██ ▄▄▄ ▀▀▀▄▄▄  ▀██▀  ██ ▀▄██ ██     
  ██   ██▄▄▄▄ ██   ██ ██   ██ ██  ██     █████▀   ██   ██   ██ ▀█████ 
```

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.14%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Security](https://img.shields.io/badge/security-Argon2%20%2B%20Fernet-red.svg)](https://github.com/yourusername/GSIS-CLI)
[![SQLite](https://img.shields.io/badge/database-SQLite-blue.svg)](https://www.sqlite.org/)
[![CLI](https://img.shields.io/badge/Interface-CLI-lightgrey)](https://en.wikipedia.org/wiki/Command-line_interface)

</div>

> **Project Overview:**  
> A Modular System for Geospatial Asset Management based on the MVC architecture, featuring referential integrity through SQL Triggers, encrypted user action auditing, and automated raster metadata extraction.

---

## 🌎 About the System

Terra-Sync is primarily divided into two large, integrated systems:

### 1. IRON-LOG (Security & Audit Layer)
Responsible for protecting, restricting, and auditing all critical operations:
- **Strong Authentication:** User registration using Hash + Salt via `argon2`, preventing plain-text password attacks.
- **Anti Brute-Force Defense:** Automated temporary lockout system triggered upon detecting 3 consecutive failed login attempts.
- **Encrypted Auditing (Decorators):** A cross-cutting decorator (`@auditar`) intercepts critical requests and stores forensic logs. Every saved line is **symmetrically encrypted (Fernet)** using keys provided in the `.env` file.
- **Forensic Analysis:** Real-time system decryption enabling administrators to audit user activities through a rich CLI dashboard panel.

### 2. TERRA-SYNC Core (Business & Remote Sensing Layer)
The main driver behind the map/raster data infrastructure:
- **Advanced SQL Management:** Schema enforcing referential integrity, protected by SQLite Triggers (`BEFORE UPDATE`) that act as a native system for versioning and retroactively backing up the model.
- **Immediate Rollbacks:** Robust capability for dataset recovery (Data Time Travel) by querying the history tables.
- **TIF Metadata Extraction:** Physical and software cross-validation on ingested images before approving their publication into the Data Catalog.

---

## 🎭 System Roles (RBAC)

1. **ADMIN (Superuser):**
   - Extended Dashboard panel (`dashboard_admin.py`).
   - Management and creation of other local system users.
   - Full access to decrypted forensic system records.
   - Exclusive privileges to execute **Edits** and **Rollbacks** on the system's Datasets.
2. **USER (Standard Operator):**
   - Operative Panel (`dashboard_user.py`).
   - Free read access to the official catalog.
   - Capability to ingest and register new images into the vault.
   - Management of their own user profile account.

---

## 🛠️ Built With

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Cryptography](https://img.shields.io/badge/Cryptography-FF1515?style=for-the-badge&logo=LetsEncrypt&logoColor=white)

- **Core Libraries:** `rich` (Advanced CLI UI), `cryptography` (Encryption), `argon2-cffi` (Modern Hashing), `python-dotenv` (Secure Environment Management).
- **Controllers & Logic Base:** `functools`, `pathlib`, `logging`, `re`.

---

## 🚀 Installation & Usage

### 1. Clone and Prepare Dependencies

```bash
# Clone the source code (if applicable)
# cd Terra-Vault

# Set up a virtual environment
python -m venv venv
# Activate the environment (Windows)
venv\Scripts\activate 
# Activate the environment (Linux/macOS)
source venv/bin/activate

# Install strictly necessary dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables (`.env`)

Create a local `.env` file based on `.env.example` at the root of your project and include the vital keys:

```env
MASTER_KEY_LOGS=YourBase64FernetKey==
DB_PATH=database/terra_vault.db
LOGS_DIR=logs/
BASE_SAT=raw_data/
```

### 3. Run the System

```bash
# Launch the CLI interface core
python src/main.py
```

Once running, you will be presented with the main Banner and the authentication menu allowing you to sign in as either an `Admin` or a `User`.
