/**
 * Portfolio QA Validation Test Suite
 * Checks all rubric requirements, links, task IDs, headings, and styling assets.
 */

const fs = require('fs');
const path = require('path');

const rootDir = path.resolve(__dirname, '..');

let totalTests = 0;
let passedTests = 0;
let failedTests = 0;

function assert(condition, message) {
  totalTests++;
  if (condition) {
    passedTests++;
    console.log(`  ✓ ${message}`);
  } else {
    failedTests++;
    console.error(`  ✗ FAIL: ${message}`);
  }
}

console.log('====================================================');
console.log('Running QA Validation for Harshit Dhablia Portfolio');
console.log('====================================================\n');

// 1. Check Required Files Exist
console.log('1. Checking file existence:');
const requiredFiles = [
  'index.html',
  'skills/index.html',
  'skills.html',
  'contributions/index.html',
  'contributions.html',
  'projects/index.html',
  'projects.html',
  'education-achievements/index.html',
  'education-achievements.html',
  'contact/index.html',
  'contact.html',
  'assets/css/style.css',
  'assets/js/main.js',
  'vercel.json',
  '_redirects',
  'package.json'
];

requiredFiles.forEach(file => {
  const filePath = path.join(rootDir, file);
  assert(fs.existsSync(filePath), `File exists: ${file}`);
});

// 2. Validate Homepage Branding & Content
console.log('\n2. Validating Homepage Branding & Content:');
const indexHtml = fs.readFileSync(path.join(rootDir, 'index.html'), 'utf-8');
assert(indexHtml.includes('<title>Harshit Dhablia — Portfolio</title>'), 'Title is exact: Harshit Dhablia — Portfolio');
assert(indexHtml.includes('HARSHIT DHABLIA'), 'Hero heading contains: HARSHIT DHABLIA');
assert(indexHtml.includes('Computer Science Student &amp; Developer') || indexHtml.includes('Computer Science Student & Developer'), 'Subtitle contains: Computer Science Student & Developer');
assert(!indexHtml.includes('S&AI Project Portfolio'), 'Never uses "S&AI Project Portfolio" as website branding');
assert(indexHtml.includes('Newton School of Technology'), 'Mentions Newton School of Technology');
assert(indexHtml.includes('August 2026'), 'Mentions join date August 2026');
assert(indexHtml.includes('2030'), 'Mentions expected graduation 2030');
assert(!indexHtml.toLowerCase().includes('instagram'), 'Does not contain Instagram');

// 3. Validate Skills Page
console.log('\n3. Validating Skills Page:');
const skillsHtml = fs.readFileSync(path.join(rootDir, 'skills/index.html'), 'utf-8');
assert(skillsHtml.includes('Python'), 'Skills page includes Python');
assert(skillsHtml.includes('Learning / Practicing'), 'Skills page includes Learning / Practicing status');
assert(skillsHtml.includes('HTML'), 'Skills page includes HTML');
assert(skillsHtml.includes('CSS'), 'Skills page includes CSS');
assert(skillsHtml.includes('VS Code'), 'Skills page includes newly added VS Code skill');
assert(skillsHtml.includes('Git &amp; GitHub') || skillsHtml.includes('Git & GitHub'), 'Skills page includes Git & GitHub');
assert(skillsHtml.includes('Used in a Project'), 'Git & GitHub has "Used in a Project" status');
assert(!skillsHtml.toLowerCase().includes('react'), 'Does not claim unverified React skill');
assert(!skillsHtml.toLowerCase().includes('c++'), 'Does not claim unverified C++ skill');
assert(!skillsHtml.toLowerCase().includes('sql'), 'Does not claim unverified SQL skill');

// 4. Validate S&AI Contributions Page (All 10 Tasks)
console.log('\n4. Validating Contributions Page:');
const contribHtml = fs.readFileSync(path.join(rootDir, 'contributions/index.html'), 'utf-8');
const requiredTasks = [
  { id: 'R05-T051', pr: 'https://github.com/S-AI-Projects/bash/pull/92' },
  { id: 'R05-T052', pr: 'https://github.com/S-AI-Projects/bash/pull/93' },
  { id: 'R05-T053', pr: 'https://github.com/S-AI-Projects/bash/pull/94' },
  { id: 'R05-T054', pr: 'https://github.com/S-AI-Projects/bash/pull/95' },
  { id: 'R05-T055', pr: 'https://github.com/S-AI-Projects/bash/pull/96' },
  { id: 'R05-T056', pr: 'https://github.com/S-AI-Projects/bash/pull/98' },
  { id: 'R05-T057', pr: 'https://github.com/S-AI-Projects/bash/pull/99' },
  { id: 'R05-T058', pr: 'https://github.com/S-AI-Projects/bash/pull/100' },
  { id: 'R05-T059', pr: 'https://github.com/S-AI-Projects/bash/pull/101' },
  { id: 'R05-T060', pr: 'https://github.com/S-AI-Projects/bash/pull/102' },
];

requiredTasks.forEach(task => {
  assert(contribHtml.includes(task.id), `Contributions page includes ${task.id}`);
  assert(contribHtml.includes(task.pr), `Contributions page links to official PR ${task.pr}`);
});

