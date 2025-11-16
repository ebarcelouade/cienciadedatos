# 📋 Índice de Archivos del Proyecto

## Estructura Completa del Proyecto

```
c:\Users\Notebook\Desktop\APP - CIENCIA DE DATOS\
│
├── 📄 app.py (7.2 KB) ⭐ PRINCIPAL
│   └── Backend Flask con modelo RandomForest entrenado
│       • Carga datos desde database.csv
│       • Entrena modelo al startup (train_model())
│       • Almacena globalmente: MODEL, encoders, means
│       • Expone 2 endpoints REST:
│         - GET /api/dashboard-data → EDA + histograma + métricas
│         - POST /api/predict → Predicción interactiva
│
├── 📂 frontend/ ⭐ PRINCIPAL
│   ├── 📄 index.html (6.3 KB)
│   │   └── Estructura HTML5 del dashboard
│   │       • Header con gradiente
│   │       • Grid layout con cards
│   │       • Sección EDA + Métricas + Histograma + Predictor
│   │       • Canvas para Chart.js
│   │       • Loading spinner + error handling
│   │
│   ├── 📄 script.js (7 KB)
│   │   └── Lógica interactiva del frontend
│   │       • DOMContentLoaded → auto-load dashboard data
│   │       • Fetch GET /api/dashboard-data
│   │       • Poblado de formulario (estudios dropdown)
│   │       • Chart.js: histograma + probabilidades
│   │       • Form submit → Fetch POST /api/predict
│   │       • Renderizado de resultados
│   │
│   └── 📄 styles.css (6.4 KB)
│       └── Diseño moderno del dashboard
│           • CSS Grid + Flexbox layout
│           • Gradientes lineales (azules/amarillos)
│           • Sombras y transiciones suaves
│           • Animaciones (spinner, barras)
│           • Responsive design (mobile-first)
│
├── 💾 database.csv (5.8 MB)
│   └── Datos originales del análisis
│       • 12,418 registros
│       • 34 columnas
│       • Target: "¿Qué tan conforme estás con tus ingresos laborales?"
│
├── 📄 requirements.txt (0.1 KB) ⭐ IMPORTANTE
│   └── Dependencias Python necesarias
│       • flask==3.1.2
│       • flask-cors==6.0.1
│       • pandas==2.3.3
│       • scikit-learn==1.7.2
│       • numpy==2.3.4
│
├── 📚 README.md (10.5 KB) ⭐ LECTURA RECOMENDADA
│   └── Documentación completa del proyecto
│       • Descripción general
│       • Tech stack completo
│       • Inicio rápido (3 pasos)
│       • Estructura y componentes
│       • Características principales
│       • Configuración del ML
│       • Endpoints de API
│       • Troubleshooting
│
├── 🚀 QUICKSTART.md (2.5 KB) ⭐ LECTURA RÁPIDA
│   └── Guía acelerada para empezar
│       • 3 pasos esenciales
│       • Qué ves en el dashboard
│       • Endpoints de API resumidos
│       • Ejemplo de uso
│       • FAQs básicas
│
├── 🔌 API_REFERENCE.md (8.2 KB) ⭐ PARA DESARROLLADORES
│   └── Especificación técnica de endpoints
│       • GET /api/dashboard-data (detalle, ejemplos, response)
│       • POST /api/predict (detalle, ejemplos, response)
│       • Manejo de errores
│       • Ejemplos en 4 lenguajes (cURL, JS, Python, PowerShell)
│
└── 📋 FILES_INDEX.md (este archivo)
    └── Índice y descripción de todos los archivos
```

---

## 🎯 Guía de Qué Leer Según Tu Necesidad

### Si quieres... EMPEZAR RÁPIDO 🏃
1. Lee: `QUICKSTART.md` (2 min)
2. Ejecuta: `python app.py`
3. Abre: `http://127.0.0.1:5000`

### Si quieres... ENTENDER EL PROYECTO 📚
1. Lee: `README.md` completo (15 min)
2. Inspecciona: `app.py` (10 min)
3. Revisa: Frontend files (`index.html`, `script.js`, `styles.css`) (10 min)

