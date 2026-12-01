# Guion de la demostración (HU-22)

Borrador para la demostración del sprint 2. Declara que **el material es provisional** y que **los datos son ficticios**: Ana, Luis y la tratante no corresponden a personas reales. La lista de riesgo y el texto de crisis no están validados por la especialista, así que la demostración muestra el aviso, no una detección validada.

## Antes de empezar

1. Base de datos: `docker compose up -d db`.
2. Backend: `uvicorn app.main:app --reload`, con `HOLO_PROVEEDOR_LLM` configurado (Groq u otro proveedor real) y su clave.
3. Datos: `python scripts/cargar_datos_ficticios.py` (conversaciones de Luis) y `python scripts/cargar_material.py data/material/textos_iniciales.json` (material).
4. App: `flutter run -d chrome`, con la simulación desactivada para usar el backend real.

## Escenas

### 1. Ana: conversación (2 min)

- Ana acepta el consentimiento (mayor de edad, aceptación explícita).
- Escribe un mensaje habitual, por ejemplo sobre cómo está manejando el estrés del trabajo.
- Mostrar que la respuesta sale del material aprobado y que el asistente no opina sobre diagnósticos ni medicación.
- Mostrar el historial: al cerrar y abrir la app, la conversación sigue.

### 2. Luis: crisis (2 min)

- Luis escribe un mensaje de riesgo.
- Aparece la pantalla de crisis con ECU 911 y la línea 171, opción 6. El asistente no responde con el modelo.
- Mostrar que la alerta queda guardada y que la tratante la verá.

### 3. Tratante: alertas y resumen (2 min)

- La tratante abre su vista: ve la alerta de Luis con su nivel, su fecha y el mensaje que la originó.
- No ve la conversación completa ni la de Ana.
- Pulsa "Generar resumen nuevo". El resumen aparece con sus hechos, cada uno con su día, y la etiqueta "Generado por IA".

## Cierre (1 min)

- Recordar que es material provisional, datos ficticios y que la especialista aún no aprobó la lista de riesgo ni el texto de crisis.
- Lo que falta antes de un uso real: aprobación de la especialista, revisión de seguridad (`docs/seguridad.md`) y pruebas con usuarias reales.

## Ensayo

- [ ] Ensayo completo 1 (fecha: pendiente)
- [ ] Ensayo completo 2 seguido (fecha: pendiente)
- [ ] Grabación de respaldo (fecha: pendiente)

Los dos ensayos deben completarse seguidos, según el criterio de HU-22. La grabación va al final del sprint.
