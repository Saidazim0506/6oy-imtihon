document.addEventListener("DOMContentLoaded", () => {
    const toggleBtn = document.querySelector(".nav-toggle");
    const navbarMenu = document.querySelector(".navbar ul");

    toggleBtn.addEventListener("click", () => {
        navbarMenu.classList.toggle("show");
    });
});
