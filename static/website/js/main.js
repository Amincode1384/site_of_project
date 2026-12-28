// Preloader: only show on first visit
(function() {
    var preloader = document.getElementById('site-preloader');
    if (!preloader) return;
    if (sessionStorage.getItem('preloader_shown') === 'true') {
        preloader.style.display = 'none';
        return;
    }
    document.body.style.overflow = 'hidden';
    var video = document.getElementById('preloader-video');
    var hide = function() {
        document.body.style.overflow = '';
        preloader.classList.add('hidden');
        sessionStorage.setItem('preloader_shown', 'true');
        setTimeout(function() {
            if (preloader.parentNode) preloader.parentNode.removeChild(preloader);
        }, 250);
    };
    var fallback = setTimeout(hide, 2200);
    if (video) {
        video.defaultPlaybackRate = 4.8;
        video.playbackRate = 4.8;
        function fitPlaybackRate() {
            if (video.duration && isFinite(video.duration)) {
                var rate = video.duration / 2.0;
                if (rate > 5) rate = 5;
                video.playbackRate = rate;
                video.defaultPlaybackRate = rate;
            }
        }
        if (video.readyState >= 1) fitPlaybackRate();
        video.addEventListener('loadedmetadata', fitPlaybackRate);
        video.addEventListener('ended', function() {
            clearTimeout(fallback);
            hide();
        });
        video.addEventListener('error', function() {
            clearTimeout(fallback);
            hide();
        });
        var playPromise = video.play();
        if (playPromise && typeof playPromise.then === 'function') {
            playPromise.catch(function() {
                clearTimeout(fallback);
                setTimeout(hide, 500);
            });
        }
    }
})();

document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // Back to top button
    const backToTop = document.querySelector('.back-to-top');
    if (backToTop) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 300) {
                backToTop.classList.add('visible');
            } else {
                backToTop.classList.remove('visible');
            }
        });
        backToTop.addEventListener('click', function() {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // Multi-step form navigation
    const purchaseForm = document.getElementById('purchaseForm');
    if (purchaseForm) {
        const steps = purchaseForm.querySelectorAll('.form-step');
        const indicators = document.querySelectorAll('.step-indicator');
        let currentStep = 1;

        function showStep(step) {
            steps.forEach(s => {
                s.classList.remove('active');
                if (parseInt(s.dataset.step) === step) {
                    s.classList.add('active');
                }
            });
            indicators.forEach(ind => {
                ind.classList.remove('active');
                if (parseInt(ind.dataset.step) === step) {
                    ind.classList.add('active');
                }
            });
            currentStep = step;
        }

        purchaseForm.querySelectorAll('.next-btn').forEach(btn => {
            btn.addEventListener('click', function() {
                if (currentStep < steps.length) {
                    showStep(currentStep + 1);
                }
            });
        });

        purchaseForm.querySelectorAll('.prev-btn').forEach(btn => {
            btn.addEventListener('click', function() {
                if (currentStep > 1) {
                    showStep(currentStep - 1);
                }
            });
        });

        indicators.forEach(ind => {
            ind.addEventListener('click', function() {
                const step = parseInt(this.dataset.step);
                if (step >= 1 && step <= steps.length) {
                    showStep(step);
                }
            });
        });
    }

    // FAQ accordion
    document.querySelectorAll('.faq-question').forEach(question => {
        question.addEventListener('click', function() {
            const item = this.parentElement;
            item.classList.toggle('active');
        });
    });

    // Mobile nav toggle (if hamburger exists)
    const navToggle = document.querySelector('.nav-toggle');
    if (navToggle) {
        navToggle.addEventListener('click', function() {
            document.querySelector('.nav-links').classList.toggle('active');
        });
    }
});