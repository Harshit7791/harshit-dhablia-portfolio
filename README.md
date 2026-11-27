# Harshit Dhablia — Personal Developer Portfolio

Professional developer portfolio website for **Harshit Dhablia**, a first-year Computer Science and Engineering (AI & ML) student at Newton School of Technology (NST).

Designed and structured to satisfy both professional industry standards for recruiters/founders and the academic assessment rubric.

---

## 🌟 Portfolio Architecture

The website contains **exactly six dedicated pages**, adhering strictly to the required multi-page structure and clean routing:

| Section # | Page Name | Route / Path | Primary Content |
| :--- | :--- | :--- | :--- |
| **01** | **About Me** | `/` (`index.html`) | Personal introduction, academic background, technical focus, and primary navigation CTAs. |
| **02** | **Skills** | `/skills` (`skills/index.html`) | Categorized skills (Python, HTML, CSS, Git/GitHub) with verified public source links and stated proficiency levels. |
| **03** | **S&AI Open-Source Contributions** | `/contributions` (`contributions/index.html`) | All 10 verified pull requests on `S-AI-Projects/bash` (R05-T051 to R05-T060) with problem context, diffs, rationale, and test validation. |
| **04** | **Projects** | `/projects` (`projects/index.html`) | In-depth documentation of three live web apps: LLM Pipeline, LLM Playground, and Perplexity Explorer with live links and repository references. |
| **05** | **Education & Achievements** | `/education-achievements` (`education-achievements/index.html`) | Academic journey at Newton School of Technology and a descriptive review of the collaborative landslide monitoring hackathon project. |
| **06** | **Contact** | `/contact` (`contact/index.html`) | Direct email, LinkedIn, GitHub, and interactive email launcher. |

---

## 🔬 S&AI Open-Source Contributions (All 10 Verified Tasks)

Official Upstream Repository: [github.com/S-AI-Projects/bash](https://github.com/S-AI-Projects/bash)  
Author Profile: [github.com/Harshit7791](https://github.com/Harshit7791)  
Verified Status: **All 10 Pull Requests are currently Open under active review.**

| Task ID | Exercise / File | Official PR Link | Status | Key Focus |
| :--- | :--- | :--- | :--- | :--- |
| **R05-T051** | `knapsack` | [PR #92](https://github.com/S-AI-Projects/bash/pull/92) | Open | Resolved unexplained exclusion of canonical `no items` test case. |
| **R05-T052** | `grep` | [PR #93](https://github.com/S-AI-Projects/bash/pull/93) | Open | Created missing `.meta/template.j2` with test fixtures and teardown. |
| **R05-T053** | `ocr-numbers` | [PR #94](https://github.com/S-AI-Projects/bash/pull/94) | Open | Mutation testing analysis; added 2-line test case to kill surviving mutant. |
| **R05-T054** | `diamond` | [PR #95](https://github.com/S-AI-Projects/bash/pull/95) | Open | Refactored `example.sh` to comply with Google Shell Style Guide & ShellCheck. |
| **R05-T055** | `prime-factors` | [PR #96](https://github.com/S-AI-Projects/bash/pull/96) | Open | Halved trial division search space by skipping even divisors after 2. |
| **R05-T056** | `matching-brackets` | [PR #98](https://github.com/S-AI-Projects/bash/pull/98) | Open | Authored approaches for array stack ($O(n)$) and parameter expansion. |
| **R05-T057** | `acronym` | [PR #99](https://github.com/S-AI-Projects/bash/pull/99) | Open | Documented pathname expansion (globbing) hazards and `set -f` safe handling. |
| **R05-T058** | `resistor-color-trio`| [PR #100](https://github.com/S-AI-Projects/bash/pull/100) | Open | Added missing `control_flow_loops` topic to `config.json`. |
| **R05-T059** | `bin/generate_tests` | [PR #101](https://github.com/S-AI-Projects/bash/pull/101) | Open | Wrapped missing problem specs in friendly error handling; fixed `ruff` warning. |
| **R05-T060** | `piecing-it-together`| [PR #102](https://github.com/S-AI-Projects/bash/pull/102) | Open | Ported and fully implemented missing deduction exercise (+1,173 lines). |

---

## 💻 Featured Projects

1. **LLM Pipeline (LLM LAB)**
   - **Live App:** [llm-flow-visualizer.vercel.app](https://llm-flow-visualizer.vercel.app/)
   - **Repository:** [Harshit7791/LLM---PIPELINE](https://github.com/Harshit7791/LLM---PIPELINE)
   - **Description:** Client-side visualizer demystifying how text flows through tokenization, vector embeddings, self-attention matrices, and autoregressive decoding.

2. **LLM Playground (NEXUS AI LAB)**
   - **Live App:** [llm-nexus-playground.vercel.app](https://llm-nexus-playground.vercel.app/)
   - **Repository:** [Harshit7791/LLM---PLAYGROUND](https://github.com/Harshit7791/LLM---PLAYGROUND)
   - **Description:** Unified experimentation console featuring parameter sliders, side-by-side model comparison, prompt template library, and tier pricing calculators.

3. **Perplexity Explorer (Perplexity Studio)**
   - **Live App:** [perplexo-ai.vercel.app](https://perplexo-ai.vercel.app/)
   - **Repository:** [Harshit7791/Perplexity-Explorer](https://github.com/Harshit7791/Perplexity-Explorer)
   - **Description:** Neural language model observatory illustrating per-token probabilities, cross-entropy loss, cumulative perplexity metrics, and temperature scaling effects.

---

## 🚀 Running Locally

You can preview the website locally using standard development servers:

```bash
# Option 1: Using Node.js / npx serve
npx serve .

# Option 2: Using Python built-in HTTP server
python3 -m http.server 3000

# Option 3: Run QA tests
npm test
```

---

## 🌐 Deployment Configuration

- **Vercel:** Fully configured with `vercel.json` providing clean URLs and instant rewrites for all 6 pages.
- **Netlify / Cloudflare Pages:** Configured via `_redirects`.
- **GitHub Pages:** Directory-based (`<section>/index.html`) and direct root files (`<section>.html`) ensure fallback compatibility on any static file server.
