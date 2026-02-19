import Router from "./router.js";
import API from "./api.js";
import LoginPage from "./pages/login.js";
import DashboardPage from "./pages/dashboard.js";
import OptimizationPage from "./pages/optimization.js";

// ... existing imports

// ... routes object
const MainLayout = () => `
    <div class="layout">
        <nav class="sidebar">
            <div class="sidebar-header">
                <i class="fas fa-cloud-bolt"></i> CloudPulse
            </div>
            <a href="#dashboard" class="nav-link"><i class="fas fa-chart-line"></i> Dashboard</a>
            <a href="#resources" class="nav-link"><i class="fas fa-server"></i> Resources</a>
            <a href="#optimizations" class="nav-link"><i class="fas fa-wand-magic-sparkles"></i> Optimization</a>
            <a href="#settings" class="nav-link"><i class="fas fa-gear"></i> Settings</a>
            <div style="margin-top: auto;">
                 <a href="#logout" class="nav-link" onclick="API.logout()"><i class="fas fa-sign-out-alt"></i> Logout</a>
            </div>
        </nav>
        <main class="main-content"></main>
    </div>
`;

// Simple page stubs
const ResourcesPage = {
    render: async (container) => {
        container.innerHTML = "<h1>Resources</h1><p>Loading...</p>";
        try {
            // Need to update API wrapper to use the new endpoint
            const res = await API.request("/cloud/resources");
            let html = `< h1 > Resources</h1 > <div class="card"><table><thead><tr><th>Name</th><th>Type</th><th>Status</th><th>Region</th></tr></thead><tbody>`;
            res.forEach(r => {
                html += `<tr><td>${r.name}</td><td>${r.type}</td><td><span class="badge ${r.status === 'running' ? 'text-success' : 'text-danger'}">${r.status}</span></td><td>${r.region}</td></tr>`;
            });
            html += "</tbody></table></div>";
            container.innerHTML = html;
        } catch (e) {
            container.innerHTML = `<h1>Error</h1><p>${e.message}</p>`;
        }
    }
};


const SettingsPage = {
    render: async (container) => {
        container.innerHTML = `
            <h1>Settings</h1>
            <div class="card">
                <h3>Add Cloud Account</h3>
                <form id="add-cloud-form">
                    <div class="input-group">
                        <label class="input-label">Name</label>
                        <input type="text" class="form-input" id="cloud-name" required>
                    </div>
                    <div class="input-group">
                        <label class="input-label">Provider</label>
                        <select class="form-input" id="cloud-provider">
                            <option value="mock">Mock (Demo)</option>
                            <option value="aws">AWS</option>
                            <option value="azure">Azure</option>
                        </select>
                    </div>
                    <div class="input-group">
                        <label class="input-label">Credentials (JSON)</label>
                        <textarea class="form-input" id="cloud-creds" rows="3">{}</textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Connect</button>
                </form>
            </div>
         `;
        document.getElementById("add-cloud-form").addEventListener("submit", async (e) => {
            e.preventDefault();
            const name = document.getElementById("cloud-name").value;
            const provider = document.getElementById("cloud-provider").value;
            const creds = document.getElementById("cloud-creds").value;
            try {
                await API.request("/cloud/", {
                    method: "POST",
                    body: JSON.stringify({ name, provider, credentials: creds })
                });
                alert("Account added!");
                // Trigger sync
                const accounts = await API.request("/cloud/");
                const newAccount = accounts.find(a => a.name === name);
                if (newAccount) {
                    await API.request(`/cloud/${newAccount.id}/scan`, { method: "POST" });
                    await API.request("/billing/sync", { method: "POST" });
                }

            } catch (err) {
                alert("Error: " + err.message);
            }
        });
    }
};


const routes = {
    "login": { render: LoginPage.render },
    "register": { render: LoginPage.renderRegister }, // Handle within Login Page logic usually
    "dashboard": { layout: MainLayout, render: DashboardPage.render },
    "resources": { layout: MainLayout, render: ResourcesPage.render },
    "optimizations": { layout: MainLayout, render: OptimizationPage.render },
    "settings": { layout: MainLayout, render: SettingsPage.render },
    "logout": { render: () => API.logout() }
};

window.API = API; // Expose for inline handlers if needed
new Router(routes);
