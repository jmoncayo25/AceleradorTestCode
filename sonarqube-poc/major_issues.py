"""
major_issues.py
Nivel: MAJOR
Problemas: complejidad cognitiva excesiva, resource leaks, código duplicado,
           manejo incorrecto de excepciones, variables no utilizadas.
"""

import requests
import os


# -------------------------------------------------------------------
# S3776 - Cognitive Complexity demasiado alta (MAJOR)
# Sonar lanza issue cuando supera 15; esta función llega ~25
# -------------------------------------------------------------------
def process_order(order, user, inventory, config):
    if order:
        if order.get("status") == "pending":
            if user:
                if user.get("active"):
                    if user.get("verified"):
                        for item in order.get("items", []):
                            if item:
                                if item.get("qty") > 0:
                                    if inventory.get(item["id"]):
                                        stock = inventory[item["id"]]["stock"]
                                        if stock >= item["qty"]:
                                            if config.get("allow_partial"):
                                                if item["qty"] > 10:
                                                    item["discount"] = 0.1
                                                else:
                                                    item["discount"] = 0
                                            else:
                                                item["discount"] = 0
                                        else:
                                            return {"error": "out_of_stock"}
                                    else:
                                        return {"error": "item_not_found"}
                    else:
                        return {"error": "user_not_verified"}
                else:
                    return {"error": "user_inactive"}
            else:
                return {"error": "no_user"}
        else:
            return {"error": "invalid_status"}
    else:
        return {"error": "no_order"}
    return {"success": True}


# -------------------------------------------------------------------
# S2095 - Resource Leak: el archivo nunca se cierra (MAJOR)
# -------------------------------------------------------------------
def read_config(path: str):
    f = open(path, "r")          # nunca se llama f.close() ni se usa 'with'
    data = f.read()
    return data


def append_log(path: str, message: str):
    f = open(path, "a")
    f.write(message + "\n")
    # f queda abierto si ocurre una excepción antes


# -------------------------------------------------------------------
# S1854 - Dead store: asignaciones que nunca se leen (MAJOR)
# -------------------------------------------------------------------
def calculate_total(items):
    total = 0               # este valor inicial nunca se usa porque se sobreescribe
    total = sum(item["price"] * item["qty"] for item in items)
    discount = 0.05         # asignado pero nunca utilizado
    tax = total * 0.16
    result = tax            # 'result' sobreescrito sin leerse
    result = total + tax
    return result


# -------------------------------------------------------------------
# S1166 - Exception swallowed: captura y no hace nada (MAJOR)
# -------------------------------------------------------------------
def fetch_data(url: str):
    try:
        response = requests.get(url, timeout=5)
        return response.json()
    except Exception:
        pass    # excepción silenciada completamente


def parse_int(value: str):
    try:
        return int(value)
    except:                 # bare except también es issue (captura BaseException)
        pass


# -------------------------------------------------------------------
# S1192 - String literals duplicados 3+ veces (MAJOR)
# -------------------------------------------------------------------
def get_status_label(code: int) -> str:
    if code == 1:
        return "pending_review"
    elif code == 2:
        return "pending_review"     # duplicado
    elif code == 3:
        return "pending_review"     # duplicado
    elif code == 4:
        return "approved"
    elif code == 5:
        return "approved"           # duplicado
    return "unknown"


# -------------------------------------------------------------------
# S1172 - Parámetros no utilizados (MAJOR)
# -------------------------------------------------------------------
def send_notification(user_id: int, message: str, priority: str, channel: str):
    # 'priority' y 'channel' nunca se usan dentro de la función
    print(f"Sending to {user_id}: {message}")


# -------------------------------------------------------------------
# S2696 - Modificar variable de instancia en método estático (MAJOR)
# -------------------------------------------------------------------
class Counter:
    count = 0

    @staticmethod
    def increment():
        Counter.count += 1     # acceso a estado de clase desde método estático

    def reset(self):
        self.count = 0
        Counter.count = 0      # escritura duplicada/inconsistente
