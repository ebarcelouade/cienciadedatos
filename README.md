# 📊 Dashboard Análisis de Conformidad Laboral

## Descripción

Aplicación web interactiva que combina **análisis exploratorio de datos (EDA)**, **visualizaciones interactivas** y **predicción con Random Forest** para analizar la conformidad laboral de trabajadores.

**Tech Stack:**
- **Backend:** Flask + Python (Pandas, Scikit-learn)
- **Frontend:** HTML5 + CSS3 (Grid/Flexbox) + JavaScript + Chart.js
- **ML Model:** RandomForestClassifier (4 clases de conformidad)

---

## 🚀 Inicio Rápido

### 1. Instalación de Dependencias

```powershell
cd "c:\Users\Notebook\Desktop\APP - CIENCIA DE DATOS"
python -m pip install -r requirements.txt
```

**Archivo `requirements.txt`:**
```
flask==3.1.2
flask-cors==6.0.1
pandas==2.3.3
scikit-learn==1.7.2
numpy==2.3.4
```

### 2. Ejecutar la Aplicación

```powershell
python app.py
```

El servidor iniciará en **http://127.0.0.1:5000**

**Salida esperada:**
```
=== Iniciando Data Science Dashboard ===
Entrenando modelo RandomForest...
✓ Model trained: Accuracy=0.421, Precision=0.413, Recall=0.421
✓ Target classes: ['1', '2', '3', '4']
✓ Study levels: ['Desconocido', 'Doctorado', 'Maestría', ...]
✓ Servidor Flask en http://127.0.0.1:5000
```

### 3. Abrir en Navegador

Navega a: **http://127.0.0.1:5000**

---

## 📁 Estructura del Proyecto

```
APP - CIENCIA DE DATOS/
├── app.py                          # Backend Flask (modelo + endpoints)
├── database.csv                    # Datos (12,418 registros × 34 columnas)
├── requirements.txt                # Dependencias Python
├── frontend/
│   ├── index.html                 # Interfaz HTML (dashboard layout)
│   ├── script.js                  # Lógica JavaScript (Chart.js + fetch)
│   └── styles.css                 # Diseño CSS (Grid, cards, responsive)
└── README.md                       # Este archivo
```

---

## 🎯 Características Principales

### 📈 Dashboard Interactivo

**Componentes visuales:**

1. **Sección EDA**
   - Total de registros: 12,418
   - Total de columnas: 34

2. **Métricas del Modelo**
   - Precisión: ~41.3%
   - Recall: ~42.1%
   - Accuracy: ~42.1%
   - (Barras animadas con colores gradientes)

3. **Histograma de Salarios**
   - Distribución de `sueldo_bruto_en_dolares`
   - 25 bins (rangos salariales)
   - Gráfico interactivo con Chart.js

4. **Predictor de Conformidad**
   - Formulario interactivo con campos:
     - **Edad:** 18-80 años
     - **Salario ARS:** Monto en pesos argentinos
     - **Años de Experiencia:** 0-60 años
     - **Antigüedad en Empresa:** 0-50 años
     - **Nivel de Estudios:** Dropdown (9 opciones)
   - Botón "Predecir Conformidad"
   - Resultado: Gráfico de probabilidades por clase

### 🔄 Flujo de Datos

```
CSV (database.csv)
    ↓
[Backend: app.py]
    ├─→ /api/dashboard-data  (GET)  → EDA + Histogram + Metrics
    └─→ /api/predict         (POST) → Predicción con Random Forest
    ↓
[Frontend: index.html + script.js]
    ├─→ Carga datos al abrir página (DOMContentLoaded)
    ├─→ Renderiza charts con Chart.js
    └─→ Envía datos del formulario → Muestra probabilidades
```

---

## 🧠 Modelo de Machine Learning

### Configuración

- **Target:** `¿Qué tan conforme estás con tus ingresos laborales?` (4 clases: 1, 2, 3, 4)
- **Algoritmo:** RandomForestClassifier (100 árboles)
- **Split:** 80% entrenamiento, 20% test
- **Random State:** 42 (reproducibilidad)

