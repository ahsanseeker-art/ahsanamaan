import os

html_content = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Ahsan Amaan — SEO &amp; Local Search Strategist | Technical, Legal &amp; Local SEO Expert</title>
  <meta
    name="description"
    content="Portfolio of Ahsan Amaan, an SEO &amp; Local Search Strategist with 5+ years of experience executing Technical SEO, Local SEO, Legal SEO (MB Injury Lawyers, Evans Injury Lawyers), and AI Search Optimization."
  />
  <meta name="theme-color" content="#030914" />
  <link rel="canonical" href="https://ahsanamaan.com/" />

  <!-- Open Graph / Social Metadata -->
  <meta property="og:title" content="Ahsan Amaan — SEO &amp; Local Search Strategist" />
  <meta
    property="og:description"
    content="5+ years of SEO experience, 3+ years Local SEO, 1,500+ GBP Accounts Supported. Specializing in Technical SEO, Legal SEO, Local Search, and AI-Powered Growth."
  />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://ahsanamaan.com/" />

  <!-- Twitter Card Metadata -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Ahsan Amaan — SEO &amp; Local Search Strategist" />
  <meta name="twitter:description" content="5+ years of SEO experience specializing in Technical SEO, Local SEO, Legal SEO, and AI Search Optimization." />

  <!-- Schema.org Person JSON-LD -->
  <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Person",
      "name": "Ahsan Amaan",
      "jobTitle": "SEO & Local Search Strategist",
      "email": "mailto:ahsan.seeker@gmail.com",
      "telephone": "+92-333-1442880",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Lahore",
        "addressRegion": "Punjab",
        "addressCountry": "PK"
      },
      "worksFor": {
        "@type": "Organization",
        "name": "XpertDigi",
        "url": "https://xpertdigi.com"
      },
      "alumniOf": {
        "@type": "CollegeOrUniversity",
        "name": "Superior University, Lahore"
      },
      "sameAs": [
        "https://www.linkedin.com/in/ahsanamaan"
      ],
      "knowsAbout": [
        "Technical SEO",
        "Local SEO",
        "Google Business Profile Management",
        "Legal SEO & Law Firm Website Optimization",
        "Generative Engine Optimization",
        "AI Overview Optimization",
        "Core Web Vitals",
        "Backlink Audits",
        "Google Analytics 4",
        "Search Console",
        "SEMrush",
        "Ahrefs"
      ]
    }
  </script>

  <link rel="preload" as="image" href="corporate_poses_frames/frame_0001.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
    rel="stylesheet"
  />
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <!-- Clean Deep Navy & Ambient Lighting Stage (Portrait isolated to hero) -->
  <div class="bg-stage" aria-hidden="true">
    <div class="bg-scrim"></div>
    <div class="bg-grid-overlay"></div>
  </div>

  <!-- Top Navigation -->
  <header class="site-header" id="site-header">
    <div class="container nav-inner">
      <a href="#home" class="brand" aria-label="Ahsan Amaan Home">
        <span class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 38 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path
              d="M2.5 25L9.5 3L16.5 25M5.2 17.5H13.8M21.5 25L28.5 3L35.5 25M24.2 17.5H32.8"
              stroke="url(#brandGrad)"
              stroke-width="3.4"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
            <defs>
              <linearGradient id="brandGrad" x1="2" y1="3" x2="36" y2="25" gradientUnits="userSpaceOnUse">
                <stop stop-color="#38f5ff" />
                <stop offset="1" stop-color="#0ea5e9" />
              </linearGradient>
            </defs>
          </svg>
        </span>
        <span class="brand-name">Ahsan Amaan</span>
      </a>

      <nav class="nav-links" id="nav-links" aria-label="Primary navigation">
        <a href="#home" class="nav-link active" data-section="home">Home</a>
        <a href="#about" class="nav-link" data-section="about">About</a>
        <a href="#expertise" class="nav-link" data-section="expertise">Expertise</a>
        <a href="#experience" class="nav-link" data-section="experience">Experience</a>
        <a href="#legal-projects" class="nav-link" data-section="legal-projects">Legal SEO</a>
        <a href="#case-studies" class="nav-link" data-section="case-studies">Case Studies</a>
        <a href="#process" class="nav-link" data-section="process">Process</a>
        <a href="#contact" class="nav-link" data-section="contact">Contact</a>
      </nav>

      <div class="nav-actions">
        <button type="button" class="btn-outline btn-sm" id="download-cv-btn">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M12 3v12m0 0-4-4m4 4 4-4" />
            <path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" />
          </svg>
          <span>Download CV</span>
        </button>

        <button
          type="button"
          class="icon-btn theme-toggle"
          id="theme-toggle"
          aria-label="Toggle backdrop contrast mode"
          title="Toggle glass contrast"
        >
          <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="4" />
            <path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32 1.41-1.41" />
          </svg>
          <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z" />
          </svg>
        </button>

        <button
          type="button"
          class="icon-btn mobile-menu-btn"
          id="mobile-menu-btn"
          aria-label="Toggle navigation menu"
          aria-expanded="false"
          aria-controls="nav-links"
        >
          <svg class="icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <path d="M4 7h16M4 12h16M4 17h16" />
          </svg>
          <svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <path d="m6 6 12 12M18 6 6 18" />
          </svg>
        </button>
      </div>
    </div>
  </header>

  <main class="page-content">
    <!-- Hero Section -->
    <section class="hero" id="home">
      <div class="container hero-grid">
        <div class="hero-copy reveal">
          <div class="eyebrow-pill">
            <span class="pulse-dot" aria-hidden="true"></span>
            <span>SEO STRATEGIST &middot; LOCAL SEARCH &middot; LEGAL SEO &middot; AI-POWERED GROWTH</span>
          </div>

          <h1 class="hero-title">
            I turn search<br />
            <span class="text-gradient">visibility</span><br />
            into growth.
          </h1>

          <p class="hero-subhead-pill">
            Technical SEO. Local SEO. Legal SEO. AI Search.
          </p>

          <p class="hero-subtitle">
            I'm <strong>Ahsan Amaan</strong>, an SEO professional with 5+ years of experience helping businesses strengthen organic visibility, improve local search presence, and build sustainable search growth through technical SEO, Google Business Profile management, legal website optimization, and AI-powered workflows.
          </p>

          <!-- 3 Hero Metrics -->
          <div class="hero-metrics-strip">
            <div class="hero-metric-item">
              <span class="metric-num">5+</span>
              <span class="metric-label">Years SEO Exp.</span>
            </div>
            <div class="hero-metric-divider"></div>
            <div class="hero-metric-item">
              <span class="metric-num">3+</span>
              <span class="metric-label">Years Local SEO</span>
            </div>
            <div class="hero-metric-divider"></div>
            <div class="hero-metric-item">
              <span class="metric-num">1,500+</span>
              <span class="metric-label">GBP Accounts</span>
            </div>
          </div>

          <div class="hero-cta">
            <a href="#case-studies" class="btn-primary">
              <span>Explore My Work</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M5 12h14m-6-6 6 6-6 6" />
              </svg>
            </a>
            <button type="button" class="btn-outline" id="hero-download-cv-btn">
              <span>Download CV</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M12 3v12m0 0-4-4m4 4 4-4" />
                <path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" />
              </svg>
            </button>
            <a href="#contact" class="btn-ghost">
              <span>Let's Connect</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
              </svg>
            </a>
          </div>

          <div class="hero-location-pill">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
              <path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z" />
              <circle cx="12" cy="10" r="3" />
            </svg>
            <span>Lahore, Pakistan &middot; <strong>Open to International Remote Roles</strong></span>
          </div>
        </div>

        <!-- Hero Portrait Isolated Stage -->
        <div class="hero-portrait-wrap reveal">
          <div class="portrait-glow-ring"></div>
          <div class="portrait-card">
            <canvas id="sequence-canvas"></canvas>
            <img src="corporate_poses_frames/frame_0001.png" alt="Ahsan Amaan SEO Strategist" class="portrait-fallback-img" />
            <div class="portrait-caption-badge">
              <span class="badge-dot green"></span>
              <span>Available for Remote Opportunities</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- About Me Section -->
    <section class="section" id="about">
      <div class="container">
        <article class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="8" r="4" />
                <path d="M4 20c0-4 3.6-7 8-7s8 3 8 7" />
              </svg>
            </span>
            <h2>About Me</h2>
          </div>

          <div class="about-grid">
            <div class="about-text-col">
              <p class="card-lead">
                I'm an SEO professional focused on improving organic search visibility, strengthening local search presence, and building sustainable digital growth strategies.
              </p>
              <p class="about-body">
                Over the years, I've worked across multiple industries, supporting businesses with technical SEO, content optimization, Local SEO, and Google Business Profile management. My experience also includes working on legal industry websites (such as personal injury law firm projects), developing SEO strategies for service businesses, managing SEO operations, and implementing AI-assisted workflows to improve research and execution efficiency.
              </p>
              <p class="about-body">
                I believe successful SEO combines technical excellence, relevant content, strong website architecture, and a clear understanding of business goals.
              </p>
            </div>

            <div class="about-info-col">
              <div class="info-grid">
                <div class="info-item">
                  <span class="info-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4" /><path d="M5 20a7 7 0 0 1 14 0" /></svg>
                  </span>
                  <div>
                    <span class="info-label">Name</span>
                    <span class="info-value">Ahsan Amaan</span>
                  </div>
                </div>

                <div class="info-item">
                  <span class="info-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z" /><circle cx="12" cy="10" r="3" /></svg>
                  </span>
                  <div>
                    <span class="info-label">Location</span>
                    <span class="info-value">Lahore, Punjab, Pakistan</span>
                  </div>
                </div>

                <div class="info-item">
                  <span class="info-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2" /><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" /></svg>
                  </span>
                  <div>
                    <span class="info-label">Email</span>
                    <a href="mailto:ahsan.seeker@gmail.com" class="info-value info-link">ahsan.seeker@gmail.com</a>
                  </div>
                </div>

                <div class="info-item">
                  <span class="info-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="14" x="2" y="7" rx="2" /><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16" /></svg>
                  </span>
                  <div>
                    <span class="info-label">Current Role</span>
                    <span class="info-value availability-green">
                      <span class="pulse-dot small" aria-hidden="true"></span>
                      SEO Manager, XpertDigi
                    </span>
                  </div>
                </div>
              </div>

              <div class="about-action-row">
                <a href="#experience" class="btn-outline btn-sm">
                  <span>View Experience Timeline</span>
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6" /></svg>
                </a>
              </div>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- Core Expertise Section (5 Professional Specialization Cards) -->
    <section class="section" id="expertise">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 2 14.8 8.6 22 9.3l-5.5 4.8 1.6 7-6.1-3.7-6.1 3.7 1.6-7L2 9.3l7.2-.7L12 2Z" />
              </svg>
            </span>
            <h2>Core Specializations</h2>
          </div>

          <div class="expertise-grid-5">
            <!-- Card 01: Technical & On-Page SEO -->
            <article class="expertise-card">
              <div class="exp-card-num">01</div>
              <h3>Technical &amp; On-Page SEO</h3>
              <p>Comprehensive site architecture, crawlability, indexability, Core Web Vitals optimization, structured data schema, meta optimization, and content relevance.</p>
              <ul class="exp-bullet-list">
                <li>Technical Website Audits</li>
                <li>Crawlability &amp; Indexation Fixes</li>
                <li>Core Web Vitals &amp; PageSpeed</li>
                <li>Internal Linking &amp; Architecture</li>
                <li>Schema Markup &amp; Metadata</li>
              </ul>
            </article>

            <!-- Card 02: Local SEO & Google Business Profile -->
            <article class="expertise-card">
              <div class="exp-card-num">02</div>
              <h3>Local SEO &amp; GBP Growth</h3>
              <p>Scaling regional and multi-location search presence across 1,500+ Google Business Profile accounts, Local Pack rankings, citations, and NAP consistency.</p>
              <ul class="exp-bullet-list">
                <li>1,500+ GBP Accounts Supported</li>
                <li>Google Maps &amp; Local Pack Ranking</li>
                <li>Local Keyword &amp; Citation Audits</li>
                <li>Service-Area &amp; Location Pages</li>
                <li>Review &amp; Reputation Management</li>
              </ul>
            </article>

            <!-- Card 03: Legal SEO & Law Firm Website Optimization -->
            <article class="expertise-card featured-card">
              <div class="exp-card-badge">Specialization</div>
              <div class="exp-card-num">03</div>
              <h3>Legal SEO &amp; Law Firm Growth</h3>
              <p>Targeted search optimization for personal injury law firms and legal services, optimizing practice-area pages, legal schema, and high-intent keyword mapping.</p>
              <ul class="exp-bullet-list">
                <li>Personal Injury Lawyer SEO</li>
                <li>Practice-Area Keyword Mapping</li>
                <li>Law Firm Site Architecture</li>
                <li>Location-Based Legal SEO</li>
                <li>Legal Business Schema &amp; NAP</li>
              </ul>
            </article>

            <!-- Card 04: Off-Page SEO & Analytics -->
            <article class="expertise-card">
              <div class="exp-card-num">04</div>
              <h3>Off-Page SEO &amp; Analytics</h3>
              <p>Data-driven backlink auditing, competitor link analysis, authority development, and continuous performance tracking via GA4 and Google Search Console.</p>
              <ul class="exp-bullet-list">
                <li>Backlink Profile Audits</li>
                <li>Competitor Link Gap Analysis</li>
                <li>Google Analytics 4 &amp; Search Console</li>
                <li>Weekly &amp; Monthly ROI Reporting</li>
                <li>Authority &amp; Mentions Outreach</li>
              </ul>
            </article>

            <!-- Card 05: GEO & AI Search Optimization -->
            <article class="expertise-card">
              <div class="exp-card-num">05</div>
              <h3>GEO &amp; AI Search Innovation</h3>
              <p>Leveraging AI-assisted workflows, Custom GPTs, LLM content strategy, and Generative Engine Optimization (GEO) for next-generation search engines.</p>
              <ul class="exp-bullet-list">
                <li>Generative Engine Optimization (GEO)</li>
                <li>AI Overview (SGE) Visibility</li>
                <li>Custom GPTs &amp; SEO Workflows</li>
                <li>AI Keyword Clustering</li>
                <li>Automated Audit Workflows</li>
              </ul>
            </article>
          </div>
        </div>
      </div>
    </section>

    <!-- Professional Experience Timeline -->
    <section class="section" id="experience">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <rect width="20" height="14" x="2" y="7" rx="2" />
                <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16" />
              </svg>
            </span>
            <h2>Professional Experience Timeline</h2>
          </div>

          <div class="experience-list">
            <!-- XpertDigi -->
            <article class="exp-item">
              <div class="exp-meta">
                <span class="exp-period">Apr 2022 &ndash; Present</span>
                <span class="exp-badge">Current Role</span>
              </div>
              <div class="exp-content">
                <h3>XpertDigi <span class="exp-domain">(xpertdigi.com)</span></h3>
                <p class="exp-role">SEO Manager (Aug 2023 &ndash; Present) &middot; Assistant SEO Manager (Apr 2022 &ndash; Aug 2023)</p>
                <ul class="exp-bullets">
                  <li>Formulate and execute comprehensive full-funnel SEO strategies to increase organic search traffic, keyword rankings, and lead conversions.</li>
                  <li>Perform in-depth technical SEO audits focusing on Core Web Vitals, page speed, site structure, indexing issues, and schema implementation.</li>
                  <li>Oversee Local SEO operations and Google Business Profile (GBP) management across multi-location and regional client accounts.</li>
                  <li>Manage off-page SEO outreach, backlink profile audits, and performance tracking using Google Analytics (GA4), Search Console, SEMrush, and Ahrefs.</li>
                  <li>Establish internal SOPs, SEO quality control procedures, reporting frameworks, and mentor junior SEO specialists.</li>
                </ul>
              </div>
            </article>

            <!-- Abacus Cambridge Partners -->
            <article class="exp-item">
              <div class="exp-meta">
                <span class="exp-period">Jun 2020 &ndash; Apr 2022</span>
              </div>
              <div class="exp-content">
                <h3>Abacus Cambridge Partners</h3>
                <p class="exp-role">SEO / SEM Executive</p>
                <ul class="exp-bullets">
                  <li>Structured and optimized organic search strategies alongside paid search (PPC) campaign management and search intent analysis.</li>
                  <li>Conducted keyword research, seasonal search volume trends analysis, and competitor content gap identification.</li>
                  <li>Monitored website analytics, backlink profiles, and technical search health, providing actionable monthly performance reports.</li>
                </ul>
              </div>
            </article>

            <!-- WBM International Online -->
            <article class="exp-item">
              <div class="exp-meta">
                <span class="exp-period">Jan 2019 &ndash; Jun 2020</span>
              </div>
              <div class="exp-content">
                <h3>WBM International Online</h3>
                <p class="exp-role">Search Engine Optimization Specialist</p>
                <ul class="exp-bullets">
                  <li>Executed on-page and off-page SEO initiatives, optimizing landing page copy, meta tags, and internal link architecture.</li>
                  <li>Implemented strategic link-building campaigns to improve domain authority and organic traffic growth.</li>
                  <li>Tracked organic search performance, crawl stats, and competitor rankings using Google Analytics and SEMrush.</li>
                </ul>
              </div>
            </article>
          </div>

          <!-- Additional Experience & Activities -->
          <div class="additional-exp">
            <span class="additional-label">Additional Professional Experience &amp; Activities</span>
            <div class="additional-chips">
              <span class="tag"><strong>Amal Academy</strong> &middot; Career-Prep Fellowship (Feb 2020 &ndash; May 2020)</span>
              <span class="tag"><strong>Upwork</strong> &middot; SEO Specialist (May 2019 &ndash; May 2020)</span>
              <span class="tag"><strong>Alchemative</strong> &middot; E-Commerce &amp; SEO Intern (Feb 2019 &ndash; Apr 2020)</span>
              <span class="tag"><strong>HOP</strong> &middot; Android Developer (Nov 2018 &ndash; Jan 2019)</span>
              <span class="tag"><strong>Infinity</strong> &middot; Deep Learning Workshop (Oct 2018)</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Dedicated Section: Featured Legal SEO Projects -->
    <section class="section" id="legal-projects">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" />
              </svg>
            </span>
            <div>
              <h2>Legal SEO &amp; Law Firm Projects</h2>
              <p class="section-desc">Demonstrating specialized experience in legal service search optimization, personal injury lawyer targeting, and law firm website architecture.</p>
            </div>
          </div>

          <div class="projects-legal-grid">
            <!-- Legal Project 01: MB Injury Lawyers -->
            <article class="legal-project-card">
              <div class="legal-card-header">
                <span class="legal-badge">Personal Injury Law</span>
                <h3>MB Injury Lawyers</h3>
                <span class="legal-industry">Industry: Legal Services / Personal Injury Law</span>
              </div>
              <p class="legal-desc">
                A legal industry website project focused on establishing search visibility for high-intent personal injury search queries, practice area mapping, and local firm presence.
              </p>
              <div class="legal-details-block">
                <h4>Core Responsibilities &amp; Work:</h4>
                <ul>
                  <li>Legal practice-area keyword research (car accidents, personal injury claims).</li>
                  <li>Landing page content optimization &amp; practice area page architecture.</li>
                  <li>Local SEO optimization, NAP consistency, and legal business schema markup.</li>
                  <li>Technical crawlability audit and internal link structure refinement.</li>
                </ul>
              </div>
              <div class="legal-card-footer">
                <div class="tag-list">
                  <span class="tag">Legal SEO</span>
                  <span class="tag">Personal Injury</span>
                  <span class="tag">Practice Areas</span>
                  <span class="tag">Schema</span>
                </div>
                <div class="confidentiality-note">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
                  <span>Project performance data managed under client confidentiality guidelines.</span>
                </div>
              </div>
            </article>

            <!-- Legal Project 02: Evans Injury Lawyers -->
            <article class="legal-project-card">
              <div class="legal-card-header">
                <span class="legal-badge">Personal Injury Law</span>
                <h3>Evans Injury Lawyers</h3>
                <span class="legal-industry">Industry: Legal Services / Personal Injury Law</span>
              </div>
              <p class="legal-desc">
                A law firm website SEO optimization project targeting competitive location-based legal search queries, practice-area topical authority, and Google Business Profile alignment.
              </p>
              <div class="legal-details-block">
                <h4>Core Responsibilities &amp; Work:</h4>
                <ul>
                  <li>Location-targeted legal search keyword strategy and competitor gap analysis.</li>
                  <li>Attorney profile and legal service page metadata &amp; heading structure optimization.</li>
                  <li>Google Business Profile optimization and local citation alignment.</li>
                  <li>Search Console indexing health tracking and technical issue resolution.</li>
                </ul>
              </div>
              <div class="legal-card-footer">
                <div class="tag-list">
                  <span class="tag">Law Firm SEO</span>
                  <span class="tag">Local Legal SEO</span>
                  <span class="tag">GBP Management</span>
                  <span class="tag">GSC Monitoring</span>
                </div>
                <div class="confidentiality-note">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
                  <span>Project performance data managed under client confidentiality guidelines.</span>
                </div>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <!-- Selected SEO Case Studies Section -->
    <section class="section" id="case-studies">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z" />
              </svg>
            </span>
            <h2>Selected SEO Case Studies</h2>
          </div>

          <div class="case-studies-grid">
            <!-- Case Study 01 -->
            <article class="cs-card">
              <div class="cs-header">
                <span class="cs-category">01. Local SEO &amp; Google Business Profile</span>
                <h3>Multi-Account Local SEO &amp; Map Pack Scaling</h3>
              </div>
              <div class="cs-body">
                <p><strong>Overview:</strong> Executed Local SEO strategies across 1,500+ Google Business Profile client accounts across diverse service industries.</p>
                <div class="cs-pillars">
                  <span>GBP Optimization</span> &middot; <span>NAP Consistency</span> &middot; <span>Local Citations</span> &middot; <span>Review Strategy</span>
                </div>
                <ul class="cs-list">
                  <li><strong>Challenge:</strong> Standardizing local search visibility and map pack rankings across widespread client accounts.</li>
                  <li><strong>Strategy &amp; Execution:</strong> Systematic SOP development for profile verification, category optimization, GEO-targeted keywords, and citation alignment.</li>
                  <li><strong>Tools Used:</strong> Google Business Profile Manager, SEMrush Local, BrightLocal, Google Maps.</li>
                </ul>
              </div>
            </article>

            <!-- Case Study 02 -->
            <article class="cs-card">
              <div class="cs-header">
                <span class="cs-category">02. Technical SEO &amp; Organic Growth</span>
                <h3>Site Architecture &amp; Core Web Vitals Optimization</h3>
              </div>
              <div class="cs-body">
                <p><strong>Overview:</strong> Resolving technical bottlenecks, indexability issues, and speed metrics to recover and expand organic search performance.</p>
                <div class="cs-pillars">
                  <span>Crawl Health</span> &middot; <span>Core Web Vitals</span> &middot; <span>Schema Markup</span> &middot; <span>Internal Links</span>
                </div>
                <ul class="cs-list">
                  <li><strong>Challenge:</strong> Slow page load speeds, crawl errors, and missing structured data impacting SERP eligibility.</li>
                  <li><strong>Strategy &amp; Execution:</strong> Comprehensive Screaming Frog audits, image optimization, schema implementation, and GSC sitemap troubleshooting.</li>
                  <li><strong>Tools Used:</strong> Screaming Frog, PageSpeed Insights, Lighthouse, Google Search Console.</li>
                </ul>
              </div>
            </article>

            <!-- Case Study 03 -->
            <article class="cs-card">
              <div class="cs-header">
                <span class="cs-category">03. Legal SEO &amp; Law Firm Growth</span>
                <h3>Personal Injury Law Firm Search Optimization</h3>
              </div>
              <div class="cs-body">
                <p><strong>Overview:</strong> Targeted SEO execution for law firm websites (MB Injury Lawyers &amp; Evans Injury Lawyers) in highly competitive legal markets.</p>
                <div class="cs-pillars">
                  <span>Legal Keyword Research</span> &middot; <span>Practice-Area Pages</span> &middot; <span>Legal Schema</span>
                </div>
                <ul class="cs-list">
                  <li><strong>Challenge:</strong> Competing in personal injury law search results requiring high topical authority and clear local intent.</li>
                  <li><strong>Strategy &amp; Execution:</strong> Practice-area content structuring, location landing pages, attorney profile schema, and local NAP synchronization.</li>
                  <li><strong>Tools Used:</strong> Ahrefs, SEMrush, Google Search Console, WordPress.</li>
                </ul>
              </div>
            </article>

            <!-- Case Study 04 -->
            <article class="cs-card">
              <div class="cs-header">
                <span class="cs-category">04. AI SEO &amp; Search Innovation</span>
                <h3>AI-Powered Keyword Clustering &amp; GEO Strategy</h3>
              </div>
              <div class="cs-body">
                <p><strong>Overview:</strong> Implementing AI-assisted research, Custom GPTs, and Generative Engine Optimization (GEO) for modern search discovery.</p>
                <div class="cs-pillars">
                  <span>Custom GPTs</span> &middot; <span>AI Clustering</span> &middot; <span>GEO &amp; SGE Optimization</span>
                </div>
                <ul class="cs-list">
                  <li><strong>Challenge:</strong> Adapting traditional SEO workflows for fast AI search summaries and large-scale keyword clustering.</li>
                  <li><strong>Strategy &amp; Execution:</strong> Developing Custom GPT prompts for search intent classification, automated audit workflows, and structured content briefs.</li>
                  <li><strong>Tools Used:</strong> ChatGPT, Custom GPTs, Google AI Studio, DataForSEO.</li>
                </ul>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <!-- Tools & Technology Section -->
    <section class="section" id="tools">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z" />
              </svg>
            </span>
            <h2>Tools &amp; Technologies</h2>
          </div>

          <div class="tools-grid-4">
            <div class="tools-category-card">
              <h3>SEO Research &amp; Auditing</h3>
              <div class="tools-chip-list">
                <span class="tool-chip">Ahrefs</span>
                <span class="tool-chip">SEMrush</span>
                <span class="tool-chip">Screaming Frog</span>
                <span class="tool-chip">DataForSEO</span>
                <span class="tool-chip">Google Keyword Planner</span>
              </div>
            </div>

            <div class="tools-category-card">
              <h3>Analytics &amp; Performance</h3>
              <div class="tools-chip-list">
                <span class="tool-chip">Google Search Console</span>
                <span class="tool-chip">Google Analytics (GA4)</span>
                <span class="tool-chip">Google Tag Manager</span>
                <span class="tool-chip">PageSpeed Insights</span>
                <span class="tool-chip">GTmetrix</span>
              </div>
            </div>

            <div class="tools-category-card">
              <h3>Web &amp; CMS Platforms</h3>
              <div class="tools-chip-list">
                <span class="tool-chip">WordPress</span>
                <span class="tool-chip">Shopify</span>
                <span class="tool-chip">HTML5 / CSS3</span>
                <span class="tool-chip">W3C Standards</span>
              </div>
            </div>

            <div class="tools-category-card">
              <h3>AI &amp; SEO Automation</h3>
              <div class="tools-chip-list">
                <span class="tool-chip">ChatGPT</span>
                <span class="tool-chip">Custom GPTs</span>
                <span class="tool-chip">Google AI Studio</span>
                <span class="tool-chip">AI Audit Workflows</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- My SEO Process Section -->
    <section class="section" id="process">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <rect width="7" height="7" x="3" y="3" rx="1" />
                <rect width="7" height="7" x="14" y="3" rx="1" />
                <rect width="7" height="7" x="14" y="14" rx="1" />
                <rect width="7" height="7" x="3" y="14" rx="1" />
              </svg>
            </span>
            <h2>My SEO Strategy &amp; Execution Process</h2>
          </div>

          <div class="process-grid">
            <div class="process-line" aria-hidden="true"></div>

            <div class="process-step">
              <span class="step-num">01</span>
              <h3>Audit</h3>
              <p>Evaluate website structure, technical health, Core Web Vitals, search visibility, indexing, and existing SEO performance.</p>
            </div>

            <div class="process-step">
              <span class="step-num">02</span>
              <h3>Research</h3>
              <p>Conduct keyword research, search intent analysis, competitor gap identification, and local market opportunity mapping.</p>
            </div>

            <div class="process-step">
              <span class="step-num">03</span>
              <h3>Fix</h3>
              <p>Resolve technical SEO issues, crawlability bottlenecks, broken link structures, canonical errors, and sitemap errors.</p>
            </div>

            <div class="process-step">
              <span class="step-num">04</span>
              <h3>Optimize</h3>
              <p>Improve on-page content, metadata, internal link architecture, practice-area pages, schema markup, and search relevance.</p>
            </div>

            <div class="process-step">
              <span class="step-num">05</span>
              <h3>Scale</h3>
              <p>Expand organic visibility through content development, Local SEO, GBP optimization, citations, and authority building.</p>
            </div>

            <div class="process-step">
              <span class="step-num">06</span>
              <h3>Report</h3>
              <p>Monitor performance, track KPIs in GA4 and GSC, analyze ROI, and continuously refine SEO strategies.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Industries Served Section -->
    <section class="section" id="industries">
      <div class="container">
        <div class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M3 21h18M3 7v14M21 7v14M6 3h12v4H6z" />
              </svg>
            </span>
            <h2>Industries Served</h2>
          </div>

          <div class="industries-grid">
            <div class="industry-chip featured-ind">
              <span class="ind-star">&starf;</span>
              <span>Legal Services &amp; Personal Injury Law</span>
            </div>
            <div class="industry-chip">HVAC &amp; Home Services</div>
            <div class="industry-chip">Plumbing Services</div>
            <div class="industry-chip">Roofing Contractors</div>
            <div class="industry-chip">Tree &amp; Lawn Care Services</div>
            <div class="industry-chip">Garage &amp; Automotive Services</div>
            <div class="industry-chip">Real Estate &amp; Property</div>
            <div class="industry-chip">Transportation &amp; Taxi Services</div>
            <div class="industry-chip">Salons &amp; Beauty Services</div>
            <div class="industry-chip">E-Commerce &amp; Retail</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Education & Credentials Row -->
    <section class="section" id="credentials">
      <div class="container split-grid">
        <article class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M22 10 12 5 2 10l10 5 10-5Z" />
                <path d="M6 12v5c0 1.66 2.69 3 6 3s6-1.34 6-3v-5" />
              </svg>
            </span>
            <h2>Education &amp; Certifications</h2>
          </div>

          <div class="cred-stack">
            <div class="cred-tile">
              <span class="cred-eyebrow">Academic Degree</span>
              <h3>Master's in Computer Sciences (2018)</h3>
              <p>Superior University, Lahore, Pakistan</p>
            </div>

            <div class="cred-tile">
              <span class="cred-eyebrow">Completed Certifications</span>
              <div class="tag-list cred-tags">
                <span class="tag">Fundamentals of Digital Marketing (Google)</span>
                <span class="tag">Advance SEMrush SEO</span>
                <span class="tag">PPC Certification</span>
                <span class="tag">Shopify Fundamentals</span>
              </div>
            </div>
          </div>
        </article>

        <article class="glass-card reveal">
          <div class="card-header">
            <span class="card-title-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                <path d="M3 3v18h18" />
                <path d="m7 14 4-4 4 4 6-6" />
              </svg>
            </span>
            <h2>Verified Highlights &amp; Metrics</h2>
          </div>

          <div class="numbers-grid">
            <div class="number-tile">
              <span class="number-val" data-count="5" data-suffix="+">5+</span>
              <span class="number-label">Years SEO Experience</span>
            </div>
            <div class="number-tile">
              <span class="number-val" data-count="3" data-suffix="+">3+</span>
              <span class="number-label">Years Local SEO</span>
            </div>
            <div class="number-tile">
              <span class="number-val" data-count="1500" data-suffix="+">1,500+</span>
              <span class="number-label">GBP Accounts Supported</span>
            </div>
            <div class="number-tile">
              <span class="number-val" data-count="10" data-suffix="+">10+</span>
              <span class="number-label">SEO &amp; Audit Platforms</span>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- Contact Section -->
    <section class="section section-contact" id="contact">
      <div class="container">
        <div class="glass-card contact-card reveal">
          <div class="contact-globe" aria-hidden="true"></div>

          <div class="contact-intro">
            <div class="card-header">
              <span class="card-title-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
                  <path d="m22 2-7 20-4-9-9-4Z" />
                  <path d="M22 2 11 13" />
                </svg>
              </span>
              <h2>LET'S BUILD SOMETHING GREAT TOGETHER.</h2>
            </div>
            <p class="card-lead">
              I'm open to discussing SEO opportunities, remote positions, and collaborations where strategic search optimization can create measurable business value.
            </p>
            <button type="button" class="btn-primary" id="focus-contact-btn">
              <span>Send Message</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M5 12h14m-6-6 6 6-6 6" />
              </svg>
            </button>
          </div>

          <div class="contact-details">
            <div class="contact-item">
              <span class="info-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2" /><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" /></svg>
              </span>
              <div>
                <span class="info-label">Email</span>
                <a href="mailto:ahsan.seeker@gmail.com" class="info-value info-link">ahsan.seeker@gmail.com</a>
              </div>
            </div>

            <div class="contact-item">
              <span class="info-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.79 19.79 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92Z" /></svg>
              </span>
              <div>
                <span class="info-label">Mobile / WhatsApp</span>
                <a href="tel:+923331442880" class="info-value info-link">+92-333-1442880</a>
              </div>
            </div>

            <div class="contact-item">
              <span class="info-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="currentColor"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77Z" /></svg>
              </span>
              <div>
                <span class="info-label">LinkedIn</span>
                <a href="https://www.linkedin.com/in/ahsanamaan" target="_blank" rel="noopener noreferrer" class="info-value info-link">linkedin.com/in/ahsanamaan</a>
              </div>
            </div>

            <div class="contact-item">
              <span class="info-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z" /><circle cx="12" cy="10" r="3" /></svg>
              </span>
              <div>
                <span class="info-label">Location</span>
                <span class="info-value">Lahore, Punjab, Pakistan (Remote Available)</span>
              </div>
            </div>
          </div>

          <form class="contact-form" id="contact-form" novalidate>
            <div class="form-row">
              <input type="text" name="name" id="contact-name" placeholder="Your Name" required aria-label="Your Name" />
              <input type="email" name="email" id="contact-email" placeholder="Your Email" required aria-label="Your Email" />
            </div>
            <input type="text" name="subject" id="contact-subject" placeholder="Subject" required aria-label="Subject" />
            <textarea name="message" id="contact-message" rows="4" placeholder="Your Message" required aria-label="Your Message"></textarea>
            <button type="submit" class="btn-primary btn-full">
              <span>Send Message</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="m22 2-7 20-4-9-9-4Z" />
                <path d="M22 2 11 13" />
              </svg>
            </button>
          </form>
        </div>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="site-footer" id="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand-col">
          <a href="#home" class="brand footer-brand" aria-label="Ahsan Amaan Home">
            <span class="brand-mark small" aria-hidden="true">
              <svg viewBox="0 0 38 28" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M2.5 25L9.5 3L16.5 25M5.2 17.5H13.8M21.5 25L28.5 3L35.5 25M24.2 17.5H32.8" stroke="url(#footerBrandGrad)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" />
                <defs>
                  <linearGradient id="footerBrandGrad" x1="2" y1="3" x2="36" y2="25" gradientUnits="userSpaceOnUse">
                    <stop stop-color="#38f5ff" />
                    <stop offset="1" stop-color="#0ea5e9" />
                  </linearGradient>
                </defs>
              </svg>
            </span>
            <span class="brand-name">Ahsan Amaan</span>
          </a>
          <p class="footer-tagline">
            SEO &amp; Local Search Strategist specializing in Technical SEO, Local Search, Legal SEO, and AI Search Optimization.
          </p>
        </div>

        <div class="footer-col">
          <h3 class="footer-heading">Navigation</h3>
          <nav class="footer-link-list" aria-label="Footer navigation">
            <a href="#home">Home</a>
            <a href="#about">About Me</a>
            <a href="#expertise">Specializations</a>
            <a href="#experience">Experience</a>
          </nav>
        </div>

        <div class="footer-col">
          <h3 class="footer-heading">Explore</h3>
          <nav class="footer-link-list" aria-label="Explore links">
            <a href="#legal-projects">Legal SEO Projects</a>
            <a href="#case-studies">Case Studies</a>
            <a href="#process">SEO Process</a>
            <a href="#tools">Tools Stack</a>
          </nav>
        </div>

        <div class="footer-col">
          <h3 class="footer-heading">Get in Touch</h3>
          <ul class="footer-contact-list">
            <li><a href="mailto:ahsan.seeker@gmail.com">ahsan.seeker@gmail.com</a></li>
            <li><a href="tel:+923331442880">+92-333-1442880</a></li>
            <li><span>Lahore, Punjab, Pakistan</span></li>
            <li class="availability-green">
              <span class="pulse-dot small" aria-hidden="true"></span>
              <span>Open to Remote Roles</span>
            </li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <p class="copyright">&copy; 2026 Ahsan Amaan. All rights reserved.</p>
        <div class="footer-bottom-right">
          <button type="button" class="scroll-top-btn" id="scroll-top-btn" aria-label="Scroll to top">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M12 19V5m-6 6 6-6 6 6" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  </footer>

  <!-- Toast notification -->
  <div class="toast" id="toast" role="status" aria-live="polite" hidden></div>

  <script src="script.js" defer></script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Updated index.html created successfully.")
