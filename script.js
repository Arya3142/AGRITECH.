// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// Chart instance for predictions
let chart = null;

/**
 * Fetch prediction from backend API
 * @param {string} commodity - The commodity name to predict (Tomato, Onion, Potato, Wheat)
 * @returns {Promise<Object>} - Returns prediction data with days and prices
 */
async function getPrediction(commodity) {
  try {
    const response = await fetch(`${API_BASE_URL}/predict?commodity=${commodity}`);
    
    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }
    
    const data = await response.json();
    
    if (data.error) {
      throw new Error(data.error);
    }
    
    return data;
  } catch (error) {
    console.error('Prediction fetch error:', error);
    throw error;
  }
}

/**
 * Render price chart with prediction data
 * @param {string[]} labels - Day labels
 * @param {number[]} prices - Price values
 * @param {string} commodity - Commodity name for title
 */
function renderChart(labels, prices, commodity = 'Price') {
  const ctx = document.getElementById('priceChart').getContext('2d');

  if (chart) {
    chart.destroy();
  }

  chart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels || [],
      datasets: [{
        label: `${commodity} Predicted Prices (₹)`,
        data: prices || [],
        borderColor: '#2b7a4b',
        backgroundColor: 'rgba(43, 122, 75, 0.1)',
        fill: true,
        tension: 0.3,
        borderWidth: 2,
        pointRadius: 4,
        pointBackgroundColor: '#2b7a4b',
        pointBorderColor: '#fff',
        pointBorderWidth: 2
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      plugins: {
        legend: {
          display: true,
          position: 'top'
        }
      },
      scales: {
        y: {
          beginAtZero: false,
          title: {
            display: true,
            text: 'Price (₹)'
          }
        }
      }
    }
  });
}

/**
 * Run prediction and display results
 * Call this function when user selects a commodity or clicks predict button
 */
async function runCommodityPrediction() {
  const commoditySelect = document.getElementById('commodity');
  if (!commoditySelect) {
    console.warn('Commodity selector not found');
    return;
  }
  
  const commodity = commoditySelect.value;
  
  try {
    console.log(`Fetching prediction for ${commodity}...`);
    const data = await getPrediction(commodity);
    renderChart(data.days, data.predicted_prices, commodity);
  } catch (error) {
    console.error('Failed to get prediction:', error);
    alert(`Failed to get prediction for ${commodity}: ${error.message}`);
  }
}