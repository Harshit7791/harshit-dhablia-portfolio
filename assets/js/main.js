/**
 * Harshit Dhablia — Personal Developer Portfolio
 * Client-side utilities: Mobile navigation, contribution filtering, working contact handler.
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Navigation Toggle
  const mobileBtn = document.getElementById('mobile-menu-btn');
  const mobileDrawer = document.getElementById('mobile-nav-drawer');

  if (mobileBtn && mobileDrawer) {
    mobileBtn.addEventListener('click', () => {
      const isOpen = mobileDrawer.classList.toggle('open');
      mobileBtn.setAttribute('aria-expanded', isOpen);
      const icon = mobileBtn.querySelector('svg');
      if (icon) {
        if (isOpen) {
          icon.innerHTML = '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>';
        } else {
          icon.innerHTML = '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>';
        }
      }
    });
  }

  // 2. Contributions Filter and Search
  const searchInput = document.getElementById('pr-search-input');
  const filterPills = document.querySelectorAll('.filter-pill');
  const taskCards = document.querySelectorAll('.task-card');

  if (taskCards.length > 0 && (searchInput || filterPills.length > 0)) {
    let currentCategory = 'all';
    let currentSearchTerm = '';

    function applyFilter() {
      let visibleCount = 0;
      taskCards.forEach(card => {
        const text = (card.innerText || '').toLowerCase();
        const category = (card.getAttribute('data-category') || '').toLowerCase();
        
        const matchesCategory = currentCategory === 'all' || category.includes(currentCategory.toLowerCase());
        const matchesSearch = !currentSearchTerm || text.includes(currentSearchTerm);

        if (matchesCategory && matchesSearch) {
          card.style.display = 'block';
          visibleCount++;
        } else {
          card.style.display = 'none';
        }
      });

      const countDisplay = document.getElementById('visible-pr-count');
      if (countDisplay) {
        countDisplay.textContent = visibleCount;
      }

      const noResultsMsg = document.getElementById('no-tasks-message');
      if (noResultsMsg) {
        noResultsMsg.style.display = visibleCount === 0 ? 'block' : 'none';
      }
    }

    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        currentSearchTerm = e.target.value.trim().toLowerCase();
        applyFilter();
      });
    }

    filterPills.forEach(pill => {
      pill.addEventListener('click', () => {
        filterPills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        currentCategory = pill.getAttribute('data-filter') || 'all';
        applyFilter();
      });
    });
  }

  // 3. Direct Working Contact Form Handler
  const contactForm = document.getElementById('portfolio-contact-form');
  const statusMsg = document.getElementById('form-status-msg');
  const submitBtn = document.getElementById('contact-submit-btn');

  if (contactForm) {
    let isSubmitting = false;
    const defaultBtnHtml = submitBtn ? submitBtn.innerHTML : 'Send Message';
    const fields = [
      { input: document.getElementById('contact-name'), error: document.getElementById('error-name'), label: 'Your Name', max: 100 },
      { input: document.getElementById('contact-email'), error: document.getElementById('error-email'), label: 'Your Email Address', max: 150 },
      { input: document.getElementById('contact-subject'), error: document.getElementById('error-subject'), label: 'Subject', max: 150 },
      { input: document.getElementById('contact-message'), error: document.getElementById('error-message'), label: 'Message', max: 3000 }
    ];

    function setFieldError(field, msg) {
      if (!field.input) return;
      if (msg) {
        field.input.classList.add('is-invalid');
        field.input.setAttribute('aria-invalid', 'true');
        if (field.error) {
          field.error.textContent = msg;
          field.error.style.display = 'block';
        }
      } else {
        field.input.classList.remove('is-invalid');
        field.input.removeAttribute('aria-invalid');
        if (field.error) {
          field.error.textContent = '';
          field.error.style.display = 'none';
        }
      }
    }

    fields.forEach(field => {
      if (field.input) {
        field.input.addEventListener('input', () => setFieldError(field, ''));
      }
    });

    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (isSubmitting) return;

      // Honeypot spam check
      const honeyInput = document.getElementById('contact-honey');
      if (honeyInput && honeyInput.value.trim() !== '') {
        return;
      }

      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
      let firstInvalid = null;

      fields.forEach(field => setFieldError(field, ''));

      const nameVal = fields[0].input ? fields[0].input.value.trim() : '';
      const emailVal = fields[1].input ? fields[1].input.value.trim() : '';
      const subjectVal = fields[2].input ? fields[2].input.value.trim() : '';
      const messageVal = fields[3].input ? fields[3].input.value.trim() : '';

      if (!nameVal) {
        setFieldError(fields[0], 'Please enter your name.');
        firstInvalid = firstInvalid || fields[0].input;
      } else if (nameVal.length > fields[0].max) {
        setFieldError(fields[0], `Name must be ${fields[0].max} characters or fewer.`);
        firstInvalid = firstInvalid || fields[0].input;
      }

      if (!emailVal) {
        setFieldError(fields[1], 'Please enter your email address.');
        firstInvalid = firstInvalid || fields[1].input;
      } else if (emailVal.length > fields[1].max || !emailRegex.test(emailVal)) {
        setFieldError(fields[1], 'Please enter a valid email address (e.g. alex@example.com).');
        firstInvalid = firstInvalid || fields[1].input;
      }

      if (!subjectVal) {
        setFieldError(fields[2], 'Please enter a subject.');
        firstInvalid = firstInvalid || fields[2].input;
      } else if (subjectVal.length > fields[2].max) {
        setFieldError(fields[2], `Subject must be ${fields[2].max} characters or fewer.`);
        firstInvalid = firstInvalid || fields[2].input;
      }

      if (!messageVal) {
        setFieldError(fields[3], 'Please enter your message.');
        firstInvalid = firstInvalid || fields[3].input;
      } else if (messageVal.length > fields[3].max) {
        setFieldError(fields[3], `Message must be ${fields[3].max} characters or fewer.`);
        firstInvalid = firstInvalid || fields[3].input;
      }

      if (firstInvalid) {
        if (statusMsg) {
          statusMsg.className = 'status-message status-error';
          statusMsg.style.display = 'block';
          statusMsg.textContent = 'Please correct the highlighted fields before sending.';
        }
        firstInvalid.focus();
        return;
      }

      // Show loading state & prevent duplicate submission
      isSubmitting = true;
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.setAttribute('aria-busy', 'true');
        submitBtn.textContent = 'Sending Message...';
      }

      if (statusMsg) {
        statusMsg.className = 'status-message';
        statusMsg.style.display = 'none';
        statusMsg.textContent = '';
      }

      try {
        // Submit to FormSubmit AJAX endpoint targeting harshitdhablia777@gmail.com
        // FormSubmit sends from its authenticated sender and sets Reply-To to the visitor's email
        const response = await fetch('https://formsubmit.co/ajax/harshitdhablia777@gmail.com', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          },
          body: JSON.stringify({
            name: nameVal,
            email: emailVal,
            _replyto: emailVal,
            _subject: `[Portfolio Contact] ${subjectVal}`,
            subject: subjectVal,
            message: messageVal,
            _template: 'table',
            _captcha: 'false'
          })
        });

        let data = {};
        try {
          data = await response.json();
        } catch (parseErr) {
          data = {};
        }

        const isSuccess = response.ok && (data.success === 'true' || data.success === true);
        if (isSuccess) {
          if (statusMsg) {
            statusMsg.className = 'status-message status-success';
            statusMsg.style.display = 'block';
            statusMsg.textContent = 'Thank you for reaching out! Your message has been submitted successfully.';
          }
          contactForm.reset();
        } else {
          const providerMsg = typeof data.message === 'string' && data.message.trim()
            ? data.message.trim()
            : 'The email service could not process your message right now.';
          throw new Error(providerMsg);
        }
      } catch (err) {
        // Preserve entered values so the visitor can retry or use direct email
        if (statusMsg) {
          statusMsg.className = 'status-message status-error';
          statusMsg.style.display = 'block';
          const reason = err && err.message ? err.message : 'Network error while contacting the email service.';
          statusMsg.textContent = `Unable to send message: ${reason} Your form entries have been preserved — please retry or email harshitdhablia777@gmail.com directly.`;
        }
      } finally {
        isSubmitting = false;
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.removeAttribute('aria-busy');
          submitBtn.innerHTML = defaultBtnHtml;
        }
      }
    });
  }

  // 4. Copy Email to Clipboard Helper
  const copyEmailBtn = document.getElementById('copy-email-btn');
  if (copyEmailBtn) {
    copyEmailBtn.addEventListener('click', () => {
      const email = 'harshitdhablia777@gmail.com';
      navigator.clipboard.writeText(email).then(() => {
        const originalText = copyEmailBtn.innerText;
        copyEmailBtn.innerText = 'Email Copied!';
        setTimeout(() => {
          copyEmailBtn.innerText = originalText;
        }, 2000);
      }).catch(err => {
        console.error('Failed to copy: ', err);
      });
    });
  }

  // 5. Interactive Developer Terminal & Code Runner Widget
  const termTabs = document.querySelectorAll('.term-tab');
  const termPanes = document.querySelectorAll('.term-pane');
  const termScreen = document.getElementById('term-screen');
  const termForm = document.getElementById('term-form');
  const termInput = document.getElementById('term-input');
  const cmdPills = document.querySelectorAll('.cmd-pill');
  const runCodeBtn = document.getElementById('run-code-btn');
  const codeOutputBox = document.getElementById('code-output-box');

  // Tab Switching
  if (termTabs.length > 0) {
    termTabs.forEach(tab => {
      tab.addEventListener('click', () => {
        const targetTab = tab.getAttribute('data-tab');
        termTabs.forEach(t => t.classList.remove('active'));
        termPanes.forEach(p => p.classList.remove('active'));

        tab.classList.add('active');
        const activePane = document.getElementById(`pane-${targetTab}`);
        if (activePane) {
          activePane.classList.add('active');
        }
      });
    });
  }

  // Command Execution in Terminal Screen
  function runTerminalCommand(rawCmd) {
    if (!termScreen) return;
    const cmd = (rawCmd || '').trim().toLowerCase();
    if (!cmd) return;

    if (cmd === 'clear') {
      termScreen.innerHTML = `
        <div class="term-line" style="color: #94a3b8; font-size: 0.75rem; margin-bottom: 0.5rem;">
          Harshit Dhablia Interactive CLI &bull; v1.0.0<br>
          Type <span class="term-highlight">help</span> or click the quick commands below:
        </div>
      `;
      if (termInput) termInput.value = '';
      return;
    }

    // Append Command Line
    const cmdDiv = document.createElement('div');
    cmdDiv.className = 'term-line';
    cmdDiv.innerHTML = `<span class="term-prompt">visitor@portfolio:~$</span> <span class="term-cmd">${escapeHtml(cmd)}</span>`;
    termScreen.appendChild(cmdDiv);

    // Compute Output
    const outDiv = document.createElement('div');
    outDiv.className = 'term-output';

    switch (cmd) {
      case 'help':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">Available Commands:</div>
          &bull; <span class="term-highlight">skills</span> &mdash; Verified programming languages &amp; dev tools<br>
          &bull; <span class="term-highlight">projects</span> &mdash; 3 Live full-stack AI web applications<br>
          &bull; <span class="term-highlight">contributions</span> &mdash; 10 S&amp;AI open-source PR records<br>
          &bull; <span class="term-highlight">about</span> &mdash; Developer bio &amp; background<br>
          &bull; <span class="term-highlight">education</span> &mdash; Newton School of Technology milestones<br>
          &bull; <span class="term-highlight">contact</span> &mdash; Direct email and official links<br>
          &bull; <span class="term-highlight">whoami</span> &mdash; Active visitor session<br>
          &bull; <span class="term-highlight">clear</span> &mdash; Reset the terminal console
        `;
        break;

      case 'skills':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">Verified Technical Skills:</div>
          &bull; <strong style="color: #f1f5f9;">Python</strong> &mdash; Learning / practicing (CLI tooling &amp; scripts)<br>
          &bull; <strong style="color: #f1f5f9;">HTML &amp; CSS</strong> &mdash; Learning / practicing (Semantic web &amp; layouts)<br>
          &bull; <strong style="color: #f1f5f9;">VS Code</strong> &mdash; Learning / practicing (IDE tooling &amp; workflow)<br>
          &bull; <strong style="color: #f1f5f9;">Git &amp; GitHub</strong> &mdash; Used in a project (Version control &amp; PRs)<br>
          &bull; <a href="skills/index.html" style="color: #38bdf8; text-decoration: underline;">&rarr; Open complete Skills page</a>
        `;
        break;

      case 'projects':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">Featured AI &amp; Web Projects:</div>
          1. <strong style="color: #34d399;">LLM Pipeline</strong> &mdash; Interactive visual prompt engineering canvas (<a href="https://llm-flow-visualizer.vercel.app/" target="_blank" style="color: #38bdf8;">Live App</a>)<br>
          2. <strong style="color: #34d399;">LLM Playground</strong> &mdash; Multi-provider model testing arena (<a href="https://llm-nexus-playground.vercel.app/" target="_blank" style="color: #38bdf8;">Live App</a>)<br>
          3. <strong style="color: #34d399;">Perplexity Explorer</strong> &mdash; AI search with live citation index (<a href="https://perplexo-ai.vercel.app/" target="_blank" style="color: #38bdf8;">Live App</a>)<br>
          &bull; <a href="projects/index.html" style="color: #38bdf8; text-decoration: underline;">&rarr; Open full Projects page</a>
        `;
        break;

      case 'contributions':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">S&amp;AI Open-Source Contributions:</div>
          &bull; Repository: <strong style="color: #f1f5f9;">S-AI-Projects/bash</strong><br>
          &bull; Tasks: <span style="color: #34d399;">10 Verified Tasks</span> (R05-T051 through R05-T060 &bull; PRs #92&ndash;#102)<br>
          &bull; Focus Areas: Bats testing suites, CLI flag handling, Ruff linting<br>
          &bull; Upstream Status: <span style="color: #38bdf8; font-weight: 700;">Open</span> (academic review in progress)<br>
          &bull; <a href="contributions/index.html" style="color: #38bdf8; text-decoration: underline;">&rarr; View all 10 detailed contribution records</a>
        `;
        break;

      case 'about':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">About Harshit Dhablia:</div>
          1st-year B.Tech Computer Science &amp; Engineering (AI &amp; ML) student at Newton School of Technology (joined August 2026, graduating 2030). Dedicated to computational fundamentals, AI engineering, and building software that solves genuine problems.
        `;
        break;

      case 'education':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">Education &amp; Milestones:</div>
          &bull; <strong style="color: #f1f5f9;">Newton School of Technology</strong> &mdash; B.Tech CSE (AI &amp; ML), 2026&ndash;2030<br>
          &bull; <strong style="color: #f1f5f9;">Hackathon Project:</strong> Landslide Early Warning &amp; Disaster Resilience Model<br>
          &bull; <strong style="color: #f1f5f9;">Open-Source Milestone:</strong> 10 PRs engineered for academic assessment
        `;
        break;

      case 'contact':
        outDiv.innerHTML = `
          <div style="color: #38bdf8; font-weight: 700; margin-bottom: 0.25rem;">Contact &amp; Profiles:</div>
          &bull; Email: <a href="mailto:harshitdhablia777@gmail.com" style="color: #38bdf8;">harshitdhablia777@gmail.com</a><br>
          &bull; LinkedIn: <a href="https://www.linkedin.com/in/harshit-dhablia-49512236b/" target="_blank" style="color: #38bdf8;">linkedin.com/in/harshit-dhablia-49512236b</a><br>
          &bull; GitHub: <a href="https://github.com/Harshit7791" target="_blank" style="color: #38bdf8;">github.com/Harshit7791</a>
        `;
        break;

      case 'whoami':
        outDiv.innerHTML = `visitor@portfolio (Welcome! Exploring Harshit Dhablia's developer workspace)`;
        break;

      case 'date':
        outDiv.innerHTML = new Date().toString();
        break;

      default:
        outDiv.innerHTML = `command not found: "${escapeHtml(cmd)}". Type <span class="term-highlight">help</span> for available commands.`;
        break;
    }

    termScreen.appendChild(outDiv);
    termScreen.scrollTop = termScreen.scrollHeight;
    if (termInput) termInput.value = '';
  }

  function escapeHtml(str) {
    return str.replace(/[&<>'"]/g, 
      tag => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[tag] || tag)
    );
  }

  // Quick Command Pills Click Handler
  if (cmdPills.length > 0) {
    cmdPills.forEach(pill => {
      pill.addEventListener('click', () => {
        const cmd = pill.getAttribute('data-cmd');
        runTerminalCommand(cmd);
      });
    });
  }

  // Terminal Form Submit Handler
  if (termForm && termInput) {
    termForm.addEventListener('submit', (e) => {
      e.preventDefault();
      runTerminalCommand(termInput.value);
    });
  }

  // Interactive Code Runner Handler
  if (runCodeBtn && codeOutputBox) {
    runCodeBtn.addEventListener('click', () => {
      runCodeBtn.disabled = true;
      runCodeBtn.innerHTML = `
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="animation: spin 1s linear infinite;"><circle cx="12" cy="12" r="10" stroke-opacity="0.25"></circle><path d="M12 2a10 10 0 0 1 10 10" stroke-linecap="round"></path></svg>
        Running...
      `;

      codeOutputBox.innerHTML = `<span style="color: #94a3b8;">[executing developer.py in Python 3.12 environment...]</span>`;

      setTimeout(() => {
        runCodeBtn.disabled = false;
        runCodeBtn.innerHTML = `
          <svg width="14" height="14" fill="currentColor" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
          Run Code
        `;

        const executionTime = (Math.random() * 0.02 + 0.03).toFixed(3);
        codeOutputBox.innerHTML = `
          <div style="color: #34d399; font-weight: 700; margin-bottom: 0.2rem;">[stdout] Process Succeeded:</div>
          <div style="color: #f8fafc; font-weight: 600;">Harshit Dhablia &bull; Build software &amp; launch tech startup 🚀</div>
          <div style="color: #cbd5e1; font-size: 0.775rem; margin-top: 0.35rem;">
            Role: 1st Year B.Tech CSE (AI &amp; ML) @ Newton School of Technology<br>
            Verified Stack: Python &bull; HTML &bull; CSS &bull; VS Code &bull; Git/GitHub<br>
            Contributions: 10 Open-Source PRs (S-AI-Projects/bash)<br>
            <span style="color: #38bdf8;">&gt;&gt;&gt; exit code 0 (execution time: ${executionTime}s)</span>
          </div>
        `;
      }, 350);
    });
  }

  // =========================================================================
  // Global Light/Dark Theme Switcher & Persistence
  // =========================================================================
  const themeToggleBtns = document.querySelectorAll('.theme-toggle-btn');
  const themeLabels = document.querySelectorAll('.theme-toggle-label');

  function getActiveTheme() {
    return document.documentElement.getAttribute('data-theme') || 'light';
  }

  function syncThemeUI(theme) {
    const isDark = theme === 'dark';
    const labelText = isDark ? 'Switch to light mode' : 'Switch to dark mode';

    themeToggleBtns.forEach(btn => {
      btn.setAttribute('aria-label', labelText);
      btn.setAttribute('title', labelText);
    });

    themeLabels.forEach(lbl => {
      lbl.textContent = isDark ? 'Light Mode' : 'Dark Mode';
    });
  }

  function applyThemeMode(theme, persist = true) {
    document.documentElement.setAttribute('data-theme', theme);
    if (persist) {
      try {
        localStorage.setItem('portfolio-theme', theme);
      } catch (err) {
        console.warn('LocalStorage unavailable for theme persistence:', err);
      }
    }
    syncThemeUI(theme);
  }

  // Bind click listener to all theme toggle buttons across the DOM
  themeToggleBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const current = getActiveTheme();
      const nextTheme = current === 'dark' ? 'light' : 'dark';
      applyThemeMode(nextTheme, true);
    });
  });

  // Listen to OS system preference changes (if user hasn't explicitly set localStorage)
  try {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
    mediaQuery.addEventListener('change', (e) => {
      try {
        if (!localStorage.getItem('portfolio-theme')) {
          applyThemeMode(e.matches ? 'dark' : 'light', false);
        }
      } catch (err) {}
    });
  } catch (err) {}

  // Sync initial labels and attributes on load
  syncThemeUI(getActiveTheme());
});