assert(!contribHtml.includes('pull/97'), 'PR #97 is NOT present');
assert(contribHtml.includes('Open'), 'Shows verified status Open');
assert(!contribHtml.includes('Merged'), 'Does not claim premature Merged status');

// 5. Validate Projects Page
console.log('\n5. Validating Projects Page:');
const projectsHtml = fs.readFileSync(path.join(rootDir, 'projects/index.html'), 'utf-8');
assert(projectsHtml.includes('LLM Pipeline'), 'Features Project: LLM Pipeline');
assert(projectsHtml.includes('https://llm-flow-visualizer.vercel.app/'), 'Links to live LLM Pipeline');
assert(projectsHtml.includes('https://github.com/Harshit7791/LLM---PIPELINE'), 'Links to LLM Pipeline repo');

assert(projectsHtml.includes('LLM Playground'), 'Features Project: LLM Playground');
assert(projectsHtml.includes('https://llm-nexus-playground.vercel.app/'), 'Links to live LLM Playground');
assert(projectsHtml.includes('https://github.com/Harshit7791/LLM---PLAYGROUND'), 'Links to LLM Playground repo');

assert(projectsHtml.includes('Perplexity Explorer'), 'Features Project: Perplexity Explorer');
assert(projectsHtml.includes('https://perplexo-ai.vercel.app/'), 'Links to live Perplexity Explorer');
assert(projectsHtml.includes('https://github.com/Harshit7791/Perplexity-Explorer'), 'Links to Perplexity Explorer repo');

assert(!projectsHtml.toLowerCase().includes('knightfall'), 'Does NOT include Knightfall Chess');

// 6. Validate Education & Achievements Page
console.log('\n6. Validating Education & Achievements Page:');
const eduHtml = fs.readFileSync(path.join(rootDir, 'education-achievements/index.html'), 'utf-8');
assert(eduHtml.includes('Newton School of Technology'), 'Mentions Newton School of Technology');
assert(eduHtml.includes('Landslide'), 'Mentions Landslide early-warning hackathon initiative');
assert(eduHtml.includes('SECTION 05'), 'Includes SECTION 05 label on Education & Achievements');
assert(!eduHtml.includes('Technical &amp; Academic Milestones') && !eduHtml.includes('Technical & Academic Milestones'), 'Removed duplicate Technical & Academic Milestones section');
assert(eduHtml.includes('Quantitative Research &amp; Alpha Development') || eduHtml.includes('Quantitative Research & Alpha Development'), 'Features Quantitative Research & Alpha Development milestone');
assert(eduHtml.includes('WorldQuant BRAIN'), 'Documents WorldQuant BRAIN research context accurately');
assert(eduHtml.includes('Aspiring Quant Consultant'), 'Accurately frames career goal as Aspiring Quant Consultant');

// 7. Validate Contact Page
console.log('\n7. Validating Contact Page:');
const contactHtml = fs.readFileSync(path.join(rootDir, 'contact/index.html'), 'utf-8');
assert(contactHtml.includes('harshitdhablia777@gmail.com'), 'Contains correct email: harshitdhablia777@gmail.com');
assert(contactHtml.includes('https://www.linkedin.com/in/harshit-dhablia-49512236b/'), 'Contains LinkedIn profile URL');
assert(contactHtml.includes('https://github.com/Harshit7791'), 'Contains GitHub profile URL');
assert(!contactHtml.toLowerCase().includes('instagram'), 'Does NOT contain Instagram');

// 8. Validate Global Light/Dark Theme System
console.log('\n8. Validating Global Light/Dark Theme System:');
const cssContent = fs.readFileSync(path.join(rootDir, 'assets/css/style.css'), 'utf-8');
const jsContent = fs.readFileSync(path.join(rootDir, 'assets/js/main.js'), 'utf-8');

assert(cssContent.includes('[data-theme="dark"]'), 'CSS master stylesheet defines [data-theme="dark"] design tokens');
assert(cssContent.includes('.theme-toggle-btn'), 'CSS styles .theme-toggle-btn control');
assert(jsContent.includes('portfolio-theme'), 'JS manages portfolio-theme localStorage persistence');
assert(jsContent.includes('themeToggleBtns'), 'JS attaches listeners to themeToggleBtns');

// Verify every HTML file has the theme toggle and anti-FOUC guard
const htmlPages = [
  'index.html',
  'skills/index.html',
  'skills.html',
  'contributions/index.html',
  'contributions.html',
  'projects/index.html',
  'projects.html',
  'education-achievements/index.html',
  'education-achievements.html',
  'contact/index.html',
  'contact.html'
];

htmlPages.forEach(p => {
  const pageHtml = fs.readFileSync(path.join(rootDir, p), 'utf-8');
  assert(pageHtml.includes('id="theme-toggle-btn"'), `${p} contains #theme-toggle-btn`);
  assert(pageHtml.includes('portfolio-theme'), `${p} contains anti-FOUC theme initialization script`);
});

// Summary
console.log('\n====================================================');
console.log(`QA Results: ${passedTests} Passed, ${failedTests} Failed out of ${totalTests} Checks`);
console.log('====================================================');

if (failedTests > 0) {
  process.exit(1);
} else {
  console.log('ALL QA CHECKS PASSED PERFECTLY!\n');
}