### Características Utilizadas

| Característica | Tipo | Descripción |
|---|---|---|
| `tengo_edad` | Numérica | Edad del trabajador |
| `ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos` | Numérica | Salario bruto ARS |
| `Años de experiencia` | Numérica | Años laborales totales |
| `antiguedad_en_la_empresa_actual` | Numérica | Años en empresa actual |
| `maximo_nivel_de_estudios` | Categórica | Primario, Secundario, Universitario, etc. |

### Preprocessing

- **Valores Numéricos:** Mean imputation para NaNs
- **Valores Categóricos:** LabelEncoder (9 niveles de estudios)
- **Almacenamiento Global:** Encoders + medias guardadas al startup → usadas en predicciones

### Métricas

```
Accuracy:  42.1% (0.421)
Precision: 41.3% (0.413)
Recall:    42.1% (0.421)
F1-Score:  42.1% (weighted avg)
```

**Nota:** Métricas moderadas indican comportamiento realista sin overfitting.

---

## 🔌 Endpoints de API

### 1. Cargar Datos del Dashboard

**Endpoint:** `GET /api/dashboard-data`

**Respuesta:**
```json
{
  "eda": {
    "rows": 12418,
    "columns": 34,
    "numeric_columns": ["year", "tengo_edad", ...]
  },
  "histogram": {
    "labels": ["$100-$555", "$555-$1010", ...],
    "counts": [327, 1255, ...]
  },
  "model_metrics": {
    "accuracy": 0.421,
    "precision": 0.413,
    "recall": 0.421,
    "f1": 0.421
  },
  "target_classes": ["1", "2", "3", "4"],
  "study_levels": ["Desconocido", "Doctorado", "Maestría", ...]
}
```

---

### 2. Predecir Conformidad

**Endpoint:** `POST /api/predict`

**Request:**
```json
{
  "edad": 30,
  "sueldo": 500000,
  "experiencia": 5,
  "antiguedad": 2,
  "estudios": "Universitario"
}
```

**Response:**
```json
{
  "clases": ["1", "2", "3", "4"],
  "probabilidades": [0.37, 0.22, 0.34, 0.07],
  "prediccion_clase": "1"
}
```

---

## 🎨 Diseño Frontend

### Colores y Estilo

