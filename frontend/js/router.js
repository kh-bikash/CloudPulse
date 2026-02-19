export default class Router {
    constructor(routes) {
        this.routes = routes;
        window.addEventListener("hashchange", this.loadRoute.bind(this));
        this.loadRoute();
    }

    async loadRoute() {
        const hash = window.location.hash.slice(1) || "login";
        const route = this.routes[hash] || this.routes["login"];

        const app = document.getElementById("app");
        app.innerHTML = ""; // Clear content

        if (route.layout) {
            app.innerHTML = route.layout();
            await route.render(document.querySelector(".main-content"));
        } else {
            await route.render(app);
        }
    }
}
