/* =============================================================
   Workout Planner & Scorer — Application JavaScript
   Production-quality · Chart.js v4 · ES2020+
   ============================================================= */

(function () {
  'use strict';

  /* ---------------------------------------------------------
     1. SCROLL REVEAL — IntersectionObserver for [data-animate]
     --------------------------------------------------------- */

  /**
   * Observe every element with `data-animate` and add `.visible`
   * once it scrolls into the viewport.  The CSS transition on
   * [data-animate] handles the actual animation.
   */
  function initScrollAnimations() {
    const targets = document.querySelectorAll('[data-animate]');
    if (!targets.length) return;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            // Once revealed we no longer need to watch it
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
    );

    targets.forEach((el) => observer.observe(el));
  }

  /* ---------------------------------------------------------
     2. MOBILE MENU TOGGLE
     --------------------------------------------------------- */

  /**
   * Toggle the mobile hamburger navigation menu.
   * Expects an element with id `mobile-menu` and a toggle button
   * with id `mobile-menu-btn`.
   */
  function toggleMobileMenu() {
    const menu = document.getElementById('mobile-menu');
    const btn = document.getElementById('mobile-menu-btn');
    if (!menu) return;

    const isOpen = !menu.classList.contains('hidden');

    if (isOpen) {
      menu.classList.add('hidden');
      menu.classList.remove('animate-slide-down');
      if (btn) btn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    } else {
      menu.classList.remove('hidden');
      menu.classList.add('animate-slide-down');
      if (btn) btn.setAttribute('aria-expanded', 'true');
      // Prevent background scroll on small screens
      document.body.style.overflow = 'hidden';
    }
  }

  // Expose globally so onclick="toggleMobileMenu()" works in templates
  window.toggleMobileMenu = toggleMobileMenu;

  /* ---------------------------------------------------------
     3. SIDEBAR TOGGLE (Mobile)
     --------------------------------------------------------- */

  /**
   * Slide the sidebar in/out on mobile.  Expects an element
   * with id `sidebar` and an optional overlay with id `sidebar-overlay`.
   */
  function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebar-overlay');
    if (!sidebar) return;

    const isOpen = sidebar.classList.contains('translate-x-0');

    if (isOpen) {
      sidebar.classList.remove('translate-x-0');
      sidebar.classList.add('-translate-x-full');
      if (overlay) overlay.classList.add('hidden');
      document.body.style.overflow = '';
    } else {
      sidebar.classList.remove('-translate-x-full');
      sidebar.classList.add('translate-x-0');
      if (overlay) overlay.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
    }
  }

  window.toggleSidebar = toggleSidebar;

  /* ---------------------------------------------------------
     4. TOAST NOTIFICATIONS — auto-dismiss
     --------------------------------------------------------- */

  /**
   * Auto-remove every `.toast` element after `duration` ms.
   * Also wires up any `.toast-close` buttons for manual dismiss.
   */
  function initToasts(duration) {
    if (duration === undefined) duration = 5000;

    document.querySelectorAll('.toast').forEach((toast) => {
      // Auto dismiss
      setTimeout(() => {
        if (toast && toast.parentNode) toast.remove();
      }, duration);

      // Manual close button
      var closeBtn = toast.querySelector('.toast-close');
      if (closeBtn) {
        closeBtn.addEventListener('click', function () {
          toast.style.animation = 'fadeOut 0.3s ease-in forwards';
          setTimeout(function () { toast.remove(); }, 300);
        });
      }
    });
  }

  /**
   * Programmatically create & show a toast notification.
   * @param {string} message   - Text to display.
   * @param {'success'|'error'|'warning'|'info'} type - Toast style.
   * @param {number} [duration=5000] - Auto-dismiss delay in ms.
   */
  function showToast(message, type, duration) {
    if (!type) type = 'info';
    if (!duration) duration = 5000;

    var iconMap = {
      success: '✓',
      error: '✕',
      warning: '⚠',
      info: 'ℹ',
    };

    var toast = document.createElement('div');
    toast.className = 'toast toast-' + type;
    toast.innerHTML =
      '<span style="font-size:1.2rem">' + (iconMap[type] || '') + '</span>' +
      '<span>' + message + '</span>' +
      '<button class="toast-close" aria-label="Close">&times;</button>';

    document.body.appendChild(toast);

    // Stack toasts – offset based on existing toasts
    var existing = document.querySelectorAll('.toast');
    var offset = 1.5; // rem
    existing.forEach(function (t, i) {
      t.style.top = (offset + i * 4.5) + 'rem';
    });

    toast.querySelector('.toast-close').addEventListener('click', function () {
      toast.style.animation = 'fadeOut 0.3s ease-in forwards';
      setTimeout(function () { toast.remove(); }, 300);
    });

    setTimeout(function () {
      if (toast && toast.parentNode) toast.remove();
    }, duration);
  }

  window.showToast = showToast;

  /* ---------------------------------------------------------
     5. CHART.JS CONFIGURATIONS
     All functions check for canvas existence before init.
     --------------------------------------------------------- */

  /** Shared Chart.js defaults */
  var chartDefaults = {
    fontFamily: "'Inter', sans-serif",
    primaryColor: '#E11D48',
    primaryLight: '#FDA4AF',
    secondaryColor: '#EC4899',
    successColor: '#10B981',
    warningColor: '#F59E0B',
    gridColor: 'rgba(225, 29, 72, 0.06)',
    tooltipBg: '#1C1917',
  };

  /**
   * Helper – build a vertical gradient for Chart.js canvas fills.
   */
  function createGradient(ctx, colorTop, colorBottom) {
    var gradient = ctx.createLinearGradient(0, 0, 0, ctx.canvas.height);
    gradient.addColorStop(0, colorTop);
    gradient.addColorStop(1, colorBottom);
    return gradient;
  }

  /* ---------- 5a. Weekly Score Line Chart ---------- */

  /**
   * Render a smooth bezier line chart for weekly scores.
   * @param {string} canvasId - The id of the <canvas> element.
   * @param {string[]} labels - X-axis labels (e.g. day names).
   * @param {number[]} data   - Score values.
   * @returns {Chart|null}
   */
  function initWeeklyScoreChart(canvasId, labels, data) {
    var canvas = document.getElementById(canvasId);
    if (!canvas) return null;

    var ctx = canvas.getContext('2d');
    var gradient = createGradient(ctx, 'rgba(225, 29, 72, 0.25)', 'rgba(225, 29, 72, 0.02)');

    return new Chart(ctx, {
      type: 'line',
      data: {
        labels: labels,
        datasets: [
          {
            label: 'Score',
            data: data,
            borderColor: chartDefaults.primaryColor,
            backgroundColor: gradient,
            fill: true,
            tension: 0.4,
            pointBackgroundColor: chartDefaults.primaryColor,
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
            pointRadius: 5,
            pointHoverRadius: 7,
            pointHoverBackgroundColor: chartDefaults.primaryColor,
            borderWidth: 3,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: chartDefaults.tooltipBg,
            titleFont: { family: chartDefaults.fontFamily, size: 13 },
            bodyFont: { family: chartDefaults.fontFamily, size: 12 },
            padding: 12,
            cornerRadius: 8,
            displayColors: false,
            callbacks: {
              label: function (ctx) {
                return 'Score: ' + ctx.parsed.y + ' / 100';
              },
            },
          },
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
            },
          },
          y: {
            min: 0,
            max: 100,
            grid: { color: chartDefaults.gridColor },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
              stepSize: 20,
            },
          },
        },
        animation: {
          duration: 1200,
          easing: 'easeOutQuart',
        },
      },
    });
  }

  window.initWeeklyScoreChart = initWeeklyScoreChart;

  /* ---------- 5b. Score Trend Chart ---------- */

  /**
   * Render a score trend line chart (similar theme, different gradient).
   * @param {string} canvasId
   * @param {string[]} labels
   * @param {number[]} data
   * @returns {Chart|null}
   */
  function initScoreTrendChart(canvasId, labels, data) {
    var canvas = document.getElementById(canvasId);
    if (!canvas) return null;

    var ctx = canvas.getContext('2d');
    var gradient = createGradient(ctx, 'rgba(236, 72, 153, 0.20)', 'rgba(236, 72, 153, 0.01)');

    return new Chart(ctx, {
      type: 'line',
      data: {
        labels: labels,
        datasets: [
          {
            label: 'Trend',
            data: data,
            borderColor: chartDefaults.secondaryColor,
            backgroundColor: gradient,
            fill: true,
            tension: 0.4,
            pointBackgroundColor: chartDefaults.secondaryColor,
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
            pointRadius: 4,
            pointHoverRadius: 6,
            borderWidth: 2.5,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: chartDefaults.tooltipBg,
            titleFont: { family: chartDefaults.fontFamily, size: 13 },
            bodyFont: { family: chartDefaults.fontFamily, size: 12 },
            padding: 12,
            cornerRadius: 8,
            displayColors: false,
          },
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
            },
          },
          y: {
            min: 0,
            grid: { color: chartDefaults.gridColor },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
            },
          },
        },
        animation: {
          duration: 1200,
          easing: 'easeOutQuart',
        },
      },
    });
  }

  window.initScoreTrendChart = initScoreTrendChart;

  /* ---------- 5c. Volume Bar Chart ---------- */

  /**
   * Render a bar chart for training volume.
   * @param {string} canvasId
   * @param {string[]} labels
   * @param {number[]} data
   * @returns {Chart|null}
   */
  function initVolumeChart(canvasId, labels, data) {
    var canvas = document.getElementById(canvasId);
    if (!canvas) return null;

    var ctx = canvas.getContext('2d');

    // Per-bar gradient
    var barGradient = createGradient(ctx, chartDefaults.primaryColor, chartDefaults.secondaryColor);

    return new Chart(ctx, {
      type: 'bar',
      data: {
        labels: labels,
        datasets: [
          {
            label: 'Volume',
            data: data,
            backgroundColor: barGradient,
            borderRadius: 8,
            borderSkipped: false,
            maxBarThickness: 48,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: chartDefaults.tooltipBg,
            titleFont: { family: chartDefaults.fontFamily, size: 13 },
            bodyFont: { family: chartDefaults.fontFamily, size: 12 },
            padding: 12,
            cornerRadius: 8,
            displayColors: false,
            callbacks: {
              label: function (ctx) {
                return 'Volume: ' + ctx.parsed.y.toLocaleString() + ' lbs';
              },
            },
          },
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
            },
          },
          y: {
            grid: { color: chartDefaults.gridColor },
            ticks: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
            },
            beginAtZero: true,
          },
        },
        animation: {
          duration: 1000,
          easing: 'easeOutQuart',
        },
      },
    });
  }

  window.initVolumeChart = initVolumeChart;

  /* ---------- 5d. Week Score Donut ---------- */

  /**
   * Render a donut chart showing completed / skipped / remaining workouts.
   * @param {string} canvasId
   * @param {number} completed
   * @param {number} skipped
   * @param {number} remaining
   * @returns {Chart|null}
   */
  function initWeekScoreDonut(canvasId, completed, skipped, remaining) {
    var canvas = document.getElementById(canvasId);
    if (!canvas) return null;

    var ctx = canvas.getContext('2d');

    return new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Completed', 'Skipped', 'Remaining'],
        datasets: [
          {
            data: [completed, skipped, remaining],
            backgroundColor: [
              chartDefaults.primaryColor,   // rose for completed
              chartDefaults.warningColor,    // amber for skipped
              '#E7E5E4',                     // stone-200 for remaining
            ],
            borderColor: '#ffffff',
            borderWidth: 3,
            hoverOffset: 8,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '72%',
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              font: { family: chartDefaults.fontFamily, size: 12 },
              color: '#78716C',
              padding: 16,
              usePointStyle: true,
              pointStyleWidth: 10,
            },
          },
          tooltip: {
            backgroundColor: chartDefaults.tooltipBg,
            titleFont: { family: chartDefaults.fontFamily, size: 13 },
            bodyFont: { family: chartDefaults.fontFamily, size: 12 },
            padding: 12,
            cornerRadius: 8,
            callbacks: {
              label: function (ctx) {
                var total = ctx.dataset.data.reduce(function (a, b) { return a + b; }, 0);
                var pct = total ? Math.round((ctx.parsed / total) * 100) : 0;
                return ' ' + ctx.label + ': ' + ctx.parsed + ' (' + pct + '%)';
              },
            },
          },
        },
        animation: {
          animateRotate: true,
          duration: 1200,
          easing: 'easeOutQuart',
        },
      },
    });
  }

  window.initWeekScoreDonut = initWeekScoreDonut;

  /* ---------------------------------------------------------
     6. SCORE RING ANIMATION
     --------------------------------------------------------- */

  /**
   * Read `data-percent` from each `.score-ring`, set the CSS
   * custom property, and colour-code by threshold.
   */
  function animateScoreRings() {
    document.querySelectorAll('.score-ring').forEach(function (ring) {
      var percent = parseFloat(ring.dataset.percent) || 0;
      ring.style.setProperty('--score-percent', percent);

      // Colour coding: green ≥ 80, amber ≥ 50, red < 50
      var color;
      if (percent >= 80) {
        color = '#10B981'; // success green
      } else if (percent >= 50) {
        color = '#F59E0B'; // warning amber
      } else {
        color = '#DC2626'; // danger red
      }
      ring.style.setProperty('--ring-color', color);
    });
  }

  window.animateScoreRings = animateScoreRings;

  /* ---------------------------------------------------------
     7. COUNTER ANIMATION
     --------------------------------------------------------- */

  /**
   * Animate stat numbers from 0 → target.
   * Each element needs `data-count="<target>"`.
   * Optional `data-suffix` appends text (e.g. "%", "lbs").
   */
  function animateCounters() {
    var counters = document.querySelectorAll('[data-count]');
    if (!counters.length) return;

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;

          var el = entry.target;
          if (el.dataset.counted) return; // prevent re-counting
          el.dataset.counted = 'true';

          var target = parseInt(el.dataset.count, 10) || 0;
          var suffix = el.dataset.suffix || '';
          var duration = 1200; // ms
          var startTime = null;

          function step(timestamp) {
            if (!startTime) startTime = timestamp;
            var progress = Math.min((timestamp - startTime) / duration, 1);

            // Ease-out cubic
            var eased = 1 - Math.pow(1 - progress, 3);
            var current = Math.round(eased * target);

            el.textContent = current.toLocaleString() + suffix;

            if (progress < 1) {
              requestAnimationFrame(step);
            }
          }

          requestAnimationFrame(step);
          observer.unobserve(el);
        });
      },
      { threshold: 0.3 }
    );

    counters.forEach(function (el) { observer.observe(el); });
  }

  window.animateCounters = animateCounters;

  /* ---------------------------------------------------------
     8. EQUIPMENT CHECKBOX TOGGLE
     --------------------------------------------------------- */

  /**
   * Toggle `.selected` class and underlying checkbox when an
   * `.equipment-option` element is clicked.
   * @param {HTMLElement} el - The equipment option wrapper.
   */
  function toggleEquipment(el) {
    el.classList.toggle('selected');
    var checkbox = el.querySelector('input[type="checkbox"]');
    if (checkbox) {
      checkbox.checked = !checkbox.checked;

      // Dispatch change event so any listeners are notified
      checkbox.dispatchEvent(new Event('change', { bubbles: true }));
    }
  }

  window.toggleEquipment = toggleEquipment;

  /* ---------------------------------------------------------
     9. RADIO CARD SELECTION
     --------------------------------------------------------- */

  /**
   * Select a radio card within a group, deselecting siblings.
   * @param {HTMLElement} el        - The clicked radio card.
   * @param {string}      groupName - The group identifier (data-group).
   */
  function selectRadioCard(el, groupName) {
    // Deselect all siblings in the same group
    document
      .querySelectorAll('.radio-card[data-group="' + groupName + '"]')
      .forEach(function (card) {
        card.classList.remove('selected');
        var radio = card.querySelector('input[type="radio"]');
        if (radio) radio.checked = false;
      });

    // Select the clicked card
    el.classList.add('selected');
    var radio = el.querySelector('input[type="radio"]');
    if (radio) {
      radio.checked = true;
      radio.dispatchEvent(new Event('change', { bubbles: true }));
    }
  }

  window.selectRadioCard = selectRadioCard;

  /* ---------------------------------------------------------
     10. EXERCISE LOG FORM HELPERS
     --------------------------------------------------------- */

  /**
   * Mark an exercise as skipped — disables number inputs and
   * fades the card.
   * @param {number} index - Exercise index (matches DOM ids).
   */
  function toggleSkipExercise(index) {
    var card = document.getElementById('exercise-card-' + index);
    var skipCheckbox = document.getElementById('skip-' + index);

    if (!card || !skipCheckbox) return;

    var inputs = card.querySelectorAll('input[type="number"]');

    if (skipCheckbox.checked) {
      card.classList.add('opacity-50', 'skipped');
      inputs.forEach(function (input) {
        input.disabled = true;
        input.dataset.prevValue = input.value; // remember for undo
        input.value = '';
      });
    } else {
      card.classList.remove('opacity-50', 'skipped');
      inputs.forEach(function (input) {
        input.disabled = false;
        // Restore previous value if any
        if (input.dataset.prevValue) {
          input.value = input.dataset.prevValue;
          delete input.dataset.prevValue;
        }
      });
    }
  }

  window.toggleSkipExercise = toggleSkipExercise;

  /* ---------------------------------------------------------
     11. PROGRESS BAR ANIMATION
     --------------------------------------------------------- */

  /**
   * Animate `.progress-bar-fill` widths when they scroll into view.
   * Each fill element should have `data-width="75"` (percent).
   */
  function initProgressBars() {
    var fills = document.querySelectorAll('.progress-bar-fill[data-width]');
    if (!fills.length) return;

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var width = entry.target.dataset.width || 0;
            entry.target.style.width = width + '%';
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.2 }
    );

    fills.forEach(function (el) {
      el.style.width = '0%'; // start collapsed
      observer.observe(el);
    });
  }

  /* ---------------------------------------------------------
     12. INTENSITY BAR ANIMATION
     --------------------------------------------------------- */

  /**
   * Animate `.intensity-bar-fill` widths when they scroll into view.
   * Each fill element should have `data-intensity="60"` (percent).
   */
  function initIntensityBars() {
    var fills = document.querySelectorAll('.intensity-bar-fill[data-intensity]');
    if (!fills.length) return;

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var val = entry.target.dataset.intensity || 0;
            entry.target.style.width = val + '%';
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.2 }
    );

    fills.forEach(function (el) {
      el.style.width = '0%';
      observer.observe(el);
    });
  }

  /* ---------------------------------------------------------
     13. RIPPLE EFFECT ON BUTTONS
     --------------------------------------------------------- */

  /**
   * Attach ripple click effect to all `.btn-ripple` buttons.
   */
  function initRippleButtons() {
    document.querySelectorAll('.btn-ripple').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        var rect = btn.getBoundingClientRect();
        var circle = document.createElement('span');
        var diameter = Math.max(rect.width, rect.height);
        var radius = diameter / 2;

        circle.style.width = circle.style.height = diameter + 'px';
        circle.style.left = (e.clientX - rect.left - radius) + 'px';
        circle.style.top = (e.clientY - rect.top - radius) + 'px';
        circle.className = 'ripple-circle';

        // Remove any existing ripple
        var existing = btn.querySelector('.ripple-circle');
        if (existing) existing.remove();

        btn.appendChild(circle);

        // Cleanup after animation
        circle.addEventListener('animationend', function () {
          circle.remove();
        });
      });
    });
  }

  /* ---------------------------------------------------------
     14. CONFIRM DIALOG HELPER
     --------------------------------------------------------- */

  /**
   * Show a styled confirmation dialog.
   * @param {string}   message  - Prompt message.
   * @param {function} onConfirm - Callback on "Yes".
   * @param {function} [onCancel] - Callback on "No".
   */
  function confirmAction(message, onConfirm, onCancel) {
    // Create backdrop
    var backdrop = document.createElement('div');
    backdrop.className = 'modal-backdrop';

    // Create dialog
    var dialog = document.createElement('div');
    dialog.className = 'modal-content glass-card-static';
    dialog.style.cssText = 'padding:2rem;max-width:400px;width:90%;text-align:center;';
    dialog.innerHTML =
      '<p style="font-size:1rem;color:#1C1917;margin-bottom:1.5rem;font-weight:500;">' +
      message +
      '</p>' +
      '<div style="display:flex;gap:0.75rem;justify-content:center;">' +
      '<button class="btn-secondary btn-sm" id="confirm-no">Cancel</button>' +
      '<button class="btn-primary btn-sm" id="confirm-yes">Confirm</button>' +
      '</div>';

    document.body.appendChild(backdrop);
    document.body.appendChild(dialog);

    function cleanup() {
      backdrop.remove();
      dialog.remove();
    }

    dialog.querySelector('#confirm-yes').addEventListener('click', function () {
      cleanup();
      if (typeof onConfirm === 'function') onConfirm();
    });

    dialog.querySelector('#confirm-no').addEventListener('click', function () {
      cleanup();
      if (typeof onCancel === 'function') onCancel();
    });

    backdrop.addEventListener('click', function () {
      cleanup();
      if (typeof onCancel === 'function') onCancel();
    });
  }

  window.confirmAction = confirmAction;

  /* ---------------------------------------------------------
     15. DOMContentLoaded — BOOTSTRAP ALL MODULES
     --------------------------------------------------------- */

  document.addEventListener('DOMContentLoaded', function () {
    // Scroll reveal animations
    initScrollAnimations();

    // Score ring animations
    animateScoreRings();

    // Stat counter animations
    animateCounters();

    // Progress & intensity bars
    initProgressBars();
    initIntensityBars();

    // Button ripple effects
    initRippleButtons();

    // Toast auto-dismiss
    initToasts();

    // -------- Chart.js initialisation (data-driven) --------
    // Charts are initialised only when their canvas elements exist.
    // Pages inject data via <script> blocks that call the global
    // init functions, e.g.:
    //
    //   initWeeklyScoreChart('weeklyScoreChart',
    //     ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
    //     [82, 75, 90, 68, 85, 0, 0]);
    //
    // Alternatively, the canvas can carry data-* attributes and
    // we auto-init here:

    (function autoInitCharts() {
      // Auto-init weeklyScoreChart
      var weeklyEl = document.getElementById('weeklyScoreChart');
      if (weeklyEl && weeklyEl.dataset.labels && weeklyEl.dataset.values) {
        try {
          var labels = JSON.parse(weeklyEl.dataset.labels);
          var values = JSON.parse(weeklyEl.dataset.values);
          initWeeklyScoreChart('weeklyScoreChart', labels, values);
        } catch (e) { /* data not ready yet */ }
      }

      // Auto-init scoreTrendChart
      var trendEl = document.getElementById('scoreTrendChart');
      if (trendEl && trendEl.dataset.labels && trendEl.dataset.values) {
        try {
          var tLabels = JSON.parse(trendEl.dataset.labels);
          var tValues = JSON.parse(trendEl.dataset.values);
          initScoreTrendChart('scoreTrendChart', tLabels, tValues);
        } catch (e) { /* data not ready yet */ }
      }

      // Auto-init volumeChart
      var volEl = document.getElementById('volumeChart');
      if (volEl && volEl.dataset.labels && volEl.dataset.values) {
        try {
          var vLabels = JSON.parse(volEl.dataset.labels);
          var vValues = JSON.parse(volEl.dataset.values);
          initVolumeChart('volumeChart', vLabels, vValues);
        } catch (e) { /* data not ready yet */ }
      }

      // Auto-init weekScoreChart (donut)
      var donutEl = document.getElementById('weekScoreChart');
      if (donutEl && donutEl.dataset.completed !== undefined) {
        try {
          var completed = parseInt(donutEl.dataset.completed, 10) || 0;
          var skipped = parseInt(donutEl.dataset.skipped, 10) || 0;
          var remaining = parseInt(donutEl.dataset.remaining, 10) || 0;
          initWeekScoreDonut('weekScoreChart', completed, skipped, remaining);
        } catch (e) { /* data not ready yet */ }
      }
    })();

    // Log ready state (dev helper, safe to remove in production)
    console.log('%c💪 Workout Planner ready', 'color:#E11D48;font-weight:bold;font-size:13px;');
  });
})();
