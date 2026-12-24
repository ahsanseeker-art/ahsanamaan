(() => {
  'use strict';

  /* ========================================================================
     1. Scroll-Driven Background Frame Animation (96 PNG frames)
     ======================================================================== */
  const FRAME_COUNT = 96;
  const FRAME_DIR = 'corporate_poses_frames';
  const CONCURRENT_LOADS = 6;
  const DAMPING_LAMBDA = 11;
  const EPSILON = 0.001;
  const MAX_DPR = 2;

  const canvas = document.getElementById('sequence-canvas');
  const ctx = canvas.getContext('2d', { alpha: false });
  const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  const frames = new Array(FRAME_COUNT).fill(null);
  const loaded = new Array(FRAME_COUNT).fill(false);

  let targetProgress = 0;
  let currentFrame = 0;
  let lastRenderedIndex = -1;
  let rafId = null;
  let lastTimestamp = 0;
  let viewportWidth = 0;
  let viewportHeight = 0;

  function framePath(index) {
    return `${FRAME_DIR}/frame_${String(index + 1).padStart(4, '0')}.png`;
  }

  function buildLoadOrder(total) {
    const order = [];
    const seen = new Set();
    const strides = [total - 1, 16, 8, 4, 2, 1];

    const add = (idx) => {
      if (idx >= 0 && idx < total && !seen.has(idx)) {
        seen.add(idx);
        order.push(idx);
      }
    };

    add(0);
    for (const stride of strides) {
      for (let i = 0; i < total; i += stride) {
        add(i);
      }
    }
    add(total - 1);
    return order;
  }

  function findNearestLoaded(index) {
    if (loaded[index]) return index;
    for (let offset = 1; offset < FRAME_COUNT; offset += 1) {
      const forward = index + offset;
      if (forward < FRAME_COUNT && loaded[forward]) return forward;
      const backward = index - offset;
      if (backward >= 0 && loaded[backward]) return backward;
    }
    return -1;
  }

  function resizeCanvas() {
    const rect = canvas.getBoundingClientRect();
    const width = Math.max(1, Math.round(rect.width));
    const height = Math.max(1, Math.round(rect.height));
    const dpr = Math.min(window.devicePixelRatio || 1, MAX_DPR);

    viewportWidth = width;
    viewportHeight = height;

    const pixelWidth = Math.round(width * dpr);
    const pixelHeight = Math.round(height * dpr);

    if (canvas.width !== pixelWidth || canvas.height !== pixelHeight) {
      canvas.width = pixelWidth;
      canvas.height = pixelHeight;
    }

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';

    lastRenderedIndex = -1;
    renderFrame(Math.round(currentFrame));
  }

  function drawCoverImage(img) {
    const imgWidth = img.naturalWidth || img.width;
    const imgHeight = img.naturalHeight || img.height;
    if (!imgWidth || !imgHeight) return;

    const canvasRatio = viewportWidth / viewportHeight;
    const imgRatio = imgWidth / imgHeight;

    let drawWidth;
    let drawHeight;
    let offsetX;
    let offsetY;

    if (canvasRatio > imgRatio) {
      drawWidth = viewportWidth;
      drawHeight = viewportWidth / imgRatio;
      offsetX = 0;
      // Ensure the head is visible by accounting for the 74px fixed header strip
      const headerPadding = 78; 
      offsetY = Math.max(headerPadding, (viewportHeight - drawHeight) * 0.32);
    } else {
      drawHeight = viewportHeight;
      drawWidth = viewportHeight * imgRatio;
      offsetX = (viewportWidth - drawWidth) * 0.44;
      offsetY = 0;
    }

    ctx.drawImage(img, offsetX, offsetY, drawWidth, drawHeight);
  }

  function renderFrame(requestedIndex) {
    const clamped = Math.max(0, Math.min(FRAME_COUNT - 1, requestedIndex));
    const indexToDraw = findNearestLoaded(clamped);
    if (indexToDraw === -1 || indexToDraw === lastRenderedIndex) return;

    const img = frames[indexToDraw];
    if (!img) return;

    drawCoverImage(img);
    lastRenderedIndex = indexToDraw;
  }

  function getScrollProgress() {
    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    if (scrollable <= 0) return 0;
    return Math.max(0, Math.min(1, window.scrollY / scrollable));
  }

  function tick(timestamp) {
    if (!lastTimestamp) lastTimestamp = timestamp;
    const dt = Math.min(0.1, (timestamp - lastTimestamp) / 1000);
    lastTimestamp = timestamp;

    const targetFrame = targetProgress * (FRAME_COUNT - 1);

    if (reducedMotionQuery.matches) {
      currentFrame = targetFrame;
    } else {
      const factor = 1 - Math.exp(-DAMPING_LAMBDA * dt);
      currentFrame += (targetFrame - currentFrame) * factor;
    }

    if (Math.abs(targetFrame - currentFrame) < EPSILON) {
      currentFrame = targetFrame;
      renderFrame(Math.round(currentFrame));
      rafId = null;
      lastTimestamp = 0;
      return;
    }

    renderFrame(Math.round(currentFrame));
    rafId = window.requestAnimationFrame(tick);
  }

  function scheduleTick() {
    if (rafId === null) {
      lastTimestamp = 0;
      rafId = window.requestAnimationFrame(tick);
    }
  }

  function loadSingleFrame(index) {
    return new Promise((resolve) => {
      const img = new Image();
      img.decoding = 'async';

      const markLoaded = () => {
        frames[index] = img;
        loaded[index] = true;

        const targetIndex = Math.round(currentFrame);
        if (
          lastRenderedIndex === -1 ||
          index === targetIndex ||
          Math.abs(index - targetIndex) < Math.abs(lastRenderedIndex - targetIndex)
        ) {
          renderFrame(targetIndex);
        }
        resolve();
      };

      img.onload = () => {
        if (typeof img.decode === 'function') {
          img.decode().then(markLoaded, markLoaded);
        } else {
          markLoaded();
        }
      };

      img.onerror = () => resolve();
      img.src = framePath(index);
    });
  }

  function preloadFrames() {
    const order = buildLoadOrder(FRAME_COUNT);
    let cursor = 0;

    loadSingleFrame(order[cursor++]).then(() => {
      const runWorker = () => {
        if (cursor >= order.length) return Promise.resolve();
        const nextIndex = order[cursor++];
        return loadSingleFrame(nextIndex).then(runWorker);
      };

      for (let w = 0; w < CONCURRENT_LOADS; w += 1) {
        runWorker();
      }
    });
  }

  /* ========================================================================
     2. Header State, Scroll-Spy & Mobile Menu
     ======================================================================== */
  const header = document.getElementById('site-header');
  const navLinksWrap = document.getElementById('nav-links');
  const navLinks = Array.from(document.querySelectorAll('.nav-link'));
  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const sections = navLinks
    .map((link) => document.getElementById(link.dataset.section))
    .filter(Boolean);

  function updateHeaderAndSpy() {
    header.classList.toggle('scrolled', window.scrollY > 24);

    const probeY = window.scrollY + Math.min(240, window.innerHeight * 0.32);
    let currentId = sections[0] ? sections[0].id : 'home';

    for (const sec of sections) {
      const top = sec.getBoundingClientRect().top + window.scrollY;
      if (top <= probeY) {
        currentId = sec.id;
      }
    }

    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 40) {
      currentId = 'contact';
    }

    for (const link of navLinks) {
      link.classList.toggle('active', link.dataset.section === currentId);
    }
  }

  function closeMobileMenu() {
    navLinksWrap.classList.remove('open');
    mobileMenuBtn.setAttribute('aria-expanded', 'false');
  }

  mobileMenuBtn.addEventListener('click', () => {
    const isOpen = navLinksWrap.classList.toggle('open');
    mobileMenuBtn.setAttribute('aria-expanded', String(isOpen));
  });

  navLinks.forEach((link) => link.addEventListener('click', closeMobileMenu));

  /* ========================================================================
     3. Theme / Backdrop Contrast Toggle
     ======================================================================== */
  const themeToggle = document.getElementById('theme-toggle');
  const root = document.documentElement;

  themeToggle.addEventListener('click', () => {
    const next = root.dataset.theme === 'vivid' ? 'dark' : 'vivid';
    root.dataset.theme = next;
    showToast(next === 'vivid' ? 'Vivid background mode enabled' : 'Deep glass mode enabled');
  });

  /* ========================================================================
     4. Scroll Reveal & Animated Resume Counters
     ======================================================================== */
  const revealEls = document.querySelectorAll('.reveal');
  const counterEls = document.querySelectorAll('[data-count]');
  const countedSet = new WeakSet();

  function animateCounter(el) {
    if (countedSet.has(el)) return;
    countedSet.add(el);

    const target = Number(el.dataset.count) || 0;
    const suffix = el.dataset.suffix || '';

    if (reducedMotionQuery.matches) {
      el.textContent = `${target}${suffix}`;
      return;
    }

    const duration = 1000;
    const start = performance.now();

    const step = (now) => {
      const progress = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = `${Math.round(target * eased)}${suffix}`;
      if (progress < 1) {
        window.requestAnimationFrame(step);
      }
    };

    window.requestAnimationFrame(step);
  }

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add('in-view');

          if (entry.target.hasAttribute('data-count')) {
            animateCounter(entry.target);
          }

          observer.unobserve(entry.target);
        }
      },
      { threshold: 0.14, rootMargin: '0px 0px -30px 0px' }
    );

    revealEls.forEach((el) => observer.observe(el));
    counterEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('in-view'));
  }

  /* ========================================================================
     5. Modals (Core Capabilities & Full Profile)
     ======================================================================== */
  const CAPABILITIES = {
    technical: {
      category: 'Technical & On-Page SEO',
      title: 'Technical & On-Page Optimization',
      summary:
        'Combining a Computer Science background with 5+ years of hands-on SEO execution to resolve crawlability, speed, and architectural bottlenecks that hold rankings back.',
      highlights: [
        'Core Web Vitals, page speed, and site architecture optimization',
        'Crawl/broken link fixes, HTTPS/URL structure, XML Sitemap & Robots.txt',
        'Schema markup, Meta/H1–H2/Alt tags, internal linking, and keyword/competitor audits'
      ],
      tags: ['Core Web Vitals', 'Screaming Frog', 'Lighthouse', 'PageSpeed Insights', 'W3C', 'Schema Markup']
    },
    local: {
      category: 'Local SEO & Visibility',
      title: 'Google Business Profile & Local Pack Growth',
      summary:
        'Helping local and international businesses stand out in map results and geo-targeted organic searches through consistent authority and reputation signals.',
      highlights: [
        'Google Business Profile (GBP) setup, optimization, and ongoing management',
        'Local Pack optimization and geo-targeted keyword strategy',
        'Local citations, NAP consistency, and customer review management'
      ],
      tags: ['GBP Management', 'Local Pack', 'Citations', 'NAP Consistency', 'Review Management']
    },
    geo: {
      category: 'AI & Search Innovation',
      title: 'GEO & AI-Assisted Search Strategy',
      summary:
        'Preparing content ecosystems and technical foundations for modern AI-driven discovery alongside traditional search engine rankings.',
      highlights: [
        'Generative Engine Optimization (GEO) & AI Overview (SGE) optimization',
        'LLM content strategy and AI-assisted keyword clustering',
        'Automated SEO audits & scalable reporting workflows'
      ],
      tags: ['GEO', 'AI Overview (SGE)', 'LLM Content', 'AI Keyword Clustering', 'Automation']
    }
  };

  const modalBackdrop = document.getElementById('modal-backdrop');
  const modalBody = document.getElementById('modal-body');
  const modalClose = document.getElementById('modal-close');

  function bindModalCloseButtons() {
    modalBody.querySelectorAll('[data-close-modal]').forEach((btn) => {
      btn.addEventListener('click', closeModal);
    });
  }

  function openModal(htmlContent) {
    modalBody.innerHTML = htmlContent;
    modalBackdrop.hidden = false;
    document.body.style.overflow = 'hidden';
    modalClose.focus();
    bindModalCloseButtons();
  }

  function closeModal() {
    modalBackdrop.hidden = true;
    document.body.style.overflow = '';
  }

  modalClose.addEventListener('click', closeModal);
  modalBackdrop.addEventListener('click', (event) => {
    if (event.target === modalBackdrop) closeModal();
  });
  window.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && !modalBackdrop.hidden) closeModal();
  });

  function openCapabilityModal(key) {
    const item = CAPABILITIES[key];
    if (!item) return;

    const tagsHtml = item.tags.map((tag) => `<span class="tag">${tag}</span>`).join('');
    const highlightsHtml = item.highlights.map((h) => `<li>${h}</li>`).join('');

    openModal(`
      <span class="modal-eyebrow">${item.category}</span>
      <h3 id="modal-title">${item.title}</h3>
      <p>${item.summary}</p>
      <ul class="modal-highlights">${highlightsHtml}</ul>
      <div class="tag-list">${tagsHtml}</div>
      <div class="modal-actions">
        <a href="#contact" class="btn-primary btn-sm" data-close-modal>Discuss Your SEO Goals</a>
        <button type="button" class="btn-outline btn-sm" data-close-modal>Close</button>
      </div>
    `);
  }

  document.querySelectorAll('.project-card').forEach((card) => {
    const handleOpen = () => openCapabilityModal(card.dataset.capability);
    card.addEventListener('click', handleOpen);
    card.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        handleOpen();
      }
    });
  });

  document.getElementById('view-all-capabilities-btn').addEventListener('click', () => {
    openModal(`
      <span class="modal-eyebrow">Full Skill Breakdown</span>
      <h3 id="modal-title">SEO, AI Search &amp; Analytics Stack</h3>
      <p>Complete core skill set verified from Ahsan Amaan's resume.</p>
      <ul class="modal-highlights">
        <li><strong>AI &amp; Search Innovation:</strong> Generative Engine Optimization (GEO), AI Overview (SGE), LLM Content Strategy, AI Keyword Clustering, Automated Audits &amp; Workflows</li>
        <li><strong>Local SEO &amp; Visibility:</strong> GBP Management, Local Pack, Citations &amp; NAP Consistency, Geo-Targeted Keywords, Review Management</li>
        <li><strong>Technical &amp; On-Page SEO:</strong> Core Web Vitals, Crawl/Broken Links, HTTPS/URL Structure, XML Sitemap &amp; Robots.txt, Schema Markup, Meta/H1–H2/Alt Tags, Internal Linking</li>
        <li><strong>Off-Page &amp; Analytics:</strong> Backlink Audits &amp; Outreach, Content/Social Marketing, GA4, Search Console, Ahrefs, SEMRush, Moz, Screaming Frog, Lighthouse, PageSpeed Insights, W3C, Majestic</li>
        <li><strong>Interpersonal Skills:</strong> Communication, Critical Thinking, Problem Solving, Collaboration, Attention to Detail, Leadership</li>
      </ul>
      <div class="modal-actions">
        <button type="button" class="btn-primary btn-sm" data-close-modal>Back to Portfolio</button>
      </div>
    `);
  });

  document.getElementById('more-about-btn').addEventListener('click', () => {
    openModal(`
      <span class="modal-eyebrow">Profile &amp; Credentials</span>
      <h3 id="modal-title">More About Ahsan Amaan</h3>
      <p>
        SEO Manager at XpertDigi (xpertdigi.com) based in Lahore, Punjab, Pakistan. Holding a
        Master's in Computer Sciences (2018) from Superior University, I bridge technical
        engineering fundamentals with growth-focused organic search strategy.
      </p>
      <ul class="modal-highlights">
        <li><strong>Education:</strong> Master's in Computer Sciences (2018) — Superior University, Lahore</li>
        <li><strong>Certifications:</strong> Fundamentals of Digital Marketing, Advance SEMRush SEO, PPC, Shopify Fundamentals</li>
        <li><strong>Additional Experience:</strong> Amal Academy Fellowship (2020), Upwork SEO Specialist (2019–2020), Alchemative E-Commerce &amp; SEO Intern (2019–2020), HOP Android Developer (2018–2019), Infinity Deep Learning Workshop (2018)</li>
        <li><strong>Languages:</strong> English, Urdu &middot; References available upon request</li>
      </ul>
      <div class="modal-actions">
        <a href="https://www.linkedin.com/in/ahsanamaan" target="_blank" rel="noopener noreferrer" class="btn-primary btn-sm">View LinkedIn</a>
        <button type="button" class="btn-outline btn-sm" data-close-modal>Close</button>
      </div>
    `);
  });

  /* ========================================================================
     6. Download CV (Exact Resume Details), Contact Form & Toast
     ======================================================================== */
  const toastEl = document.getElementById('toast');
  let toastTimer = null;

  function showToast(message) {
    toastEl.textContent = message;
    toastEl.hidden = false;
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toastEl.hidden = true;
    }, 3600);
  }

  function downloadCv() {
    const cvText = [
      'AHSAN AMAAN',
      'Digital Marketing Professional | SEO Expert',
      'Mobile: +92-333-1442880',
      'Email: ahsan.seeker@gmail.com',
      'LinkedIn: https://www.linkedin.com/in/ahsanamaan',
      'Address: Lahore, Punjab, Pakistan',
      '',
      'PROFESSIONAL SUMMARY',
      'Results-driven SEO Specialist with 5+ years of experience executing Technical, On-Page,',
      'Off-Page, Local SEO, and AI-assisted search strategies to drive organic growth and maximize ROI.',
      'Proven success improving Core Web Vitals, resolving crawl/indexation issues, and scaling',
      'Google Business Profile (GBP) visibility through data-driven keyword research and backlink',
      'audits using Google Analytics, Search Console, SEMRush, and Ahrefs.',
      '',
      'CORE SKILLS',
      '- AI & Search Innovation: GEO, AI Overview (SGE), LLM Content Strategy, AI Keyword Clustering, Automated SEO Audits & Workflows',
      '- Local SEO & Visibility: GBP Management, Local Pack, Citations & NAP Consistency, Geo-Targeted Keywords, Review Management',
      '- Technical & On-Page SEO: Core Web Vitals, Crawl/Broken Link Fixes, HTTPS/URL Structure, XML Sitemap & Robots.txt, Schema Markup, Meta/H1-H2/Alt Tags, Internal Linking, Keyword & Competitor Analysis',
      '- Off-Page & Analytics: Backlink Audits & Outreach, Content/Social Marketing, Google Analytics, Search Console, Ahrefs, SEMRush, Moz, Screaming Frog, Lighthouse, PageSpeed Insights, W3C, Majestic',
      '- Interpersonal: Communication, Critical Thinking, Problem Solving, Collaboration, Attention to Details, Leadership',
      '',
      'PROFESSIONAL EXPERIENCE',
      'XpertDigi (xpertdigi.com)',
      'SEO Manager (Aug 2023 - Present) | Assistant SEO Manager (Apr 2022 - Aug 2023)',
      '- Develop and execute full-funnel SEO strategies to boost organic rankings, traffic, and ROI.',
      '- Optimize technical SEO (Core Web Vitals, page speed, site architecture) and on-page elements.',
      '- Lead off-page backlink outreach campaigns and conduct audits via GA4, SEMRush, and Ahrefs.',
      '- Implement local/international SEO and manage Google Business Profiles (GBP).',
      '- Collaborate with content, dev, and marketing teams, perform competitor research, and mentor junior SEO staff.',
      '',
      'Abacus Cambridge Partners — SEO/SEM Executive (Jun 2020 - Apr 2022)',
      '- Planned, structured, and managed paid search/PPC campaigns, budgets, and ad copy A/B testing.',
      '- Built seasonal keyword lists, analyzed search volume, and provided marketing recommendations.',
      '- Monitored analytics and backlink profiles, delivering weekly/monthly reports.',
      '',
      'WBM International Online — SEO Specialist (Jan 2019 - Jun 2020)',
      '- Executed SEO/SEM and social media campaigns with link-building for lead generation.',
      '- Implemented on-site/off-site SEO, optimized landing page copy, and researched competitors.',
      '- Tracked performance via Google Analytics and SEMRush.',
      '',
      'ADDITIONAL EXPERIENCE & ACTIVITIES',
      '- Amal Academy: Amal Career-Prep Fellowship (Feb 2020 - May 2020)',
      '- Upwork: SEO Specialist (May 2019 - May 2020)',
      '- Alchemative: E-Commerce & SEO Intern (Feb 2019 - Apr 2020)',
      '- House of Professionals (HOP): Android Developer (Nov 2018 - Jan 2019)',
      '- Infinity: Deep Learning Workshop (Oct 2018)',
      '',
      'EDUCATION & CERTIFICATIONS',
      '- Masters in Computer Sciences (2018) — Superior University, Lahore, Pakistan',
      '- Certifications: Fundamentals of Digital Marketing, Advance SEMRUSH SEO, PPC, Shopify Fundamentals',
      '',
      'Languages: English - Urdu | References: Available upon request'
    ].join('\n');

    const blob = new Blob([cvText], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Ahsan_Amaan_SEO_CV.txt';
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
    showToast('Ahsan Amaan CV downloaded');
  }

  document.getElementById('download-cv-btn').addEventListener('click', downloadCv);
  const footerCvBtn = document.getElementById('footer-cv-btn');
  if (footerCvBtn) footerCvBtn.addEventListener('click', downloadCv);

  document.getElementById('focus-contact-btn').addEventListener('click', () => {
    const nameInput = document.getElementById('contact-name');
    nameInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
    window.setTimeout(() => nameInput.focus(), 300);
  });

  document.getElementById('contact-form').addEventListener('submit', (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    const name = form.elements.name.value.trim();
    const email = form.elements.email.value.trim();
    const subject = form.elements.subject.value.trim();
    const message = form.elements.message.value.trim();

    const mailtoUrl =
      `mailto:ahsan.seeker@gmail.com?subject=${encodeURIComponent(subject)}` +
      `&body=${encodeURIComponent(`From: ${name} (${email})\n\n${message}`)}`;

    form.reset();
    showToast(`Thanks ${name}! Opening email draft to ahsan.seeker@gmail.com.`);
    window.location.href = mailtoUrl;
  });

  document.getElementById('scroll-top-btn').addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  /* ========================================================================
     7. Initialize & Bind Global Events
     ======================================================================== */
  function handleScroll() {
    targetProgress = getScrollProgress();
    scheduleTick();
    updateHeaderAndSpy();
  }

  function handleResize() {
    resizeCanvas();
    targetProgress = getScrollProgress();
    scheduleTick();
    updateHeaderAndSpy();
  }

  resizeCanvas();
  targetProgress = getScrollProgress();
  currentFrame = targetProgress * (FRAME_COUNT - 1);
  updateHeaderAndSpy();
  preloadFrames();

  window.addEventListener('scroll', handleScroll, { passive: true });
  window.addEventListener('resize', handleResize, { passive: true });
  window.addEventListener('orientationchange', handleResize, { passive: true });
})();
