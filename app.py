from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report

APP = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(APP)

# Global model and preprocessing objects
MODEL = None
TARGET_ENCODER = None
FEATURE_ENCODER = None
FEATURE_MEANS = {}
MODEL_METRICS = {}
FEATURE_NAMES = ['tengo_edad', 'ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos', 
                 'Años de experiencia', 'antiguedad_en_la_empresa_actual', 'maximo_nivel_de_estudios']


def find_csv_path():
    base = Path(__file__).resolve().parent
    candidates = [
        base / 'combined_with_replaced_categories (4).csv',
        base / 'combined_with_replaced_categories.csv',
        base / 'database.csv',
        base / 'combined.csv'
    ]
    for c in candidates:
        if c.exists():
            return c
    for p in base.glob('*.csv'):
        return p
    return None


def load_data():
    csv_path = find_csv_path()
    if csv_path is None:
        raise FileNotFoundError('No CSV file found in project root')
    df = pd.read_csv(csv_path, low_memory=False)
    return df


def train_model():
    global MODEL, TARGET_ENCODER, FEATURE_ENCODER, FEATURE_MEANS, MODEL_METRICS
    
    df = load_data()
    target_col = '¿Qué tan conforme estás con tus ingresos laborales?'
    
    # Check if target column exists
    if target_col not in df.columns:
        print(f"WARNING: Target column '{target_col}' not found.")
        print(f"Available columns: {df.columns.tolist()}")
        return
    
    # Filter data with target
    data = df[FEATURE_NAMES + [target_col]].copy()
    data = data.dropna(subset=[target_col])
    
    if data.empty:
        print("ERROR: No data left after dropping NAs in target")
        return
    
    # Preprocess numeric features
    num_feats = ['tengo_edad', 'ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos',
                 'Años de experiencia', 'antiguedad_en_la_empresa_actual']
    for nf in num_feats:
        if nf in data.columns:
            data[nf] = pd.to_numeric(data[nf], errors='coerce')
            mean_val = data[nf].mean()
            FEATURE_MEANS[nf] = float(mean_val) if not pd.isna(mean_val) else 0.0
            data[nf] = data[nf].fillna(mean_val)
    
    # Encode categorical feature
    FEATURE_ENCODER = LabelEncoder()
    data['maximo_nivel_de_estudios'] = data['maximo_nivel_de_estudios'].fillna('Desconocido').astype(str)
    data['maximo_nivel_de_estudios_enc'] = FEATURE_ENCODER.fit_transform(data['maximo_nivel_de_estudios'])
    
    X = data[['tengo_edad', 'ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos',
              'Años de experiencia', 'antiguedad_en_la_empresa_actual', 'maximo_nivel_de_estudios_enc']].copy()
    y = data[target_col].astype(str)
    
    # Encode target
    TARGET_ENCODER = LabelEncoder()
    y_enc = TARGET_ENCODER.fit_transform(y)
    
    # Split and train
    X_train, X_test, y_train, y_test = train_test_split(X, y_enc, test_size=0.2, random_state=42,
                                                          stratify=y_enc if len(np.unique(y_enc)) > 1 else None)
    MODEL = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    MODEL.fit(X_train, y_train)
    
    y_pred = MODEL.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='weighted', zero_division=0)
    
    MODEL_METRICS = {
        'accuracy': float(acc),
        'precision': float(precision),
        'recall': float(recall),
        'f1': float(f1)
    }
    print(f"✓ Model trained: Accuracy={MODEL_METRICS['accuracy']:.3f}, Precision={MODEL_METRICS['precision']:.3f}, Recall={MODEL_METRICS['recall']:.3f}")
    print(f"✓ Target classes: {TARGET_ENCODER.classes_.tolist()}")
    print(f"✓ Study levels: {FEATURE_ENCODER.classes_.tolist()}")


@APP.route('/')
def index():
    return send_from_directory('frontend', 'index.html')


@APP.route('/api/dashboard-data')
def api_dashboard_data():
    df = load_data()
    
    # EDA data
    shape = df.shape
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    numeric_desc = df[numeric_cols].describe().to_dict() if numeric_cols else {}
    
    # Sueldo histogram
    col_sueldo = 'sueldo_bruto_en_dolares'
    histogram = {'labels': [], 'counts': []}
    if col_sueldo in df.columns:
        ser = pd.to_numeric(df[col_sueldo], errors='coerce').dropna()
        ser = ser[ser <= 20000]
        if not ser.empty:
            counts, bin_edges = np.histogram(ser, bins=25)
            labels = [f"${bin_edges[i]:.0f}-${bin_edges[i+1]:.0f}" for i in range(len(bin_edges)-1)]
            histogram = {'labels': labels, 'counts': counts.tolist()}
    
    return jsonify({
        'eda': {
            'rows': shape[0],
            'columns': shape[1],
            'numeric_columns': numeric_cols,
        },
        'histogram': histogram,
        'model_metrics': MODEL_METRICS,
        'target_classes': TARGET_ENCODER.classes_.tolist() if TARGET_ENCODER else [],
        'study_levels': FEATURE_ENCODER.classes_.tolist() if FEATURE_ENCODER else []
    })


@APP.route('/api/predict', methods=['POST'])
def api_predict():
    if MODEL is None:
        return jsonify({'error': 'Model not trained'}), 500
    
    try:
        data = request.json
        # Extract and preprocess input
        edad = float(data.get('edad', FEATURE_MEANS.get('tengo_edad', 30)))
        sueldo = float(data.get('sueldo', FEATURE_MEANS.get('ultimo_salario_mensual_o_retiro_bruto_en_pesos_argentinos', 500000)))
        exp = float(data.get('experiencia', FEATURE_MEANS.get('Años de experiencia', 5)))
        antiguedad = float(data.get('antiguedad', FEATURE_MEANS.get('antiguedad_en_la_empresa_actual', 2)))
        estudios = str(data.get('estudios', 'Desconocido'))
        
        # Encode studies
        try:
            estudios_enc = FEATURE_ENCODER.transform([estudios])[0]
        except ValueError:
            # If not in training set, use mean
            estudios_enc = len(FEATURE_ENCODER.classes_) // 2
        
        # Predict
        X_input = np.array([[edad, sueldo, exp, antiguedad, estudios_enc]])
        probs = MODEL.predict_proba(X_input)[0]
        clases = TARGET_ENCODER.classes_.tolist()
        
        return jsonify({
            'clases': clases,
            'probabilidades': probs.tolist(),
            'prediccion_clase': clases[int(np.argmax(probs))]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    print("=== Iniciando Data Science Dashboard ===")
    print("Entrenando modelo RandomForest...")
    train_model()
    print("✓ Servidor Flask en http://127.0.0.1:5000")
    APP.run(host='127.0.0.1', port=5000, debug=False)
