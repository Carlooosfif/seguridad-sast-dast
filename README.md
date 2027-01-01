# Pipelines de seguridad: Bandit (SAST) y OWASP ZAP (DAST)

Taller de Procesos de Software, UDLA. Carlos Ochoa.

| Rama | Contenido | Resultado esperado |
|---|---|---|
| `vulnerable` | Aplicación con fallos puestos a propósito | Los dos pipelines fallan |
| `main` | Aplicación corregida | Los dos pipelines pasan |

- **Bandit** lee el código Python sin ejecutarlo. Bloquea severidad media o alta.
- **OWASP ZAP** ataca la aplicación en ejecución, solo dentro del runner. Bloquea riesgo medio o alto.
- `excepciones_zap.json` guarda las alertas aceptadas, cada una con su motivo.

## Ejecutar en local

```bash
pip install -r requirements.txt bandit==1.9.4
bandit -r app --severity-level medium
python app/main.py   # http://127.0.0.1:5000
```

En GitHub: pestaña **Actions**, elegir el flujo, **Run workflow** y seleccionar la rama. Cada ejecución guarda su reporte HTML.

> La rama `vulnerable` es solo para aprendizaje. No debe publicarse en un servidor.
