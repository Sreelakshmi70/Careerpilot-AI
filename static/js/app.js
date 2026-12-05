/* ==========================================================
   CareerPilot AI - Global Interactive Enhancements
========================================================== */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Highlight active link in top navbar
    const currentPath = window.location.pathname;
    document.querySelectorAll('.navbar-nav .nav-link').forEach(function (link) {
        const href = link.getAttribute('href');
        if (href && href !== '/' && currentPath.startsWith(href)) {
            link.classList.add('active-nav-pill');
            link.classList.remove('text-white-50');
        }
    });

    // 2. Auto-dismiss alert banners after 5 seconds (except persistent errors)
    document.querySelectorAll('.alert-dismissible').forEach(function (alertEl) {
        if (!alertEl.classList.contains('alert-danger')) {
            setTimeout(function () {
                if (window.bootstrap && bootstrap.Alert) {
                    const bsAlert = bootstrap.Alert.getOrCreateInstance(alertEl);
                    bsAlert.close();
                }
            }, 5000);
        }
    });

    // 3. Loading spinner state for forms with [data-loading-btn]
    document.querySelectorAll('form').forEach(function (form) {
        form.addEventListener('submit', function () {
            const btn = form.querySelector('[data-loading-text]');
            if (btn && form.checkValidity()) {
                btn.dataset.originalHtml = btn.innerHTML;
                btn.innerHTML = `<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>${btn.dataset.loadingText}`;
                btn.disabled = true;
            }
        });
    });

    // 4. Animate progress bars with [data-target-width]
    document.querySelectorAll('.animate-progress-bar').forEach(function (bar) {
        const target = bar.dataset.targetWidth || bar.style.width;
        bar.style.width = '0%';
        requestAnimationFrame(function () {
            setTimeout(function () {
                bar.style.width = target;
            }, 80);
        });
    });
});
