"""Tienda de demostración. Versión corregida."""
import hashlib
import platform
import sqlite3

from flask import Flask, request
from markupsafe import escape
from waitress import serve

app = Flask(__name__)


@app.after_request
def cabeceras(r):
    r.headers["Content-Security-Policy"] = (
        "default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'self'; object-src 'none'"
    )
    r.headers["X-Content-Type-Options"] = "nosniff"
    r.headers["X-Frame-Options"] = "DENY"
    r.headers["Cache-Control"] = "no-store"
    return r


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
    filas = conexion().execute("SELECT nombre FROM productos WHERE nombre LIKE ?", (f"%{q}%",)).fetchall()
    nombres = ", ".join(f[0] for f in filas)
    return f"<html><body><h1>Resultados para {escape(q)}</h1><p>{escape(nombres)}</p><a href='/'>Volver</a></body></html>"


@app.get("/huella")
def huella():
    return {"huella": hashlib.sha256(request.args.get("texto", "").encode()).hexdigest()}


@app.get("/estado")
def estado():
    return {"sistema": platform.system()}


if __name__ == "__main__":
    serve(app, host="127.0.0.1", port=5000, ident=None)
