# 📡 Documentación de API - Endpoints

## Visión General

El dashboard expone 2 endpoints principales REST con responses JSON:

- **GET `/api/dashboard-data`** → Datos estáticos (EDA, histograma, métricas)
- **POST `/api/predict`** → Predicción dinámica con formulario

---

## Endpoint 1: GET `/api/dashboard-data`

### Descripción
Retorna todos los datos necesarios para cargar el dashboard al abrir la página.

### Request
```http
GET /api/dashboard-data HTTP/1.1
Host: 127.0.0.1:5000
```

### Response (200 OK)

```json
{
  "eda": {
    "rows": 12418,
    "columns": 34,
    "numeric_columns": [
      "year",
      "tengo_edad",
      "Años de experiencia",
      "antiguedad_en_la_empresa_actual",
      "Años en el puesto actual",
      "cuantas_personas_tenes_a_cargo",
      "ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos",
      "ultimo_salario_mensual_o_retiro_neto_en_pesos_argentinos",
      "¿Qué tan conforme estás con tus ingresos laborales?",
      "¿De qué % fue el ajuste total acumulado?",
      "¿La recomendás como un buen lugar para trabajar?",
      "Si trabajas bajo un esquema híbrido ¿Cuántos días a la semana vas a la oficina?",
      "que_tanto_estas_usando_copilotchatgpt_u_otras_herramientas_de_ia_para_tu_trabajo",
      "sueldo_bruto_en_dolares",
      "sueldo_neto_en_dolares"
    ]
  },
  "histogram": {
    "labels": [
      "$100-$555",
      "$555-$1010",
      "$1010-$1465",
      "$1465-$1920",
      "$1920-$2375",
      "$2375-$2830",
      "$2830-$3285",
      "$3285-$3740",
      "$3740-$4195",
      "$4195-$4650",
      "$4650-$5105",
      "$5105-$5560",
      "$5560-$6015",
      "$6015-$6470",
      "$6470-$6925",
      "$6925-$7380",
      "$7380-$7835",
      "$7835-$8290",
      "$8290-$8745",
      "$8745-$9200",
      "$9200-$9655",
      "$9655-$10110",
      "$10110-$10565",
      "$10565-$11020",
      "$11020-$11475"
    ],
    "counts": [
      327,
      1255,
      2078,
      1963,
      1649,
      1305,
      1084,
      876,
      718,
      626,
      531,
      452,
      406,
      347,
      269,
      234,
      204,
      162,
      132,
      108,
      95,
      74,
      63,
      50,
      35
    ]
  },
  "model_metrics": {
    "accuracy": 0.4214975845410628,
    "precision": 0.4132707865783434,
    "recall": 0.4214975845410628,
    "f1": 0.4148559344572979
  },
  "target_classes": [
    "1",
    "2",
    "3",
    "4"
  ],
  "study_levels": [
    "Desconocido",
    "Doctorado",
    "Maestría",
    "Posdoctorado",
    "Posgrado/Especialización",
    "Primario",
    "Secundario",
    "Terciario",
    "Universitario"
  ]
}
```

### Campos

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `eda.rows` | Integer | Total de registros en dataset |
| `eda.columns` | Integer | Total de columnas en dataset |
| `eda.numeric_columns` | Array[String] | Lista de columnas numéricas |
| `histogram.labels` | Array[String] | Etiquetas de rangos salariales |
| `histogram.counts` | Array[Integer] | Cantidad de registros por rango |
| `model_metrics.accuracy` | Float | Precisión del modelo (0-1) |
| `model_metrics.precision` | Float | Precision promedio ponderado |
| `model_metrics.recall` | Float | Recall promedio ponderado |
| `model_metrics.f1` | Float | F1-score promedio ponderado |
| `target_classes` | Array[String] | Clases objetivo (1, 2, 3, 4) |
| `study_levels` | Array[String] | Niveles de estudio disponibles |

---

## Endpoint 2: POST `/api/predict`

### Descripción
Predice el nivel de conformidad laboral basado en características ingresadas.

### Request

```http
POST /api/predict HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/json

{
  "edad": 30,
  "sueldo": 500000,
  "experiencia": 5,
  "antiguedad": 2,
  "estudios": "Universitario"
}
```

### Request Parameters

