/* ===== CONFIGURACIÓN: pegue aquí su enlace de Cal.com ===== */
window.DMD_CONFIG = window.DMD_CONFIG || {
  calUrl: 'https://cal.com/dmd-engineering-solutions/15min',
  brochureVersion: '20261217'
};

(function () {
  'use strict';

  function init() {
    // 1. Enlaces configurables a Cal.com
    var calUrl = (window.DMD_CONFIG && window.DMD_CONFIG.calUrl) || '';
    if (calUrl.indexOf('https://') === 0) {
      document.querySelectorAll('a[data-cal-link]').forEach(function (a) {
        a.setAttribute('href', calUrl);
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener noreferrer');
      });
    }

    // 1b. Evitar caché antiguo en brochures PDF
    var pdfVer = (window.DMD_CONFIG && window.DMD_CONFIG.brochureVersion) || '20261217';
    document.querySelectorAll('a[href]').forEach(function (a) {
      var href = a.getAttribute('href') || '';
      if (/^(?:\/)?DMD(?:ES|EN|PT)\.pdf(?:\?.*)?$/i.test(href)) {
        var clean = href.split('?')[0];
        a.setAttribute('href', clean + '?v=' + pdfVer);
      }
    });

    // 2. Validación de tamaño máximo en adjuntos
    document.querySelectorAll('input[type="file"][data-max-mb]').forEach(function (input) {
      input.addEventListener('change', function () {
        var maxMb = parseFloat(input.getAttribute('data-max-mb')) || 10;
        var maxBytes = maxMb * 1024 * 1024;
        var parent = input.parentElement;
        var warning = parent ? parent.querySelector('[data-file-warning]') : null;
        var tooBig = false;

        if (input.files && input.files.length > 0) {
          for (var i = 0; i < input.files.length; i++) {
            if (input.files[i].size > maxBytes) {
              tooBig = true;
              break;
            }
          }
        }

        if (tooBig) {
          input.value = '';
          if (warning) warning.classList.remove('hidden');
        } else {
          if (warning) warning.classList.add('hidden');
        }
      });
    });

    // 3. Banner de confirmación de envío (?sent=1)
    var params = new URLSearchParams(window.location.search);
    if (params.get('sent') === '1') {
      document.querySelectorAll('[data-sent-banner]').forEach(function (el) {
        el.classList.remove('hidden');
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
