## 🚀 GUÍA RÁPIDA - INICIAR DASHBOARD EN 3 PASOS

### Paso 1: Instalar Dependencias
```powershell
cd "c:\Users\Notebook\Desktop\APP - CIENCIA DE DATOS"
python -m pip install -r requirements.txt
```

### Paso 2: Ejecutar Servidor
```powershell
python app.py
```

Verás output similar a:
```
=== Iniciando Data Science Dashboard ===
Entrenando modelo RandomForest...
✓ Model trained: Accuracy=0.421, Precision=0.413, Recall=0.421
✓ Servidor Flask en http://127.0.0.1:5000
```

### Paso 3: Abrir en Navegador
**http://127.0.0.1:5000**

---

## 📋 QUÉ VES EN EL DASHBOARD

### 1. Sección EDA
- 12,418 registros analizados
- 34 características en el dataset

### 2. Métricas del Modelo
- Precisión: 41.3%
- Recall: 42.1%  
- Accuracy: 42.1%

### 3. Histograma Interactivo
- Distribución de salarios en USD
- 25 rangos salariales
- Gráfico actualizable con hover

### 4. Predictor de Conformidad
Llena el formulario con:
- **Edad:** 18-80
- **Salario (ARS):** Tu monto
- **Años Exp:** Total laboral
- **Antigüedad:** En empresa actual
- **Estudios:** Dropdown (9 opciones)

Luego haz clic en **"🎯 Predecir Conformidad"**

### 5. Resultado de Predicción
Recibirás:
- Gráfico de probabilidades por nivel
- Clase más probable
- Desglose de todas las probabilidades

---

## 🔧 ENDPOINTS DE API

### GET /api/dashboard-data
Retorna todos los datos necesarios al cargar:
- Estadísticas EDA
- Datos del histograma
- Métricas del modelo
- Clases objetivo
- Niveles de estudios disponibles

### POST /api/predict
Envía datos del formulario → Recibe predicción

**Ejemplo con curl:**
```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"edad":30, "sueldo":500000, "experiencia":5, "antiguedad":2, "estudios":"Universitario"}'
```

---

## 💡 EJEMPLO DE USO

1. **Abre** http://127.0.0.1:5000
2. **Espera** a que cargue (datos EDA + histograma + métricas)
3. **Prueba** con estos valores:
   - Edad: **30**
   - Salario ARS: **500,000**
   - Experiencia: **5**
   - Antigüedad: **2**
   - Estudios: **Universitario**
4. **Haz clic** en "Predecir Conformidad"
5. **Observa** el gráfico de probabilidades
6. **Experimenta** ajustando valores para ver cómo cambian las predicciones

---

## 📊 DATOS UTILIZADOS

- **Archivo:** `database.csv` (12,418 registros × 34 columnas)
- **Target:** "¿Qué tan conforme estás con tus ingresos laborales?" (4 clases)
- **Features:** Edad, salario, experiencia, antigüedad, nivel de estudios
- **Modelo:** RandomForest (100 árboles)
- **Split:** 80% entrenamiento, 20% test

---

## ❓ PREGUNTAS FRECUENTES

**¿Qué es conformidad laboral?**
Satisfacción con ingresos (escala 1-4)

**¿Por qué Accuracy ~42%?**
El modelo es realista. Predecir satisfacción es complejo.

**¿Puedo cambiar los features?**
Sí, edita `app.py` línea ~14

**¿Puedo usar datos diferentes?**
Sí, reemplaza `database.csv` con tu archivo CSV

**¿Cómo cambio el puerto?**
En `app.py`, última línea, cambia `port=5000`

---

**¡Listo! Tu dashboard de Data Science está corriendo. 🎉**