- **Gradiente Principal:** Azul (#2196F3 → #1976D2)
- **Acentos:** Amarillo (#FFC107)
- **Fondos:** Blanco con sombras suaves
- **Tipografía:** Segoe UI, sans-serif

### Layout Responsivo

- **Desktop:** Grid 2 columnas (EDA + Métricas lado a lado)
- **Tablet:** Grid adaptativo
- **Mobile:** Stack vertical (1 columna)

### Componentes

```
Header (Gradient)
├── Título + Descripción
├── Dashboard (Grid)
│   ├── Card EDA (Stats)
│   ├── Card Métricas (Bars animadas)
│   ├── Card Histogram (Chart.js)
│   └── Card Predictor (Form + Result Chart)
└── Footer (Dark background)
```

---

## 🛠️ Flujo de Ejecución Detallado

### Al Iniciar `app.py`:

1. **Cargar Datos**
   - Busca CSV en orden: `combined_with_replaced_categories (4).csv` → `database.csv`
   - Lee 12,418 registros × 34 columnas

2. **Entrenar Modelo Global**
   ```python
   - Filtrar datos con target no-nulo
   - Mean imputation para columnas numéricas
   - LabelEncoder para estudios
   - RandomForest(n_estimators=100, random_state=42)
   - Train/test split 80/20
   - Calcular métricas (accuracy, precision, recall)
   ```

3. **Guardar Objetos Globales**
   - `MODEL` → RandomForestClassifier entrenado
   - `TARGET_ENCODER` → Codificador de clases objetivo
   - `FEATURE_ENCODER` → Codificador de estudios
   - `FEATURE_MEANS` → Medias de features numéricas
   - `MODEL_METRICS` → Métricas calculadas

4. **Iniciar Servidor Flask**
   - Escucha en `http://127.0.0.1:5000`

### Al Abrir Dashboard (Frontend):

1. **`DOMContentLoaded`** → Ejecuta `loadDashboardData()`
2. **Fetch GET `/api/dashboard-data`** → Obtiene EDA + histogram + métricas
3. **Renderizar Visualizaciones**
   - Chart.js histogram
   - Barras de métricas
   - Dropdown de estudios poblado

### Al Hacer Predicción:

1. **Form Submit** → Recolecta valores
2. **Fetch POST `/api/predict`** con JSON
3. **Backend:**
   - Recibe datos
   - Aplica mean imputation si falta valor
   - Transforma estudios con FEATURE_ENCODER
   - `model.predict_proba([X])` → probabilidades
4. **Frontend:**
   - Renderiza Chart.js con probabilidades
   - Muestra clase predicha + porcentaje

---

## 📊 Datos Utilizados

**Archivo:** `database.csv` (12,418 registros)

**Columnas principales:**
- `tengo_edad` — Edad
- `Años de experiencia` — Experiencia laboral
- `ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos` — Salario bruto ARS
- `¿Qué tan conforme estás con tus ingresos laborales?` — **TARGET** (4 clases)
- `maximo_nivel_de_estudios` — Estudios
- `antiguedad_en_la_empresa_actual` — Antigüedad actual
- ... (28 columnas adicionales)

---

## ⚙️ Configuración Personalizable

En `app.py`, puedes ajustar:

```python
# Línea ~14: Features utilizadas
FEATURE_NAMES = [
    'tengo_edad',
    'ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos',
    'Años de experiencia',
    'antiguedad_en_la_empresa_actual',
    'maximo_nivel_de_estudios'
]

# Línea ~50: Target column
target_col = '¿Qué tan conforme estás con tus ingresos laborales?'

# Línea ~75: Parámetros del modelo
MODEL = RandomForestClassifier(
    n_estimators=100,      # Número de árboles
    random_state=42,       # Semilla para reproducibilidad
    n_jobs=-1              # Usar todos los cores
)

# Línea ~80: Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc,
    test_size=0.2,         # 20% para test
    random_state=42,
    stratify=y_enc
)
```

---

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'pandas'"
```powershell
python -m pip install -r requirements.txt
```

### Error: "Address already in use" (Puerto 5000 ocupado)
```powershell
# Encuentra el proceso en puerto 5000
netstat -ano | findstr :5000
# Termina el proceso (reemplaza PID)
taskkill /PID <PID> /F
```

### Error: "CSV file not found"
- Verifica que `database.csv` esté en la carpeta raíz del proyecto
- O coloca el archivo en: `c:\Users\Notebook\Desktop\APP - CIENCIA DE DATOS\`

### Modelo con Accuracy 1.0 (Overfitting)
- En versiones anteriores sucedió con columnas target mal identificadas
- Versión actual: Accuracy ~0.42 (realista)

---

## 🎓 Conceptos Implementados

✓ **EDA (Exploratory Data Analysis)** — Estadísticas y distribuciones  
✓ **Preprocesamiento de Datos** — Imputación, encoding  
✓ **Machine Learning** — RandomForest con train/test split  
✓ **API REST** — Endpoints JSON con Flask + CORS  
✓ **Frontend Moderno** — HTML5 semántico, CSS Grid, JavaScript vanilla  
✓ **Visualización de Datos** — Chart.js (histogramas, gráficos de barras)  
✓ **Predicción Interactiva** — Formulario → Predicción en tiempo real  

---

## 📝 Licencia y Créditos

Proyecto desarrollado para análisis de conformidad laboral en Argentina.  
Datos: Base de datos de encuestas laborales (12,418 registros, 34 variables)

---

**¡Dashboard operativo en http://127.0.0.1:5000! 🚀**
