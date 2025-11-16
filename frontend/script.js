let histogramChart = null;
let probabilityChart = null;
let dashboardData = null;

// Load dashboard data on page load
document.addEventListener('DOMContentLoaded', async () => {
    console.log("Loading dashboard...");
    await loadDashboardData();
    setupFormListener();
});

async function loadDashboardData() {
    try {
        const response = await fetch('/api/dashboard-data');
        if (!response.ok) throw new Error('Failed to load dashboard data');
        
        dashboardData = await response.json();
        console.log("Dashboard data loaded:", dashboardData);
        
        // Populate EDA section
        document.getElementById('eda-rows').textContent = dashboardData.eda.rows.toLocaleString();
        document.getElementById('eda-cols').textContent = dashboardData.eda.columns;
        
        // Populate metrics
        const metrics = dashboardData.model_metrics;
        document.getElementById('metric-precision').style.width = (metrics.precision * 100) + '%';
        document.getElementById('metric-precision-value').textContent = (metrics.precision * 100).toFixed(1) + '%';
        document.getElementById('metric-recall').style.width = (metrics.recall * 100) + '%';
        document.getElementById('metric-recall-value').textContent = (metrics.recall * 100).toFixed(1) + '%';
        document.getElementById('metric-accuracy').style.width = (metrics.accuracy * 100) + '%';
        document.getElementById('metric-accuracy-value').textContent = (metrics.accuracy * 100).toFixed(1) + '%';
        
        // Draw histogram
        drawHistogram();
        
        // Populate study levels dropdown
        populateStudyLevels();
        
        // Show dashboard, hide loading
        document.getElementById('loading').style.display = 'none';
        document.getElementById('dashboard').style.display = 'grid';
        
    } catch (error) {
        console.error("Error loading dashboard:", error);
        document.getElementById('loading').innerHTML = '<p style="color: red;">Error cargando datos. Revisa la consola.</p>';
    }
}

function drawHistogram() {
    const ctx = document.getElementById('histogramChart').getContext('2d');
    
    if (histogramChart) histogramChart.destroy();
    
    histogramChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: dashboardData.histogram.labels,
            datasets: [{
                label: 'Cantidad de Registros',
                data: dashboardData.histogram.counts,
                backgroundColor: 'rgba(54, 162, 235, 0.7)',
                borderColor: 'rgba(54, 162, 235, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    labels: { font: { size: 12 } }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: { display: true, text: 'Cantidad' }
                },
                x: {
                    title: { display: true, text: 'Rango de Salario (USD)' }
                }
            }
        }
    });
}

function populateStudyLevels() {
    const select = document.getElementById('estudios');
    const levels = dashboardData.study_levels || [];
    
    levels.forEach(level => {
        const option = document.createElement('option');
        option.value = level;
        option.textContent = level;
        select.appendChild(option);
    });
    
    if (levels.length > 0) {
        select.value = levels[0];
    }
}

function setupFormListener() {
    document.getElementById('predictionForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = {
            edad: parseFloat(document.getElementById('edad').value),
            sueldo: parseFloat(document.getElementById('sueldo').value),
            experiencia: parseFloat(document.getElementById('experiencia').value),
            antiguedad: parseFloat(document.getElementById('antiguedad').value),
            estudios: document.getElementById('estudios').value
        };
        
        console.log("Sending prediction:", formData);
        
        try {
            const response = await fetch('/api/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });
            
            if (!response.ok) throw new Error('Prediction failed');
            
            const result = await response.json();
            console.log("Prediction result:", result);
            displayPredictionResult(result);
            
        } catch (error) {
            console.error("Error:", error);
            alert('Error en la predicción. Revisa la consola.');
        }
    });
}

function displayPredictionResult(result) {
    const resultDiv = document.getElementById('predictionResult');
    resultDiv.style.display = 'block';
    
    // Draw probability chart
    const ctx = document.getElementById('probabilityChart').getContext('2d');
    
    if (probabilityChart) probabilityChart.destroy();
    
    const colors = ['rgba(255, 99, 132, 0.7)', 'rgba(255, 193, 7, 0.7)', 'rgba(76, 175, 80, 0.7)', 'rgba(54, 162, 235, 0.7)'];
    
    probabilityChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: result.clases.map((c, i) => `Nivel ${i + 1}: ${c}`),
            datasets: [{
                label: 'Probabilidad',
                data: result.probabilidades.map(p => p * 100),
                backgroundColor: colors.slice(0, result.clases.length),
                borderColor: colors.slice(0, result.clases.length).map(c => c.replace('0.7', '1')),
                borderWidth: 2
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: {
                    beginAtZero: true,
                    max: 100,
                    ticks: { callback: function(v) { return v + '%'; } }
                }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });
    
    // Display text result
    const predText = document.getElementById('predictionText');
    const maxProb = Math.max(...result.probabilidades);
    const predIdx = result.probabilidades.indexOf(maxProb);
    
    predText.innerHTML = `
        <p><strong>Predicción:</strong> ${result.prediccion_clase}</p>
        <p><strong>Nivel más probable:</strong> ${result.clases[predIdx]} (${(maxProb * 100).toFixed(1)}%)</p>
        <p style="font-size: 0.9em; color: #666;">Otros niveles: ${
            result.probabilidades.map((p, i) => i !== predIdx ? `${result.clases[i]}: ${(p*100).toFixed(1)}%` : null).filter(x => x).join(' | ')
        }</p>
    `;
}
