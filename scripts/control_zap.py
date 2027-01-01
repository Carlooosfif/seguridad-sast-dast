"""Puerta de calidad: falla si ZAP reporta alertas de riesgo medio o alto sin excepción justificada."""
import json
import os
import sys

NIVELES = {"0": "Informativo", "1": "Bajo", "2": "Medio", "3": "Alto"}

with open(sys.argv[1], encoding="utf-8") as f:
    sitios = json.load(f)["site"]
with open("excepciones_zap.json", encoding="utf-8") as f:
    excepciones = json.load(f)
alertas = sorted((a for s in sitios for a in s["alerts"]), key=lambda a: -int(a["riskcode"]))
lineas = ["## Resultado de OWASP ZAP", "", "| Riesgo | Alerta | Casos | Excepción |", "|---|---|---|---|"]
lineas += [f"| {NIVELES[a['riskcode']]} | {a['alert']} | {a['count']} | {excepciones.get(a['pluginid'], '')} |" for a in alertas]
bloqueantes = [a for a in alertas if int(a["riskcode"]) >= 2 and a["pluginid"] not in excepciones]
lineas += ["", f"Alertas de riesgo medio o alto sin justificar: {len(bloqueantes)}"]
texto = "\n".join(lineas)
print(texto)
if os.getenv("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write(texto + "\n")
sys.exit(1 if bloqueantes else 0)
