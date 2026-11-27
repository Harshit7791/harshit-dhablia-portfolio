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
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      const nameInput = document.getElementById('contact-name');
      const emailInput = document.getElementById('contact-email');
      const subjectInput = document.getElementById('contact-subject');
      const messageInput = document.getElementById('contact-message');

      const name = nameInput ? nameInput.value.trim() : '';
      const email = emailInput ? emailInput.value.trim() : '';
      const subject = subjectInput ? subjectInput.value.trim() : 'Portfolio Contact Inquiry';
      const message = messageInput ? messageInput.value.trim() : '';

      if (!name || !email || !message) {
        if (statusMsg) {
          statusMsg.className = 'status-message status-error';
          statusMsg.style.display = 'block';
          statusMsg.textContent = 'Please fill out all required fields (Name, Email, Message).';
        }
        return;
      }

      // Show sending state
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = 'Sending Message... <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v4m0 8v4m-8-8h4m8 0h4"/></svg>';
      }

      if (statusMsg) {
        statusMsg.className = 'status-message status-info';
        statusMsg.style.display = 'none';
      }

      try {
        // Direct AJAX dispatch to FormSubmit backend
        const response = await fetch('https://formsubmit.co/ajax/harshitdhablia777@gmail.com', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          },
          body: JSON.stringify({
            name: name,
            email: email,
            _replyto: email,
            _subject: `[Portfolio Contact] ${subject} - from ${name}`,
            message: message
          })
        });

        const data = await response.json();

        if (response.ok && data.success === 'true') {
          if (statusMsg) {
            statusMsg.className = 'status-message status-success';
            statusMsg.style.display = 'block';
            statusMsg.innerHTML = `<strong>Message Sent!</strong> Thank you ${name}, your email was delivered directly to Harshit's inbox.`;
          }
          contactForm.reset();
        } else {
          throw new Error('API submission returned an unexpected status.');
        }
      } catch (err) {
        console.warn('Direct API submission error, falling back to mail client:', err);
        // Fallback: Open mailto directly so visitor's message is never lost
        const bodyText = `From: ${name} (${email})\n\n${message}`;
        const mailtoUrl = `mailto:harshitdhablia777@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(bodyText)}`;
        
        if (statusMsg) {
          statusMsg.className = 'status-message status-success';
          statusMsg.style.display = 'block';
          statusMsg.innerHTML = `Opening your email client to send directly to <strong>harshitdhablia777@gmail.com</strong>...`;
        }

        window.location.href = mailtoUrl;
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = 'Send Message <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"/></svg>';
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
});
