/* ==========================================================
   AI Kidney Cancer Detection System
   main.js
========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    console.log("Kidney Cancer Detection System Loaded");

    // ===========================================
    // Navbar Shadow
    // ===========================================

    window.addEventListener("scroll", function () {

        let navbar = document.querySelector(".navbar");

        if (window.scrollY > 30) {

            navbar.style.boxShadow = "0 10px 30px rgba(0,0,0,0.18)";
            navbar.style.transition = "0.3s";

        } else {

            navbar.style.boxShadow = "0 5px 20px rgba(0,0,0,0.10)";
        }

    });

    // ===========================================
    // Counter Animation
    // ===========================================

    const counters = document.querySelectorAll(".counter");

    counters.forEach(counter => {

        counter.innerText = "0";

        const updateCounter = () => {

            const target = Number(counter.getAttribute("data-target"));

            const current = Number(counter.innerText);

            const increment = Math.ceil(target / 100);

            if (current < target) {

                counter.innerText = current + increment;

                setTimeout(updateCounter, 20);

            } else {

                counter.innerText = target;
            }

        };

        updateCounter();

    });

    // ===========================================
    // Fade Animation
    // ===========================================

    const fadeElements = document.querySelectorAll(".fade-up");

    const observer = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                entry.target.classList.add("show");

            }

        });

    });

    fadeElements.forEach(el => {

        observer.observe(el);

    });

});

/* ==========================================================
   Image Preview
========================================================== */

function previewImage(event) {

    const reader = new FileReader();

    reader.onload = function () {

        let preview = document.getElementById("preview");

        if (preview) {

            preview.src = reader.result;

            preview.style.display = "block";

            preview.classList.add("fade-in");

        }

    }

    reader.readAsDataURL(event.target.files[0]);

}

/* ==========================================================
   Drag & Drop Upload
========================================================== */

const uploadBox = document.querySelector(".upload-box");

if (uploadBox) {

    uploadBox.addEventListener("dragover", function (e) {

        e.preventDefault();

        uploadBox.style.background = "#eef6ff";

        uploadBox.style.borderColor = "#0d6efd";

    });

    uploadBox.addEventListener("dragleave", function () {

        uploadBox.style.background = "#fff";

    });

    uploadBox.addEventListener("drop", function (e) {

        e.preventDefault();

        uploadBox.style.background = "#fff";

        let fileInput = document.getElementById("file");

        if (fileInput) {

            fileInput.files = e.dataTransfer.files;

            previewImage({
                target: fileInput
            });

        }

    });

}

/* ==========================================================
   Smooth Scroll
========================================================== */

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute("href"))
            .scrollIntoView({

                behavior: "smooth"

            });

    });

});

/* ==========================================================
   Loading Button
========================================================== */

const forms = document.querySelectorAll("form");

forms.forEach(form => {

    form.addEventListener("submit", function () {

        let button = form.querySelector("button");

        if (button) {

            button.disabled = true;

            button.innerHTML =
                '<span class="spinner-border spinner-border-sm"></span> Processing...';

        }

    });

});

/* ==========================================================
   Auto Hide Alerts
========================================================== */

setTimeout(function () {

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(alert => {

        alert.style.transition = "0.5s";

        alert.style.opacity = "0";

        setTimeout(() => {

            alert.remove();

        }, 500);

    });

}, 4000);

/* ==========================================================
   Progress Bar Animation
========================================================== */

window.addEventListener("load", function () {

    document.querySelectorAll(".progress-bar").forEach(bar => {

        const width = bar.style.width;

        bar.style.width = "0";

        setTimeout(() => {

            bar.style.transition = "1.5s";

            bar.style.width = width;

        }, 300);

    });

});

/* ==========================================================
   Button Ripple Effect
========================================================== */

document.querySelectorAll(".btn").forEach(button => {

    button.addEventListener("click", function (e) {

        const circle = document.createElement("span");

        circle.classList.add("ripple");

        const rect = button.getBoundingClientRect();

        circle.style.left = (e.clientX - rect.left) + "px";
        circle.style.top = (e.clientY - rect.top) + "px";

        button.appendChild(circle);

        setTimeout(() => {

            circle.remove();

        }, 600);

    });

});

/* ==========================================================
   Back To Top Button
========================================================== */

window.onscroll = function () {

    let btn = document.getElementById("topBtn");

    if (!btn) return;

    if (document.body.scrollTop > 300 ||
        document.documentElement.scrollTop > 300) {

        btn.style.display = "block";

    } else {

        btn.style.display = "none";

    }

};

function topFunction() {

    window.scrollTo({

        top: 0,

        behavior: "smooth"

    });

}

/* ==========================================================
   End of File
========================================================== */