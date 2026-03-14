# 🏍️ Examen de Tránsito — Moto 110 · Entre Ríos / Santa Fe

Servidor local para practicar el examen de tránsito de moto 110.

## Cómo usar

### Opción 1 — Con servidor Python (recomendado)
```bash
cd transito-quiz
python3 server.py
```
Se abre automáticamente en http://localhost:8080

### Opción 2 — Puerto personalizado
```bash
python3 server.py 3000
```

### Opción 3 — Abrir directo en el navegador
Abrí `index.html` directamente desde tu explorador de archivos.
(Nota: en algunos navegadores el fetch del JSON puede fallar por CORS. Usá el servidor.)

---

## Contenido

30 preguntas organizadas en categorías:

| Categoría         | Temas cubiertos                                    |
|-------------------|----------------------------------------------------|
| Velocidades       | Urbana, semiurbana, ruta, Túnel Subfluvial         |
| Documentación     | Registro, cédula, seguro, VTV en ER                |
| Equipamiento      | Casco, chaleco reflectante, luces                  |
| Señales           | Prohibición, advertencia, STOP, ceda el paso       |
| Prioridades       | Regla de la derecha, rotondas, emergencias         |
| Alcoholemia       | Límites generales y para menores de 21             |
| Semáforos         | Significados, doblar en rojo                       |
| Manejo Seguro     | Distancia, splitting, acompañante, pasos a nivel   |
| Ruta              | RN 168, adelantamiento, carril correcto            |
| Licencias         | Categorías A1/A2                                   |
| Infracciones      | Consecuencias, definición                          |

## Modos
- **Completo**: las 30 preguntas en orden aleatorio
- **Simulacro**: 10 preguntas (formato examen real)
- **Rápido**: 20 preguntas

Puntaje mínimo para aprobar: **70%**
