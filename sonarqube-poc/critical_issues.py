"""
critical_issues.py
Nivel: BLOCKER / CRITICAL
Problemas: inyección SQL, credenciales hardcodeadas, inyección de comandos,
           deserialización insegura, uso de algoritmos criptográficos débiles.
"""

import sqlite3
import subprocess
import pickle
import hashlib
import os

# -------------------------------------------------------------------
# S2068 - Hardcoded credentials (BLOCKER)
# -------------------------------------------------------------------
DB_PASSWORD = "Admin1234!"
API_SECRET_KEY = "sk-abc123supersecrettoken"
AWS_SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def get_db_connection():
    # Contraseña embebida directamente en la cadena de conexión (BLOCKER)
    conn = sqlite3.connect("mydb.db")
    conn.execute(f"ATTACH DATABASE 'other.db' KEY 'Admin1234!'")
    return conn


# -------------------------------------------------------------------
# S3649 - SQL Injection (BLOCKER)
# -------------------------------------------------------------------
def get_user(username: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Concatenación directa de input del usuario en la query
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()


def get_orders(user_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Uso de f-string con input sin sanitizar (igualmente vulnerable)
    cursor.execute(f"SELECT * FROM orders WHERE user_id = {user_id}")
    return cursor.fetchall()


# -------------------------------------------------------------------
# S4721 - OS Command Injection (BLOCKER)
# -------------------------------------------------------------------
def ping_host(host: str):
    # Input del usuario pasado directamente a shell=True
    result = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True)
    return result.stdout


def list_files(directory: str):
    # Otra variante de command injection
    os.system("ls " + directory)


# -------------------------------------------------------------------
# S5135 - Deserialización insegura (BLOCKER)
# -------------------------------------------------------------------
def load_user_session(session_data: bytes):
    # pickle.loads con datos no confiables permite ejecución de código arbitrario
    user = pickle.loads(session_data)
    return user


# -------------------------------------------------------------------
# S4790 / S4426 - Algoritmos criptográficos débiles (CRITICAL)
# -------------------------------------------------------------------
def hash_password(password: str) -> str:
    # MD5 está roto para propósitos criptográficos
    return hashlib.md5(password.encode()).hexdigest()


def hash_password_v2(password: str) -> str:
    # SHA1 también se considera inseguro para contraseñas
    return hashlib.sha1(password.encode()).hexdigest()