### Si quieres... INTEGRAR CON OTRA APP 🔌
1. Lee: `API_REFERENCE.md` (10 min)
2. Usa: ejemplos de cURL/JS/Python/PowerShell
3. Consulta: endpoints GET y POST

### Si quieres... MODIFICAR EL CÓDIGO ⚙️
1. Lee: `README.md` sección "Configuración Personalizable"
2. Edita: `app.py` línea ~14 (features) o línea ~50 (target)
3. Retrain: El modelo se reentrenará automáticamente al ejecutar

### Si tienes... PROBLEMAS 🐛
1. Lee: `README.md` sección "Troubleshooting"
2. Revisa: Error messages en consola
3. Verifica: Puertos disponibles, CSV presente, dependencias instaladas

---

## 📊 Detalles Técnicos por Archivo

### app.py

**Componentes clave:**
- `load_data()` → Lee CSV desde disco
- `train_model()` → Entrena RandomForest al startup
- Global variables → `MODEL`, `TARGET_ENCODER`, `FEATURE_ENCODER`, `FEATURE_MEANS`
- Route `GET /` → Sirve `frontend/index.html`
- Route `GET /api/dashboard-data` → Retorna EDA + histogram + metrics
- Route `POST /api/predict` → Predicción interactiva

**Flujo de ejecución:**
1. `if __name__ == '__main__'`
2. `train_model()` → Entrena y guarda globalmente
3. `APP.run()` → Inicia servidor en puerto 5000

**Dependencias:**
- Flask, Flask-CORS
- Pandas, NumPy
- Scikit-learn (preprocessing, model_selection, ensemble, metrics)

---

### frontend/index.html

**Estructura:**
```html
<header> → Título + descripción
<main>
  <div id="loading"> → Spinner durante carga
  <div id="dashboard" grid-layout>
    <card> EDA Stats
    <card> Model Metrics
    <card> Histogram Chart
    <card> Prediction Form
<footer> → Créditos
```

**Script imports:**
- Chart.js v4.4.0 (CDN)
- `script.js` (lógica local)

**IDs importantes:**
- `#dashboard` → Grid container principal
- `#histogramChart` → Canvas para histograma
- `#predictionForm` → Formulario predictor
- `#predictionResult` → Resultado de predicción
- `#probabilityChart` → Canvas para gráfico de probabilidades

---

### frontend/script.js

**Funciones principales:**
- `loadDashboardData()` → GET /api/dashboard-data + renderizado inicial
- `drawHistogram()` → Chart.js bar chart con datos de histograma
- `populateStudyLevels()` → Llena dropdown con opciones de estudios
- `setupFormListener()` → Escucha submit del formulario
- `displayPredictionResult()` → Renderiza Chart.js con probabilidades

**Flujo:**
```
DOMContentLoaded
  ↓
loadDashboardData()
  ├→ fetch /api/dashboard-data
  ├→ populateStudyLevels()
  ├→ drawHistogram()
  └→ Muestra dashboard (hide spinner)
  ↓
User hace submit
  ↓
setupFormListener()
  ├→ Recolecta valores
  ├→ fetch POST /api/predict
  ├→ displayPredictionResult()
  └→ Renderiza Chart.js + texto
```

---

### frontend/styles.css

**Variables CSS:**
```css
--primary-color: #2196F3 (Azul)
--secondary-color: #1976D2 (Azul oscuro)
--accent-color: #FFC107 (Amarillo)
--success-color: #4CAF50 (Verde)
--text-color: #333 (Gris oscuro)
--light-bg: #f5f5f5 (Gris claro)
```

**Componentes:**
- `.header` → Gradiente azul
- `.dashboard` → CSS Grid (auto-fit, minmax)
- `.card` → Blanco + sombra + hover effect
- `.grid-row` → Row en grid layout
- `.full-width` → Ocupa todas las columnas
- `.metric-bar` → Barra animada con gradiente
- Responsive breakpoints: 768px, 480px

---

## 🔄 Flujo de Datos Completo

