document.addEventListener("DOMContentLoaded", () => {
    const body = document.body;
    const themeToggle = document.getElementById("theme-toggle");
    const storedTheme = localStorage.getItem("theme");

    if (storedTheme === "dark") {
        body.classList.add("dark-mode");
        if (themeToggle) {
            themeToggle.textContent = "Light Mode";
        }
    }

    if (themeToggle) {
        themeToggle.addEventListener("click", () => {
            body.classList.toggle("dark-mode");
            const isDark = body.classList.contains("dark-mode");
            localStorage.setItem("theme", isDark ? "dark" : "light");
            themeToggle.textContent = isDark ? "Light Mode" : "Dark Mode";
        });
    }

    const cvForm = document.getElementById("cv-upload-form");
    if (cvForm) {
        cvForm.addEventListener("submit", () => {
            cvForm.classList.add("is-loading");
        });
    }
});
