"""
minor_issues.py
Nivel: MINOR / INFO
Problemas: imports no usados, variables no usadas, código inalcanzable,
           comparaciones booleanas redundantes, permisos excesivos, TODOs,
           nombres que no siguen convención PEP8.
"""

import os
import sys          # S1128 - unused import
import json         # S1128 - unused import
import math         # S1128 - unused import
from datetime import datetime, timedelta    # timedelta no se usa -> S1128


# -------------------------------------------------------------------
# S100 - Nombres de funciones no siguen snake_case (MINOR)
# -------------------------------------------------------------------
def GetUserName(userId):
    return f"user_{userId}"


def ProcessData(InputData):
    return InputData


def calculateTotalPrice(unitPrice, Qty):
    return unitPrice * Qty


# -------------------------------------------------------------------
# S101 - Nombres de clase no siguen PascalCase (MINOR)
# -------------------------------------------------------------------
class user_account:
    def __init__(self, name):
        self.name = name


class orderProcessor:
    pass


class MY_SERVICE:
    pass


# -------------------------------------------------------------------
# S1125 - Comparación booleana redundante (MINOR)
# -------------------------------------------------------------------
def is_active(user):
    if user["active"] == True:      # debería ser: if user["active"]:
        return True
    if user["banned"] == False:     # debería ser: if not user["banned"]:
        return True
    return False


def can_login(user):
    # Retornar comparación booleana explícita también es redundante
    return user["verified"] == True


# -------------------------------------------------------------------
# S1763 - Código inalcanzable después de return (MINOR)
# -------------------------------------------------------------------
def get_discount(tier: str) -> float:
    if tier == "gold":
        return 0.2
        print("Gold tier discount applied")   # nunca se ejecuta

    if tier == "silver":
        return 0.1
        x = 42                                # nunca se ejecuta

    return 0.0
    return -1.0                               # nunca se ejecuta


def validate(value):
    if value is None:
        raise ValueError("value required")
        print("this never runs")              # nunca se ejecuta


# -------------------------------------------------------------------
# S1481 - Variable local declarada pero nunca utilizada (MINOR)
# -------------------------------------------------------------------
def compute_stats(values: list):
    total = sum(values)
    count = len(values)
    unused_var = "never read"          # declarada y olvidada
    another_unused = total * 2         # calculada pero nunca devuelta ni usada
    average = total / count if count else 0
    return average


def build_message(user, action):
    greeting = "Hello"                 # nunca se usa
    body = f"{user} performed {action}"
    footer = "Thanks"                  # nunca se usa
    return body


# -------------------------------------------------------------------
# S2612 - Permisos de archivo demasiado permisivos (MINOR)
# -------------------------------------------------------------------
def create_temp_file(path: str):
    with open(path, "w") as f:
        f.write("temp data")
    os.chmod(path, 0o777)             # world-writable


def create_shared_dir(path: str):
    os.makedirs(path, exist_ok=True)
    os.chmod(path, 0o777)             # world-writable


# -------------------------------------------------------------------
# S1135 - TODO / FIXME sin ticket (INFO)
# -------------------------------------------------------------------
def authenticate(token: str):
    # TODO: validar el token contra el servidor de identidad
    # FIXME: esto devuelve True siempre, hay que implementar la lógica real
    # HACK: solución temporal hasta el sprint 5
    return True


def send_email(to: str, subject: str, body: str):
    # TODO: integrar con SendGrid
    # FIXME: los adjuntos no funcionan aún
    print(f"Fake email to {to}: {subject}")