| Parámetro | Tipo | Rango | Descripción |
|-----------|------|-------|-------------|
| `edad` | Float | 18-80 | Edad del trabajador en años |
| `sueldo` | Float | 0+ | Salario bruto en pesos argentinos |
| `experiencia` | Float | 0-60 | Años de experiencia laboral total |
| `antiguedad` | Float | 0-50 | Años de antigüedad en empresa actual |
| `estudios` | String | Ver nota | Nivel máximo de estudios |

**Nota sobre `estudios`:** Debe ser exactamente uno de:
- `Desconocido`
- `Doctorado`
- `Maestría`
- `Posdoctorado`
- `Posgrado/Especialización`
- `Primario`
- `Secundario`
- `Terciario`
- `Universitario`

(Obtenibles de `GET /api/dashboard-data` → `study_levels`)

### Response (200 OK)

```json
{
  "clases": [
    "1",
    "2",
    "3",
    "4"
  ],
  "probabilidades": [
    0.37,
    0.22,
    0.34,
    0.07
  ],
  "prediccion_clase": "1"
}
```

### Campos

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `clases` | Array[String] | Clases objetivo posibles |
| `probabilidades` | Array[Float] | Probabilidad para cada clase (suma=1) |
| `prediccion_clase` | String | Clase predicha (máxima probabilidad) |

### Interpretación de Clases

| Clase | Significado |
|-------|------------|
| `1` | Muy insatisfecho |
| `2` | Poco satisfecho |
| `3` | Satisfecho |
| `4` | Muy satisfecho |

---

## Ejemplos de Uso

### Con cURL

```bash
# Obtener datos del dashboard
curl http://127.0.0.1:5000/api/dashboard-data

# Predicción
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "edad": 35,
    "sueldo": 750000,
    "experiencia": 8,
    "antiguedad": 3,
    "estudios": "Universitario"
  }'
```

### Con JavaScript (Fetch API)

```javascript
// Cargar dashboard data
fetch('/api/dashboard-data')
  .then(res => res.json())
  .then(data => console.log(data));

// Hacer predicción
fetch('/api/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    edad: 30,
    sueldo: 500000,
    experiencia: 5,
    antiguedad: 2,
    estudios: "Universitario"
  })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

### Con Python (requests)

```python
import requests

# GET dashboard data
response = requests.get('http://127.0.0.1:5000/api/dashboard-data')
dashboard_data = response.json()

# POST prediction
prediction_data = {
    'edad': 30,
    'sueldo': 500000,
    'experiencia': 5,
    'antiguedad': 2,
    'estudios': 'Universitario'
}
response = requests.post(
    'http://127.0.0.1:5000/api/predict',
    json=prediction_data
)
prediction = response.json()
print(f"Clase predicha: {prediction['prediccion_clase']}")
print(f"Probabilidades: {prediction['probabilidades']}")
```

### Con PowerShell

```powershell
# GET dashboard data
$dashboard = Invoke-WebRequest http://127.0.0.1:5000/api/dashboard-data | 
  Select-Object -ExpandProperty Content | 
  ConvertFrom-Json

# POST prediction
$pred = @{
  edad = 30
  sueldo = 500000
  experiencia = 5
  antiguedad = 2
  estudios = "Universitario"
} | ConvertTo-Json

$result = Invoke-WebRequest -Uri http://127.0.0.1:5000/api/predict `
  -Method Post `
  -Body $pred `
  -ContentType "application/json" | 
  Select-Object -ExpandProperty Content | 
  ConvertFrom-Json

Write-Host "Clase predicha: $($result.prediccion_clase)"
```

---

## Manejo de Errores

### Error 500 - Modelo no entrenado

```json
{
  "error": "Model not trained"
}
```

**Solución:** Verifica que `app.py` haya completado `train_model()` al startup.

### Error 400 - Datos inválidos

```json
{
  "error": "estudios value not in training set"
}
```

**Solución:** Verifica que `estudios` sea uno de los valores válidos de `study_levels`.

---

## Performance

| Operación | Tiempo Típico |
|-----------|--------------|
| GET /api/dashboard-data | 50-100ms |
| POST /api/predict | 10-50ms |
| Carga completa página | 1-2s |

---

## CORS

Todos los endpoints tiene CORS habilitado (via `flask-cors`). Puedes hacer requests desde:
- `http://127.0.0.1:*`
- `http://localhost:*`
- Cross-origin (ej. desde otra aplicación)

---

**Última actualización:** Nov 2025  
**Versión API:** 1.0