```
Usuario abre http://127.0.0.1:5000
  ↓
Flask sirve index.html
  ↓
script.js ejecuta DOMContentLoaded
  ↓
loadDashboardData() → fetch GET /api/dashboard-data
  ↓
Backend:
  ├─ load_data() → Lee database.csv
  ├─ Prepara EDA stats
  ├─ Calcula histogram de salarios
  ├─ Retorna model_metrics (pre-calculadas en train_model())
  └─ Return JSON
  ↓
Frontend renderiza:
  ├─ EDA stats
  ├─ Chart.js histogram
  ├─ Barras de métricas
  ├─ Dropdown de estudios
  └─ Formulario predictor

Usuario llena formulario y hace submit
  ↓
script.js → fetch POST /api/predict
  ↓
Backend:
  ├─ Recibe JSON con edad, sueldo, experiencia, antiguedad, estudios
  ├─ Mean imputation si faltan valores
  ├─ LabelEncoder.transform(estudios)
  ├─ model.predict_proba([X])
  └─ Return clases + probabilidades + predicción_clase
  ↓
Frontend:
  ├─ Chart.js gráfico con probabilidades
  ├─ Texto: "Clase predicha: X (Y%)"
  └─ Desglose de todas las probabilidades
```

---

## 📦 Dependencias Explicadas

| Paquete | Versión | Uso |
|---------|---------|-----|
| **flask** | 3.1.2 | Framework web backend |
| **flask-cors** | 6.0.1 | Habilita CORS en endpoints |
| **pandas** | 2.3.3 | Manipulación de datos (EDA, preprocessing) |
| **scikit-learn** | 1.7.2 | RandomForest, encoders, métricas |
| **numpy** | 2.3.4 | Operaciones numéricas, histogramas |

---

## 🎓 Conceptos Implementados

| Concepto | Ubicación | Descripción |
|----------|-----------|-------------|
| **EDA** | `app.py` + frontend | Estadísticas descriptivas, nulas, distribuciones |
| **Preprocessing** | `app.py` train_model() | Mean imputation, LabelEncoder |
| **ML Model** | `app.py` train_model() | RandomForestClassifier con 80/20 split |
| **API REST** | `app.py` routes | Endpoints JSON con Flask + CORS |
| **Frontend** | `frontend/` | HTML5 semántico, CSS Grid, Vanilla JS |
| **Visualización** | `script.js` | Chart.js para histogramas y gráficos |
| **Interactividad** | `script.js` | Fetch API, form handling, real-time updates |

---

## ✅ Checklist de Instalación & Ejecución

- [ ] Python 3.8+ instalado
- [ ] Navega a: `c:\Users\Notebook\Desktop\APP - CIENCIA DE DATOS`
- [ ] Ejecuta: `python -m pip install -r requirements.txt`
- [ ] Verifica CSV: `database.csv` presente en carpeta raíz
- [ ] Ejecuta: `python app.py`
- [ ] Espera mensaje: "✓ Servidor Flask en http://127.0.0.1:5000"
- [ ] Abre navegador: `http://127.0.0.1:5000`
- [ ] Verifica: Datos cargando en dashboard
- [ ] Prueba: Formulario predictor funciona

---

## 🆘 Solución Rápida de Problemas

| Problema | Solución |
|----------|----------|
| ModuleNotFoundError | `python -m pip install -r requirements.txt` |
| Address already in use | `netstat -ano \| findstr :5000` → `taskkill /PID X /F` |
| CSV not found | Verifica `database.csv` en carpeta raíz |
| Server no responde | Espera 5 segundos, revisa console para errores |
| Charts no aparecen | Verifica console.log(), revisa endpoint data |
| Predicción error | Verifica estudios value es válido |

---

## 📞 Contacto & Soporte

Para detalles adicionales:
1. **README.md** → Documentación completa
2. **API_REFERENCE.md** → Endpoints técnicos
3. **QUICKSTART.md** → Pasos rápidos
4. **app.py** → Código comentado

---

**Última actualización:** Noviembre 2025  
**Versión:** 1.0  
**Estado:** ✓ PRODUCCIÓN
