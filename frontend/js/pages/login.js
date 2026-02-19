import API from "../api.js";
import Router from "../router.js";

const LoginPage = {
    render: async (container) => {
        container.innerHTML = `
            <div class="login-container">
                <div class="card login-card">
                    <h2 class="text-center" style="margin-bottom: 1.5rem;">CloudPulse Login</h2>
                    <form id="login-form">
                        <div class="input-group">
                            <label class="input-label">Email</label>
                            <input type="email" class="form-input" id="email" required>
                        </div>
                        <div class="input-group">
                            <label class="input-label">Password</label>
                            <input type="password" class="form-input" id="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width: 100%;">Sign In</button>
                    </form>
                    <p style="margin-top: 1rem; text-align: center;">
                        Don't have an account? <a href="#register" id="goto-register">Register</a>
                    </p>
                </div>
            </div>
        `;

        document.getElementById("login-form").addEventListener("submit", async (e) => {
            e.preventDefault();
            const email = document.getElementById("email").value;
            const password = document.getElementById("password").value;
            try {
                await API.login(email, password);
                window.location.hash = "#dashboard";
            } catch (err) {
                alert("Login failed: " + err.message);
            }
        });

        document.getElementById("goto-register").addEventListener("click", (e) => {
            e.preventDefault();
            LoginPage.renderRegister(container);
        });
    },

    renderRegister: async (container) => {
        container.innerHTML = `
            <div class="login-container">
                <div class="card login-card">
                    <h2 class="text-center" style="margin-bottom: 1.5rem;">Create Account</h2>
                    <form id="register-form">
                        <div class="input-group">
                            <label class="input-label">Full Name</label>
                            <input type="text" class="form-input" id="fullname" required>
                        </div>
                        <div class="input-group">
                            <label class="input-label">Email</label>
                            <input type="email" class="form-input" id="email" required>
                        </div>
                        <div class="input-group">
                            <label class="input-label">Password</label>
                            <input type="password" class="form-input" id="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width: 100%;">Register</button>
                    </form>
                    <p style="margin-top: 1rem; text-align: center;">
                        Already have an account? <a href="#login" id="goto-login">Sign In</a>
                    </p>
                </div>
            </div>
        `;

        document.getElementById("register-form").addEventListener("submit", async (e) => {
            e.preventDefault();
            const fullname = document.getElementById("fullname").value;
            const email = document.getElementById("email").value;
            const password = document.getElementById("password").value;
            try {
                await API.register(email, password, fullname);
                alert("Registration successful! Please login.");
                LoginPage.render(container);
            } catch (err) {
                alert("Registration failed: " + err.message);
            }
        });

        document.getElementById("goto-login").addEventListener("click", (e) => {
            e.preventDefault();
            LoginPage.render(container);
        });
    }
};

export default LoginPage;
