import API from "../api.js";

const DashboardPage = {
    render: async (container) => {
        container.innerHTML = "<h1>Dashboard</h1><p>Loading data...</p>";

        try {
            const [summary, prediction, history] = await Promise.all([
                API.getBillingSummary().catch(() => ({ total_cost: 0 })),
                API.getPrediction().catch(() => ({ predicted_next_30_days: 0, forecast_graph: [] })),
                API.getBillingHistory().catch(() => [])
            ]);

            container.innerHTML = `
                <div class="flex justify-between items-center" style="margin-bottom: 2rem;">
                    <h1>Overview</h1>
                    <button class="btn btn-primary" onclick="API.request('/billing/sync', {method:'POST'}).then(() => location.reload())">
                        <i class="fas fa-sync"></i> Sync Data
                    </button>
                </div>

                <div class="grid-3" style="margin-bottom: 2rem;">
                    <div class="card">
                        <div class="stat-label">Current Month Cost</div>
                        <div class="stat-value">$${(summary?.total_cost || 0).toFixed(2)}</div>
                        <div class="text-success" style="font-size: 0.875rem; margin-top: 0.5rem;">
                            <i class="fas fa-arrow-up"></i> Updated today
                        </div>
                    </div>
                    <div class="card">
                         <div class="stat-label">Predicted Next 30 Days</div>
                        <div class="stat-value">$${(prediction?.predicted_next_30_days || 0).toFixed(2)}</div>
                         <div class="${(prediction?.trend || 'stable') === 'increasing' ? 'text-danger' : 'text-success'}" style="font-size: 0.875rem; margin-top: 0.5rem;">
                             Trend: ${prediction?.trend || 'stable'}
                        </div>
                    </div>
                    <div class="card">
                        <div class="stat-label">Optimization Savings</div>
                        <div class="stat-value text-success">$65.00</div>
                         <div class="stat-label" style="font-size: 0.875rem; margin-top: 0.5rem;">Potential Monthly Savings</div>
                    </div>
                </div>

                <div class="grid-2">
                    <div class="card">
                        <h3>Cost Trend (Last 30 Days)</h3>
                        <canvas id="costChart"></canvas>
                    </div>
                    <div class="card">
                         <h3>Forecast</h3>
                        <canvas id="forecastChart"></canvas>
                    </div>
                </div>
            `;

            // Charts
            const ctxCost = document.getElementById('costChart').getContext('2d');
            new Chart(ctxCost, {
                type: 'line',
                data: {
                    labels: history.map(h => new Date(h.date).toLocaleDateString()),
                    datasets: [{
                        label: 'Daily Cost ($)',
                        data: history.map(h => h.cost),
                        borderColor: '#3b82f6',
                        tension: 0.4,
                        fill: true,
                        backgroundColor: 'rgba(59, 130, 246, 0.1)'
                    }]
                },
                options: { responsive: true, plugins: { legend: { display: false } } }
            });

            const ctxForecast = document.getElementById('forecastChart').getContext('2d');
            new Chart(ctxForecast, {
                type: 'bar',
                data: {
                    labels: prediction.forecast_graph.map(f => `Day ${f.day}`),
                    datasets: [{
                        label: 'Predicted Cost ($)',
                        data: prediction.forecast_graph.map(f => f.cost),
                        backgroundColor: '#10b981'
                    }]
                },
                options: { responsive: true, plugins: { legend: { display: false } } }
            });

        } catch (err) {
            container.innerHTML = `<h1>Error loading dashboard</h1><p>${err.message}</p>`;
        }
    }
};

export default DashboardPage;
