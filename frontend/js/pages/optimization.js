import API from "../api.js";

const OptimizationPage = {
    render: async (container) => {
        container.innerHTML = "<h1>Optimizations</h1><p>Analyzing resources...</p>";

        try {
            // Trigger analysis first? Or just fetch?
            // Let's trigger analysis to ensure we have fresh data
            await API.request("/optimization/analyze", { method: "POST" });

            // Then fetch results
            const optimizations = await API.request("/optimization/");

            if (optimizations.length === 0) {
                container.innerHTML = `
                    <h1>Optimizations</h1>
                    <div class="card">
                        <p>No optimization recommendations found. Your infrastructure is running efficiently!</p>
                        <button class="btn btn-primary" style="margin-top: 1rem;" onclick="location.reload()">Re-Analyze</button>
                    </div>
                `;
                return;
            }

            const header = `
                <div class="flex justify-between items-center" style="margin-bottom: 2rem;">
                    <h1>Optimizations</h1>
                    <button class="btn btn-primary" onclick="location.reload()">
                        <i class="fas fa-sync"></i> Re-Analyze
                    </button>
                </div>
            `;

            const tableHtml = `
                <div class="card">
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Type</th>
                                <th>Severity</th>
                                <th>Description</th>
                                <th>Savings</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${optimizations.map(opt => `
                                <tr>
                                    <td>${opt.type}</td>
                                    <td><span class="badge badge-${opt.severity.toLowerCase() === 'high' ? 'danger' : 'warning'}">${opt.severity}</span></td>
                                    <td>${opt.description}</td>
                                    <td class="text-success">$${opt.estimated_savings.toFixed(2)}</td>
                                    <td>
                                        <button class="btn btn-sm btn-outline-primary">Fix</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;

            container.innerHTML = header + tableHtml;

        } catch (err) {
            container.innerHTML = `<h1>Optimizations</h1><p class="text-danger">Error loading optimizations: ${err.message}</p>`;
        }
    }
};

export default OptimizationPage;
