# Revisión de seguridad básica (BE-19)

Revisión del repositorio de backend sobre `develop`, para no exponer claves ni datos. Es una revisión básica: no reemplaza una auditoría externa.

## Qué se revisó

| Área | Resultado |
| --- | --- |
| `.gitignore` | Ignora `.env` y `.env.*` (excepto `.env.example`), `data/cola/` (cola de crisis con texto sensible), `*.db`, `*.sqlite` y `data/material/privado/`. Correcto. |
| Archivos rastreados por git | Solo `.env.example` tiene nombre de `.env`. No hay `.env`, bases locales ni cola de crisis en el repositorio. |
| Búsqueda de claves | Patrones de claves comunes (Groq, Gemini, OpenAI y llaves privadas) sin coincidencias en archivos rastreados. |
| Datos reales | `data/conversaciones_luis.json` declara que sus datos son ficticios. No se encontraron datos de personas reales. |
| `docker-compose.yml` | Las credenciales vienen de variables (`HOLO_DB_USUARIO`, `HOLO_DB_CLAVE`, `HOLO_DB_NOMBRE`). El puerto solo escucha en `127.0.0.1`. Correcto. |
| Registros | BE-15 evita escribir el texto de los mensajes en los registros. |

## Hallazgos

1. **CORS abierto por defecto.** `app/core/config.py` define `origenes_cors = "*"`. Para la demostración local está bien, pero en cualquier despliegue hay que definir `HOLO_ORIGENES_CORS` con los orígenes concretos. No se cambió el valor por defecto para no romper el desarrollo con Flutter web.
2. **Clave de ejemplo en el código.** `app/core/config.py` y `docs/docker.md` usan `cambiar_esta_clave` como contraseña de referencia. No es una clave real, pero no debe usarse fuera de desarrollo.
3. **`.env.example` no revisado.** El acceso a ese archivo está bloqueado por una regla de permisos del entorno de trabajo. Debe revisarlo una persona del equipo que tenga acceso.

## Pendiente

- Revisar `.env.example` (ver hallazgo 3).
- Definir `HOLO_ORIGENES_CORS` antes de publicar el backend (HU-26, fuera de este sprint).
