"""Tienda de demostración. VERSIÓN VULNERABLE A PROPÓSITO: usar solo en local."""
import hashlib
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)
PASSWORD = "admin123"


def conexion():
    con = sqlite3.connect("datos.db")
    con.execute("CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY, nombre TEXT)")
    if not con.execute("SELECT 1 FROM productos").fetchone():
        con.executemany("INSERT INTO productos (nombre) VALUES (?)", [("cafe",), ("cacao",), ("quinua",)])
        con.commit()
    return con


@app.get("/")
def inicio():
    return """<html><head><title>Tienda</title></head><body><h1>Tienda de demostración</h1>
    <a href="/buscar?q=cafe">Buscar café</a> <a href="/huella?texto=hola">Huella</a>
    <a href="/estado">Estado</a></body></html>"""


@app.get("/buscar")
def buscar():
    q = request.args.get("q", "")
    filas = conexion().execute("SELECT nombre FROM productos WHERE nombre LIKE '%" + q + "%'").fetchall()
    return f"<html><body><h1>Resultados para {q}</h1><p>{filas}</p><a href='/'>Volver</a></body></html>"


@app.get("/huella")
def huella():
    return {"huella": hashlib.md5(request.args.get("texto", "").encode()).hexdigest()}


@app.get("/estado")
def estado():
    return {"sistema": subprocess.check_output("uname -s", shell=True, text=True).strip()}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
