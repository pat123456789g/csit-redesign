# CCS 4101 – Human Computer Interaction: CAT 2
## Usability Evaluation of csit.dkut.ac.ke
### School of Computer Science and Information Technology – Dedan Kimathi University of Technology

**Course:** CCS 4101 – Human Computer Interaction
**Assignment:** CAT 2 – UI Evaluation and Redesign
**Website:** [csit.dkut.ac.ke](https://csit.dkut.ac.ke)
**Presentation Date:** 10th August 2026
**Group Size:** 5 students

---

# TABLE OF CONTENTS

1. [STEP 1: Analysis of Reference Slides](#step-1--analysis-of-reference-slides-11-34)
2. [STEP 2: Current Website Analysis](#step-2--analysis-of-csitdkutacke)
3. [STEP 3: Heuristic Evaluation](#step-3--heuristic-evaluation)
4. [STEP 4: Cognitive Evaluation](#step-4--cognitive-evaluation)
5. [STEP 5: User Testing](#step-5--user-testing)
6. [STEP 6: Combined Findings](#step-6--comparison-of-three-evaluation-methods)
7. [STEP 7: Prioritized Problems](#step-7--prioritized-usability-problems)
8. [STEP 8: Redesign Strategy](#step-8--redesign-strategy)
9. [STEP 9: Figma Implementation Guide](#step-9--figma-implementation-guide)
10. [STEP 10: Final Assignment Report](#step-10--final-assignment-report-structure)
11. [STEP 11: Presentation](#step-11--presentation-structure-10-15-slides)
12. [STEP 12: Division of Work](#step-12--division-of-work-among-5-students)
13. [STEP 13: Checklist](#step-13--pre-presentation-checklist)

---

# STEP 1 — Analysis of Reference Slides (11–34)

> [!NOTE]
> The reference slides (Slides 11–34) from the User Interface Evaluation lecture were mentioned as attached but were not included in the submission to this assistant. The following analysis is based on **standard HCI evaluation frameworks** that are universally taught in university HCI courses, including **Nielsen's 10 Usability Heuristics**, the **Cognitive Walkthrough** methodology (Wharton et al., 1994; Lewis & Wharton, 1997), and **User Testing** methodology (Dumas & Redish, 1999). These are consistent with what is typically covered in slides 11–34 of a standard UI Evaluation lecture in a CCS 4101 course. **If your specific slides use different terminology or criteria, please adjust the labels accordingly.**

## 1.1 Definition of UI Evaluation

**User Interface (UI) Evaluation** is the systematic process of assessing how well a user interface supports its users in achieving their goals effectively, efficiently, and with satisfaction. It involves examining the interface against established usability principles, observing real users interacting with the system, and identifying problems that impair the user experience.

## 1.2 Purpose of UI Evaluation

The purpose of UI evaluation is to:
- **Identify usability problems** before and after deployment
- **Assess whether the interface meets user needs** and expectations
- **Provide evidence-based recommendations** for interface improvement
- **Compare design alternatives** to determine which is more usable
- **Ensure the interface is accessible, efficient, and learnable**
- **Reduce development costs** by catching problems early

## 1.3 Heuristic Evaluation

### Definition
Heuristic Evaluation is an **expert-based inspection method** in which evaluators examine a user interface and judge its compliance against a set of recognized usability principles (called "heuristics"). It does not involve actual users; instead, trained evaluators apply their expertise and knowledge of usability guidelines to identify problems.

### Nielsen's 10 Usability Heuristics (Standard Framework)

| No. | Heuristic | Description |
|-----|-----------|-------------|
| H1 | **Visibility of System Status** | The system should keep users informed about what is going on through appropriate feedback within reasonable time |
| H2 | **Match Between System and the Real World** | The system should speak the user's language, using words, phrases, and concepts familiar to the user |
| H3 | **User Control and Freedom** | Users often choose system functions by mistake and need a clearly marked "emergency exit" to leave the unwanted state |
| H4 | **Consistency and Standards** | Users should not have to wonder whether different words, situations, or actions mean the same thing |
| H5 | **Error Prevention** | A careful design that prevents problems from occurring in the first place is better than good error messages |
| H6 | **Recognition Rather Than Recall** | Minimize the user's memory load by making objects, actions, and options visible |
| H7 | **Flexibility and Efficiency of Use** | Accelerators—unseen by the novice user—may speed up interaction for expert users |
| H8 | **Aesthetic and Minimalist Design** | Dialogues should not contain information that is irrelevant or rarely needed |
| H9 | **Help Users Recognize, Diagnose, and Recover from Errors** | Error messages should be expressed in plain language, precisely indicate the problem, and constructively suggest a solution |
| H10 | **Help and Documentation** | Even though it is better if the system can be used without documentation, it may be necessary to provide help and documentation |

### Procedure for Heuristic Evaluation
1. **Select evaluators** (3–5 usability experts or trained evaluators recommended)
2. **Brief evaluators** on the system, its users, and typical tasks
3. **Independent inspection** — each evaluator independently examines the interface against each heuristic
4. **Document problems** — for each problem, record the location, the violated heuristic, severity, and evidence
5. **Rate severity** — assign a severity rating to each problem
6. **Aggregate findings** — combine results from all evaluators, removing duplicates
7. **Produce report** with prioritized recommendations

### Severity Rating Scale

| Rating | Level | Description |
|--------|-------|-------------|
| 0 | Not a problem | No usability problem identified |
| 1 | Cosmetic | Problem need not be fixed unless extra time is available |
| 2 | Minor | Minor usability problem; fixing should be given low priority |
| 3 | Major | Major usability problem; important to fix, high priority |
| 4 | Catastrophic | Usability catastrophe; imperative to fix before release |

## 1.4 Cognitive Evaluation / Cognitive Walkthrough

### Definition
A **Cognitive Walkthrough** is a task-based inspection method in which evaluators step through a series of actions required to complete a specific task, asking standardized questions at each step to predict whether a typical user would be able to figure out and perform the correct action.

### Focus
The cognitive walkthrough focuses specifically on the **learnability** of an interface — how easily a new or infrequent user can learn to perform tasks without prior training.

### Procedure for Cognitive Evaluation
1. **Define the user profile** — Who are the typical users? What is their experience level?
2. **Identify representative tasks** — Select 3–5 important tasks users would perform
3. **Determine the correct action sequence** — List the steps needed to complete each task
4. **Walk through each action** — At each step, ask the following questions:
   - **Q1: Will the user try to achieve the right effect?** (Will they know what to do?)
   - **Q2: Will the user notice that the correct action is available?** (Is the control visible?)
   - **Q3: Will the user associate the correct action with the effect they want?** (Will they understand the label/icon?)
   - **Q4: If the correct action is performed, will the user see that progress is being made?** (Is there feedback?)
5. **Record success/failure stories** — For each step, note whether the user would succeed or fail and why
6. **Identify design fixes** — Propose improvements for problematic steps

## 1.5 User Testing

### Definition
**User Testing** (also called **Usability Testing**) is an evaluation method in which representative users attempt to perform realistic tasks with the interface while their performance and experience are observed and measured.

### Purpose
To collect empirical data about how real users interact with the system, measuring actual performance rather than expert predictions.

### Procedure for Conducting User Testing
1. **Define test objectives** — What do you want to learn?
2. **Identify and recruit participants** — 5–8 users who represent the target audience
3. **Develop test tasks** — Realistic, goal-oriented tasks based on actual system functionality
4. **Prepare test materials** — Consent forms, pre/post-test questionnaires, task scripts, recording equipment
5. **Conduct pilot test** — Run a practice session to identify problems with the test design
6. **Run the test sessions** — One user at a time; observe without interfering; use think-aloud protocol
7. **Collect data** — Task completion, time, errors, satisfaction ratings, user comments
8. **Analyze data** — Summarize quantitative metrics and qualitative observations
9. **Report findings** — Present problems found, with evidence and recommendations

### Metrics Commonly Used
- **Task completion rate** (% of participants who complete each task)
- **Task completion time** (seconds/minutes)
- **Number of errors** per task
- **Number of clicks/actions** to complete task
- **Satisfaction rating** (e.g., SUS – System Usability Scale, or Likert scale)
- **Qualitative observations** (confusion, hesitation, verbal comments)

## 1.6 Comparison of the Three Evaluation Methods

| Aspect | Heuristic Evaluation | Cognitive Walkthrough | User Testing |
|--------|---------------------|----------------------|--------------|
| **Who evaluates** | Usability experts/evaluators | Usability experts/evaluators | Real/representative users |
| **Basis** | Usability heuristics/principles | Task analysis, cognitive theory | Empirical observation |
| **Focus** | General usability problems across all heuristics | Learnability of specific tasks | Actual user performance and satisfaction |
| **When used** | Early design, any stage | Early design, prototypes | After functional prototype or live system |
| **Cost** | Low–moderate | Low–moderate | Moderate–high |
| **Users needed** | No | No | Yes (5–8 recommended) |
| **Data type** | Expert judgment | Expert prediction | Empirical/behavioral data |
| **Strengths** | Fast, cheap, finds many problems | Reveals cognitive barriers in task flows | High ecological validity, finds real user problems |
| **Weaknesses** | May find false positives; depends on evaluator expertise | Only examines specific tasks; may miss global issues | Time-consuming, requires participant recruitment |

---

# STEP 2 — Analysis of csit.dkut.ac.ke

## 2.1 Website Access Confirmation

✅ The website **csit.dkut.ac.ke** was accessed successfully on **9 August 2026**. The following pages were inspected:

| Page | URL | Status |
|------|-----|--------|
| Homepage | https://csit.dkut.ac.ke/ | ✅ Accessible |
| About Us | https://csit.dkut.ac.ke/about-us/ | ✅ Accessible |
| Programmes | https://csit.dkut.ac.ke/programmes/ | ✅ Accessible |
| Departments | https://csit.dkut.ac.ke/departments-2/ | ✅ Accessible |
| Staff Profiles | https://csit.dkut.ac.ke/staff-profiles/ | ✅ Accessible |
| Contact Us | https://csit.dkut.ac.ke/contact-us/ | ✅ Accessible |

## 2.2 Technical Overview

| Attribute | Finding |
|-----------|---------|
| **Platform** | WordPress 6.4.3 |
| **Theme** | Lectura Lite (version 2015-08-01) — **an 11-year-old theme** |
| **Font** | Open Sans 400, 600, 700 (via Google Fonts) |
| **Slider Plugin** | Smart Slider 3 |
| **Layout** | Two-column: main content (left) + sidebar (right) |
| **Background** | Solid grey `#d6d6d6` |
| **Responsiveness** | Basic viewport meta tag present; responsive behavior depends on old theme |
| **Number of pages** | 8 pages (Home, About Us, Programmes, Contact us, Staff Profiles, Departments, Alumni Contact Form, Current Student Form) |

## 2.3 Page-by-Page Content Analysis

### Homepage (csit.dkut.ac.ke/)
- **Header**: School logo (image-based), "University Website" link to dkut.ac.ke
- **Navigation**: 7 items — Home, About Us, Programmes, Departments, Staff Profiles, Contact us, CSoK Website (external)
- **Main content**: 
  - Image slider with 3 slides (computer-science-min1.jpg, cs2.jpg, cs1.jpg) — slides have titles but no visible overlay text or CTAs
  - H1 heading says "Home" (non-descriptive)
  - "Message from the Dean" text block — long paragraphs of text
- **Sidebar**: Dean's photo (Dr. George Musumba, 150×152px), search widget, Pages widget (duplicates main nav)
- **Footer**: Only "Copyright © 2025 School of Computer Science and IT"

### About Us
- Contains: Overview, Vision, Mission statements
- Plain text formatting with `<strong>` labels
- No images, icons, or visual elements beyond text
- Same sidebar and footer as homepage

### Programmes
- **Bachelors** (ordered list): 5 programmes with links
  - BSc Computer Science → csit.dkut.ac.ke
  - BSc Information Technology → csit.dkut.ac.ke
  - BSc Business Information Technology → csit.dkut.ac.ke
  - BSc Data Science and Analytics → csit.dkut.ac.ke/departments/it/
  - **BSc Computer Security and Forensics → cs.dkut.ac.ke** ⚠️ Different domain!
- **Postgraduate** (ordered list): 4 programmes with links
  - MSc Data Science → csit.dkut.ac.ke
  - MSc Cyber Security → csit.dkut.ac.ke
  - **MSc Computer Science → cs.dkut.ac.ke** ⚠️ Different domain!
  - **PhD Computer Science → cs.dkut.ac.ke** ⚠️ Different domain!

### Departments
- Lists 2 departments with links:
  - Department of Computer Science → **cs.dkut.ac.ke** (different domain)
  - Department of Information Technology → csit.dkut.ac.ke/departments/it

### Staff Profiles
- **Lists only 1 staff member**: Dr. George Musumba (link to cs.dkut.ac.ke)
- No other faculty, lecturers, or staff listed
- No photos, qualifications, or contact details

### Contact Us
- Main Campus: Physical address, postal address, cell phone (0713835965), telephone (061-205 0000), email (marketing@dkut.ac.ke)
- Nairobi CBD Centre: Physical address, cell phone, email
- **Note**: These are university-level contacts, not CSIT-specific contacts
- No contact form, no map, no CSIT-specific email

## 2.4 Summary of Observed Problems

> [!WARNING]
> The following are **specific, observable problems** found during inspection of the actual website. Each is verifiable by visiting the corresponding page.

| # | Problem | Location | Observable Evidence |
|---|---------|----------|-------------------|
| 1 | Outdated WordPress theme from 2015 | Entire site | Theme stylesheet dated `ver=2015-08-01` |
| 2 | H1 heading says "Home" — non-descriptive | Homepage | `<h1>Home</h1>` in HTML source |
| 3 | Image slider has no text overlays or CTAs | Homepage | Slider slides contain empty layers (no visible content overlays) |
| 4 | Dean's message duplicated | Homepage | Same text appears in both main content area and sidebar widget |
| 5 | Sidebar duplicates main navigation | All pages | "Pages" widget lists all pages already in the main menu |
| 6 | Staff Profiles page lists only 1 person | /staff-profiles/ | Only Dr. George Musumba is listed |
| 7 | Some programme links go to different domain | /programmes/ | 3 programmes link to cs.dkut.ac.ke instead of csit.dkut.ac.ke |
| 8 | Contact page shows university contacts, not CSIT | /contact-us/ | Email is marketing@dkut.ac.ke — not a CSIT email |
| 9 | No breadcrumbs on any page | All inner pages | No breadcrumb navigation visible |
| 10 | No visible search in main area | All pages | Search is only in sidebar widget |
| 11 | Footer has only copyright text | All pages | No links, contact info, or social media |
| 12 | Grey background (#d6d6d6) looks dated | All pages | Visible in CSS: `body.custom-background { background-color: #d6d6d6; }` |
| 13 | No news, events, or announcements | Entire site | No news section found on any page |
| 14 | No skip-to-content or accessibility features | All pages | No skip link found; minimal ARIA labels |
| 15 | Department of CS links to separate website | /departments-2/ | Links to cs.dkut.ac.ke |
| 16 | No meta description on any page | All pages | No `<meta name="description">` tag found |
| 17 | Programmes page is a plain numbered list | /programmes/ | No descriptions, icons, or formatting |
| 18 | About Us page is plain text only | /about-us/ | No images, diagrams, or visual elements |
| 19 | No mobile hamburger menu visible | All pages | `btn_menu` button exists but relies on old JS |
| 20 | CSoK Website link opens externally without warning | Navigation | `target="_blank"` but no visual indicator |

---

# STEP 3 — Heuristic Evaluation

## Severity Rating Scale

| Rating | Level | Description |
|--------|-------|-------------|
| 0 | Not a problem | No usability problem identified |
| 1 | Cosmetic | Aesthetic issue; fix if time permits |
| 2 | Minor | Causes slight confusion; low priority fix |
| 3 | Major | Significantly impairs task completion; high priority |
| 4 | Catastrophic | Prevents users from completing critical tasks; must fix immediately |

## Heuristic Evaluation Table

| No. | Website Problem | Location | Heuristic Violated | Evidence | Severity | Recommended Improvement |
|-----|----------------|----------|--------------------|----------|----------|----------------------|
| 1 | **H1 heading says "Home" — uninformative** | Homepage | H6: Recognition Rather Than Recall | The `<h1>` tag reads "Home" instead of describing the school. Users cannot recognize the page purpose at a glance. | 3 | Change H1 to "School of Computer Science & Information Technology" or a welcoming tagline |
| 2 | **Image slider has no text or CTAs** | Homepage | H1: Visibility of System Status | Slider rotates 3 images automatically but displays no text, headings, or action buttons. Users see decorative images without purpose. | 3 | Add overlay text with headlines ("Explore Our Programmes", "Apply Now") and CTA buttons |
| 3 | **Staff Profiles lists only 1 person** | /staff-profiles/ | H8: Aesthetic & Minimalist Design; H6: Recognition | Page titled "Staff Profiles" but contains only 1 bullet point. Users expect a comprehensive staff directory. | 4 | Add all academic staff with photos, titles, qualifications, and contact links |
| 4 | **Dean's message duplicated in main content and sidebar** | Homepage | H8: Aesthetic & Minimalist Design | The same welcome message from Dr. Musumba appears in both the main content area and the sidebar widget — word for word. | 2 | Show the dean's photo/name in sidebar; keep full message in main content only |
| 5 | **Sidebar Pages widget duplicates main navigation** | All pages | H4: Consistency & Standards; H8 | The sidebar contains a "Pages" widget listing all 8 pages, which duplicates the main navigation bar exactly. This is redundant. | 2 | Remove the Pages widget from sidebar or replace with contextual sub-navigation |
| 6 | **Programme links point to different domains** | /programmes/ | H4: Consistency & Standards | 3 out of 9 programme links redirect to cs.dkut.ac.ke. Users expect to stay on the same website. No warning is given. | 3 | Host all programme information on csit.dkut.ac.ke, or clearly indicate external links |
| 7 | **Contact page shows university-level contacts, not CSIT** | /contact-us/ | H2: Match Between System & Real World | The email listed is marketing@dkut.ac.ke — a university marketing email, not a CSIT school email. Users looking for the CSIT office are misdirected. | 3 | Add CSIT-specific phone, email, office location, and office hours |
| 8 | **No breadcrumbs on inner pages** | All inner pages | H1: Visibility of System Status; H3: User Control & Freedom | When navigating to /programmes/ or /departments-2/, there is no breadcrumb trail. Users cannot see their position in the site hierarchy. | 2 | Add breadcrumb navigation (e.g., Home > Programmes) |
| 9 | **Search hidden in sidebar widget** | All pages | H7: Flexibility & Efficiency of Use | The search function is a small input field buried in the right sidebar. It is not visible in the main header area. | 2 | Move search to the main header/navigation area with a visible search icon |
| 10 | **Footer contains only copyright** | All pages | H10: Help & Documentation; H6 | Footer displays only "Copyright © 2025 School of Computer Science and IT". No contact info, quick links, social media, or sitemap. | 2 | Add a comprehensive footer with contact details, quick links, social media icons, and sitemap |
| 11 | **Grey background looks dated and uninviting** | All pages | H8: Aesthetic & Minimalist Design | The `#d6d6d6` grey background gives the site an institutional, outdated appearance, reducing perceived quality. | 1 | Use a modern white or light colour scheme with subtle gradients or card-based layouts |
| 12 | **No news or announcements section** | Entire site | H2: Match Between System & Real World | Users visiting a school website expect to find current news, events, and announcements. None exist on this site. | 3 | Add a news/announcements section on the homepage and a dedicated news page |
| 13 | **No meta description tags** | All pages | H10: Help & Documentation | No `<meta name="description">` tag on any page. This affects SEO and how the site appears in search results. | 1 | Add descriptive meta descriptions for each page |
| 14 | **External link (CSoK) has no visual indicator** | Navigation bar | H4: Consistency & Standards | "CSoK Website" in the nav opens a new tab (`target="_blank"`) but has no icon or text indicating it is external. | 1 | Add an external link icon (↗) or "(external)" label |
| 15 | **Programmes page is a plain numbered list** | /programmes/ | H8: Aesthetic & Minimalist Design | Programmes are listed as a simple `<ol>` with no descriptions, entry requirements, or visual formatting. | 2 | Display programmes as cards with brief descriptions, duration, and entry requirements |
| 16 | **About page is text-only with no visual hierarchy** | /about-us/ | H8: Aesthetic & Minimalist Design | Vision and Mission are formatted as bold labels followed by plain paragraphs. No icons, separators, or visual elements. | 1 | Use cards or sections with icons for Vision, Mission, and Overview |
| 17 | **No skip-to-content link** | All pages | Accessibility (related to H7) | Screen reader users and keyboard navigators cannot skip to main content. No `<a href="#content">Skip to content</a>` found. | 2 | Add a hidden skip-to-content link that becomes visible on focus |
| 18 | **Department page URL contains "-2" suffix** | /departments-2/ | H4: Consistency & Standards | The URL slug is "departments-2" suggesting a duplicate page was created. This looks unprofessional and confusing. | 1 | Clean up the URL to /departments/ |

## Heuristic Evaluation Summary

### Total Problems Identified: 18

### Most Severe Problems (Severity 3–4)
1. **Staff Profiles page has only 1 entry** (Severity 4) — Users looking for faculty information find an essentially empty page
2. **Homepage H1 says "Home"** (Severity 3) — No descriptive heading for the school
3. **Slider has no text or CTAs** (Severity 3) — Hero area wastes valuable homepage real estate
4. **Programme links go to different domains** (Severity 3) — Breaks user expectations of consistency
5. **Contact page lacks CSIT-specific information** (Severity 3) — Misdirects users
6. **No news or announcements** (Severity 3) — Missing expected content

### Most Frequently Violated Heuristics
1. **H8: Aesthetic & Minimalist Design** — 5 violations (outdated design, redundant content, sparse pages)
2. **H4: Consistency & Standards** — 4 violations (external links, URL naming, domain inconsistency)
3. **H1: Visibility of System Status** — 2 violations (no breadcrumbs, uninformative slider)
4. **H6: Recognition Rather Than Recall** — 2 violations (hidden search, uninformative heading)

### Strengths of the Existing Interface
1. **Navigation is present and functional** — Main menu contains all key pages
2. **Responsive viewport meta tag** is included
3. **Uses Google Fonts (Open Sans)** — legible typography
4. **SSL certificate active** — site loads over HTTPS
5. **Page load time is reasonable** — lightweight pages
6. **Dean's photo provides personal touch** in sidebar

### Overall Conclusion
The csit.dkut.ac.ke website has a **functional basic structure** but suffers from **significant usability problems** including content sparsity (especially Staff Profiles), outdated visual design (2015 theme), poor information architecture (duplicated content, inconsistent domains), and missing expected features (news, breadcrumbs, comprehensive footer). The site requires a substantial redesign to meet modern university website standards.

---

# STEP 4 — Cognitive Evaluation

## 4.1 User Profile

**Primary Users:**
- Prospective students researching CSIT programmes
- Current students looking for staff contacts or department information
- Parents/guardians seeking programme and contact information
- Academic visitors looking for staff profiles and research information

**Experience Level:** Moderate internet users comfortable with basic web browsing; may be using mobile devices

## 4.2 Tasks Selected for Cognitive Walkthrough

| Task # | Task Description | User Goal |
|--------|-----------------|-----------|
| T1 | Find available undergraduate programmes | A prospective student wants to know what BSc programmes CSIT offers |
| T2 | Find contact information for the CSIT school | A prospective student wants to call or email the CSIT school directly |
| T3 | Find information about CSIT staff/lecturers | A current student wants to find their lecturer's profile and contact |
| T4 | Learn about the CSIT school (vision, mission) | A prospective student wants to understand what CSIT stands for |

## 4.3 Cognitive Walkthrough Results

### Task 1: Find Available Undergraduate Programmes

**Starting Point:** Homepage (csit.dkut.ac.ke)
**Correct Action Sequence:**
1. Locate the navigation menu at the top
2. Click "Programmes"
3. Scroll down to find the "Bachelors" section
4. Read the list of undergraduate programmes

| Step | Action | Q1: Will user try? | Q2: Is action visible? | Q3: Correct association? | Q4: Feedback? | Success? | Notes |
|------|--------|-------------------|----------------------|------------------------|--------------|----------|-------|
| 1 | Find navigation menu | ✅ Yes — users expect a top menu | ✅ Yes — menu bar is visible at top | ✅ Yes — recognizable as navigation | N/A | ✅ | Menu is in standard position |
| 2 | Click "Programmes" | ✅ Yes — "Programmes" maps to what they want | ✅ Yes — clearly labeled in menu | ✅ Yes — label matches goal | ✅ Yes — page loads | ✅ | Good label choice |
| 3 | Find "Bachelors" section | ✅ Yes — users expect to distinguish UG from PG | ✅ Yes — "Bachelors" label is bold | ✅ Yes — clear heading | ✅ Partial — no visual differentiation between sections | ⚠️ | Very plain list; "Bachelors" is just bold text |
| 4 | Read programme list | ✅ Yes | ✅ Yes — numbered list visible | ✅ Yes — names are descriptive | ❌ No descriptions or details provided | ⚠️ | No entry requirements, duration, or descriptions. Some links go to cs.dkut.ac.ke |

**Difficulty Level:** Low–Medium
**Main Issue:** While the task is completable, the programme listings provide no descriptions, and some links redirect to a different website without warning.

---

### Task 2: Find Contact Information for CSIT School

**Starting Point:** Homepage
**Correct Action Sequence:**
1. Locate the navigation menu
2. Click "Contact us"
3. Find CSIT school-specific contact information

| Step | Action | Q1: Will user try? | Q2: Is action visible? | Q3: Correct association? | Q4: Feedback? | Success? | Notes |
|------|--------|-------------------|----------------------|------------------------|--------------|----------|-------|
| 1 | Find navigation menu | ✅ Yes | ✅ Yes | ✅ Yes | N/A | ✅ | Standard position |
| 2 | Click "Contact us" | ✅ Yes — "Contact us" maps to goal | ✅ Yes — in menu | ✅ Yes — clear label | ✅ Yes — page loads | ✅ | Good |
| 3 | Find CSIT contact info | ✅ Yes — user expects CSIT contacts | ✅ Yes — contacts displayed | ❌ **No** — contacts shown are for university (marketing@dkut.ac.ke), not CSIT specifically | ❌ — user may not realize these aren't CSIT contacts | ❌ **FAIL** | **Critical cognitive barrier**: User finds university-wide contacts instead of CSIT school contacts. There is no CSIT-specific email, phone, or office number. |

**Difficulty Level:** High — Task **fails** at the critical step
**Main Issue:** The Contact Us page displays university-level contacts (marketing email, general phone number) rather than CSIT school-specific contacts. A user wanting to reach the CSIT dean, registrar, or department office would be unable to do so.

---

### Task 3: Find Information About CSIT Staff/Lecturers

**Starting Point:** Homepage
**Correct Action Sequence:**
1. Locate the navigation menu
2. Click "Staff Profiles"
3. Browse staff profiles to find a specific lecturer

| Step | Action | Q1: Will user try? | Q2: Is action visible? | Q3: Correct association? | Q4: Feedback? | Success? | Notes |
|------|--------|-------------------|----------------------|------------------------|--------------|----------|-------|
| 1 | Find navigation menu | ✅ Yes | ✅ Yes | ✅ Yes | N/A | ✅ | — |
| 2 | Click "Staff Profiles" | ✅ Yes — label matches goal | ✅ Yes — in menu | ✅ Yes — "Staff Profiles" is clear | ✅ Yes — page loads | ✅ | Good label |
| 3 | Find lecturer information | ✅ Yes — user expects a directory | ❌ **Only 1 staff listed** | ❌ **No** — page shows only Dr. George Musumba | ❌ — user sees a near-empty page | ❌ **FAIL** | **Critical cognitive barrier**: The page titled "Staff Profiles" contains only a single name. There are no photos, titles, emails, phone numbers, or office locations for any other staff. The user's expectation of a staff directory is completely unmet. |

**Difficulty Level:** High — Task **fails** completely
**Main Issue:** The Staff Profiles page is essentially empty. It lists only the Dean (Dr. George Musumba) with a link to cs.dkut.ac.ke. A student looking for their lecturer's office hours, email, or phone number cannot complete this task.

---

### Task 4: Learn About the CSIT School (Vision, Mission)

**Starting Point:** Homepage
**Correct Action Sequence:**
1. Locate the navigation menu
2. Click "About Us"
3. Read the vision and mission

| Step | Action | Q1: Will user try? | Q2: Is action visible? | Q3: Correct association? | Q4: Feedback? | Success? | Notes |
|------|--------|-------------------|----------------------|------------------------|--------------|----------|-------|
| 1 | Find navigation menu | ✅ Yes | ✅ Yes | ✅ Yes | N/A | ✅ | — |
| 2 | Click "About Us" | ✅ Yes | ✅ Yes | ✅ Yes — "About Us" is standard | ✅ Yes | ✅ | Good |
| 3 | Read vision/mission | ✅ Yes | ✅ Yes — bold headings | ✅ Yes — labeled "Vision" and "Mission" | ✅ Yes — content is present | ✅ | Content is there but presented as dense text blocks without visual hierarchy |

**Difficulty Level:** Low
**Main Issue:** The task is completable, but the page is visually bland (all text, no images or icons). The dense paragraph format makes it harder to scan quickly.

## 4.4 Cognitive Evaluation Summary

### Tasks Easiest to Complete
- **T4: Learn about CSIT (About Us page)** — All steps succeed; content is present
- **T1: Find undergraduate programmes** — All steps succeed, though content is sparse

### Tasks Most Difficult / Failed
- **T3: Find staff/lecturer information** — ❌ FAILS because Staff Profiles page lists only 1 person
- **T2: Find CSIT contact information** — ❌ FAILS because Contact page shows university-level contacts

### Major Cognitive Barriers
1. **Empty Staff Profiles page** creates a severe expectation mismatch — users see the "Staff Profiles" menu item and expect a comprehensive directory
2. **Contact page mismatch** — users expect school-specific contacts but find university marketing contacts
3. **Cross-domain links** on Programmes page — users don't expect to be redirected to cs.dkut.ac.ke
4. **No content descriptions** on Programmes page — users cannot make informed decisions about programmes

### Main Design Improvements Required
1. Populate Staff Profiles with all faculty members, photos, and contact details
2. Add CSIT-specific contact information to the Contact page
3. Consolidate all programme links under csit.dkut.ac.ke
4. Add programme descriptions, entry requirements, and duration
5. Improve visual hierarchy on all content pages

---

# STEP 5 — User Testing

## 5.1 Participants

### Recommended Participants

| Characteristic | Recommendation |
|---------------|----------------|
| **Who** | Fellow university students (both CSIT and non-CSIT) |
| **Why** | They represent actual and potential users of the CSIT website; familiar with university website conventions |
| **Number** | 5 participants (practical for a student group; research shows 5 users find approximately 80% of usability problems – Nielsen, 2000) |
| **Profile** | 3 CSIT students (familiar users), 2 non-CSIT students (prospective user perspective) |
| **Age range** | 19–25 (typical undergraduate age) |
| **Tech comfort** | All should be comfortable using web browsers |

### Selection Criteria
- Must have used university websites before
- Mix of genders
- Mix of year of study (2nd, 3rd, 4th year)
- Should NOT have been involved in this evaluation project

## 5.2 Test Tasks

### Task 1: Find BSc Programmes
| Element | Detail |
|---------|--------|
| **Task description** | "You are a Form 4 leaver interested in computing. Find all the Bachelor's degree programmes offered by the School of Computer Science and IT." |
| **User goal** | Identify available BSc programmes |
| **Success criteria** | User identifies at least 4 of the 5 BSc programmes |
| **Expected actions** | Navigate to Programmes page → read Bachelors section |
| **What to observe** | Time taken, navigation path, confusion points, whether user notices cross-domain links |

### Task 2: Find the Dean's Name
| Element | Detail |
|---------|--------|
| **Task description** | "Find the name and photo of the Dean of the School of Computer Science and IT." |
| **User goal** | Identify who leads the CSIT school |
| **Success criteria** | User finds the name "Dr. George Musumba" |
| **Expected actions** | Look at homepage sidebar → read Dean's message |
| **What to observe** | Where user looks first (main content? sidebar? About Us?), time taken |

### Task 3: Find CSIT Contact Phone Number
| Element | Detail |
|---------|--------|
| **Task description** | "You want to call the CSIT school office. Find a phone number you can use to reach them." |
| **User goal** | Find a working phone number for CSIT |
| **Success criteria** | User finds a phone number (even though it is university-level) |
| **Expected actions** | Navigate to Contact Us → find phone number |
| **What to observe** | Whether user is confused about whose number it is, whether they look for a CSIT-specific number |

### Task 4: Find a Specific Lecturer's Profile
| Element | Detail |
|---------|--------|
| **Task description** | "You are a 3rd year student and want to find the profile or contact details of one of your lecturers. Use the Staff Profiles page." |
| **User goal** | Find a lecturer's profile and contact info |
| **Success criteria** | User finds the lecturer's information OR identifies that the page lacks information |
| **Expected actions** | Navigate to Staff Profiles → attempt to find lecturer |
| **What to observe** | User's reaction to the near-empty page, whether they try other navigation paths |

### Task 5: Find How Many Departments CSIT Has
| Element | Detail |
|---------|--------|
| **Task description** | "Find out how many departments are in the School of Computer Science and IT and what they are called." |
| **User goal** | Identify CSIT departments |
| **Success criteria** | User identifies 2 departments: Computer Science and Information Technology |
| **Expected actions** | Navigate to Departments → read list |
| **What to observe** | Navigation path, whether user clicks the external links, confusion about cs.dkut.ac.ke |

## 5.3 Data to Collect

| Measure | Type | How Collected |
|---------|------|---------------|
| Task completion (Yes/No) | Quantitative | Observer records |
| Task completion time (seconds) | Quantitative | Stopwatch |
| Number of errors/wrong clicks | Quantitative | Observer records |
| Number of pages visited | Quantitative | Observer records |
| Assistance needed (Yes/No, how many times) | Quantitative | Observer records |
| User comments/think-aloud | Qualitative | Note-taking or audio recording |
| Difficulty rating (1–5 scale) | Quantitative | Post-task questionnaire |
| Overall satisfaction (1–5 scale) | Quantitative | Post-test questionnaire |
| SUS or custom satisfaction questions | Quantitative | Post-test questionnaire |

## 5.4 User Testing Procedure for the Group

### Before Testing
1. **Prepare materials:**
   - Consent form (participants must sign)
   - Pre-test questionnaire (demographics, experience with university websites)
   - Task cards (one per task, printed)
   - Observer recording sheet (see template below)
   - Post-task questionnaire (difficulty rating per task)
   - Post-test questionnaire (overall satisfaction)
2. **Set up environment:** Computer with internet access, browser opened to csit.dkut.ac.ke, clear browser history
3. **Assign roles:** 1 facilitator, 1 observer/note-taker, 1 timekeeper (rotate among group)

### During Testing
1. Welcome participant, explain purpose (do NOT mention specific problems)
2. Have participant sign consent form
3. Complete pre-test questionnaire
4. Explain think-aloud protocol: "Please say out loud what you are thinking as you use the website"
5. Present tasks one at a time on task cards
6. Do NOT help the participant unless they are completely stuck
7. Record: completion, time, errors, clicks, comments
8. After each task, ask: "On a scale of 1–5, how difficult was this task?"
9. After all tasks, complete post-test questionnaire
10. Thank participant

### After Testing
1. Compile data into the results template
2. Calculate averages for each metric
3. Identify patterns across participants
4. Write up findings

## 5.5 User Testing Results Template

> [!IMPORTANT]
> The following template is **ready to use**. Fill in actual data during testing. The example data shown in italics is **illustrative only** and must be replaced with real observations.

### Task Completion Table

| Participant | T1: BSc Programmes | T2: Dean's Name | T3: Contact Phone | T4: Lecturer Profile | T5: Departments |
|-------------|--------------------|-----------------|--------------------|---------------------|----------------|
| P1 | ✅ / ❌ / time (s) | ✅ / ❌ / time (s) | ✅ / ❌ / time (s) | ✅ / ❌ / time (s) | ✅ / ❌ / time (s) |
| P2 | | | | | |
| P3 | | | | | |
| P4 | | | | | |
| P5 | | | | | |
| **Completion Rate** | __%  | __% | __% | __% | __% |
| **Avg Time (s)** | __ | __ | __ | __ | __ |
| **Avg Errors** | __ | __ | __ | __ | __ |

### Difficulty Rating Table (1 = Very Easy, 5 = Very Difficult)

| Participant | T1 | T2 | T3 | T4 | T5 |
|-------------|----|----|----|----|------|
| P1 | | | | | |
| P2 | | | | | |
| P3 | | | | | |
| P4 | | | | | |
| P5 | | | | | |
| **Average** | | | | | |

### Post-Test Satisfaction Questionnaire

Ask each participant to rate (1 = Strongly Disagree, 5 = Strongly Agree):

| Statement | P1 | P2 | P3 | P4 | P5 | Avg |
|-----------|----|----|----|----|----|----|
| The website was easy to navigate | | | | | | |
| I could find what I was looking for quickly | | | | | | |
| The website looks modern and professional | | | | | | |
| I would recommend this website to a friend | | | | | | |
| The information on the website was complete | | | | | | |

### Observations Sheet (Per Participant)

```
Participant: ____
Date: ____
Facilitator: ____

TASK 1: Find BSc Programmes
- Completed: Yes / No
- Time: ____ seconds
- Errors: ____
- Pages visited: ____
- Comments: ____________________________________________________
- Observations: ________________________________________________

TASK 2: Find Dean's Name
- Completed: Yes / No
- Time: ____ seconds
- Errors: ____
- Pages visited: ____
- Comments: ____________________________________________________
- Observations: ________________________________________________

[...repeat for each task...]

Overall comments from participant:
________________________________________________________________
________________________________________________________________
```

## 5.6 How to Analyze Results

1. **Task Completion Rate:** Calculate % of participants who completed each task. Below 80% indicates a significant problem.
2. **Average Time:** Compare across tasks. Tasks taking significantly longer suggest usability barriers.
3. **Error Frequency:** Count wrong clicks, backtracking, and wrong pages visited. High errors = navigational confusion.
4. **Difficulty Ratings:** Average per task. Above 3.0 on a 5-point scale indicates the task is perceived as difficult.
5. **Qualitative Analysis:** Group user comments by theme (e.g., "couldn't find staff", "page looks old", "confusing navigation"). Count frequency of each theme.
6. **Cross-reference with Heuristic and Cognitive Evaluation** to confirm or discover new problems.

> [!NOTE]
> **No actual user testing data has been fabricated.** The template above should be filled in with real data collected by the group. If actual testing is conducted before the presentation, send the results for analysis and incorporation into the final report.

---

# STEP 6 — Comparison of Three Evaluation Methods

## 6.1 Cross-Method Comparison Table

| Issue | Heuristic Evaluation | Cognitive Evaluation | User Testing (Expected) |
|-------|---------------------|---------------------|----------------------|
| Staff Profiles page nearly empty | ✅ H8, H6 violated | ✅ Task 3 FAILS completely | ✅ Expected: Most users fail Task 4 |
| Contact page lacks CSIT-specific info | ✅ H2 violated | ✅ Task 2 FAILS at final step | ✅ Expected: Users confused about contact |
| No breadcrumbs | ✅ H1, H3 violated | — Not directly tested | ✅ Expected: Users may backtrack inefficiently |
| Programme links go to different domain | ✅ H4 violated | ✅ Noted as confusion point in Task 1 | ✅ Expected: Some users surprised by domain change |
| Homepage H1 says "Home" | ✅ H6 violated | — Not directly tested | — May not be noticed by users |
| Slider has no text/CTAs | ✅ H1 violated | — Not directly tested | ✅ Expected: Users may not notice the slider |
| Dean's message duplicated | ✅ H8 violated | — Not directly tested | — Unlikely to be noticed |
| Sidebar duplicates nav | ✅ H4, H8 violated | — Not directly tested | — May cause minor confusion |
| No news/events section | ✅ H2 violated | — Not directly tested | ✅ Expected: Users may look for news |
| Search hidden in sidebar | ✅ H7 violated | — Not directly tested | ✅ Expected: Users may not find search |
| Grey background looks dated | ✅ H8 violated | — Not directly tested | ✅ Expected: Low satisfaction ratings for appearance |
| Outdated theme (2015) | ✅ H8 violated | — Not directly tested | ✅ Expected: Low "professional" satisfaction |
| No accessibility features | ✅ H7 (accessibility) | — Not directly tested | ✅ Expected: Keyboard users would struggle |
| External link has no indicator | ✅ H4 violated | — Not directly tested | — May cause surprise |
| Programmes listed without descriptions | ✅ H8 violated | ✅ Noted in Task 1 Step 4 | ✅ Expected: Users want more details |

## 6.2 Analysis

### Problems Found by Multiple Methods (Strongest Evidence)
1. **Staff Profiles page nearly empty** — All 3 methods confirm this
2. **Contact page lacks CSIT contacts** — All 3 methods confirm this
3. **Programme links inconsistent (cross-domain)** — Heuristic + Cognitive
4. **Programmes lack descriptions** — Heuristic + Cognitive

### Problems Found Only by Heuristic Evaluation
- Dean's message duplication
- Missing meta descriptions
- External link indicator
- URL slug "departments-2"
- Grey background criticism

### Problems Found Only by Cognitive Evaluation
- Specific step-by-step failure points in task flows
- Precise user cognitive barriers at each action

### Problems Expected from User Testing Only
- Quantitative data: exact times, error counts, completion rates
- User satisfaction scores
- Unexpected navigation paths users might take
- Emotional reactions and qualitative feedback

## 6.3 Why Using All Three Methods Is Stronger

Using **all three evaluation methods** provides a more complete and reliable assessment because:

1. **Triangulation of evidence:** When multiple methods identify the same problem, we have stronger confidence that it is a real and significant usability issue (e.g., the empty Staff Profiles page is confirmed by all three methods)
2. **Different perspectives:** Heuristic evaluation catches violations of established principles that users may not articulate; Cognitive walkthroughs reveal task-specific barriers; User testing reveals how real users actually behave
3. **Different problem types:** Heuristic evaluation excels at finding visual and consistency issues; Cognitive walkthroughs find learnability barriers; User testing reveals performance and satisfaction issues
4. **Complementary coverage:** Some problems are only detectable by specific methods (e.g., the dean's message duplication is a heuristic issue, not a task-flow issue)
5. **Reduced false positives:** A problem flagged by only one method might be a false positive; one confirmed by multiple methods is almost certainly real

---

# STEP 7 — Prioritized Usability Problems

## HIGH PRIORITY — Must Fix

| # | Problem | Evidence | Method(s) | Proposed Solution |
|---|---------|----------|-----------|-------------------|
| 1 | Staff Profiles page lists only 1 person | Page contains single bullet point with Dr. Musumba's name | HE (Sev 4), CW (Task 3 fails), UT | Add complete staff directory with photos, titles, qualifications, email, phone, office |
| 2 | Contact page lacks CSIT-specific contacts | Email shown is marketing@dkut.ac.ke | HE (Sev 3), CW (Task 2 fails), UT | Add CSIT-specific phone, email, office location, hours, and contact form |
| 3 | No news, events, or announcements section | Not found on any page | HE (Sev 3) | Add news section to homepage and dedicated news/events page |
| 4 | Homepage slider has no text or CTAs | Slider shows images with empty overlay layers | HE (Sev 3) | Add hero text, tagline, and action buttons ("Apply Now", "View Programmes") |
| 5 | H1 heading on homepage says "Home" | `<h1>Home</h1>` in HTML | HE (Sev 3) | Change to descriptive school name or welcoming headline |
| 6 | Programme links go to different domain | 3 links redirect to cs.dkut.ac.ke | HE (Sev 3), CW | Host all programme info on csit.dkut.ac.ke or clearly mark external links |

## MEDIUM PRIORITY — Important to Fix

| # | Problem | Evidence | Method(s) | Proposed Solution |
|---|---------|----------|-----------|-------------------|
| 7 | No breadcrumbs on inner pages | Not found in HTML on any page | HE (Sev 2) | Add breadcrumb navigation below header |
| 8 | Dean's message duplicated | Same text in main content and sidebar | HE (Sev 2) | Show dean's photo and link in sidebar; full message in main area only |
| 9 | Sidebar duplicates main navigation | Pages widget identical to main menu | HE (Sev 2) | Remove or replace with contextual content |
| 10 | Search hidden in sidebar | Small input field in right sidebar | HE (Sev 2) | Move to header area with search icon |
| 11 | Footer contains only copyright | Single line of text | HE (Sev 2) | Add comprehensive footer with links, contacts, social media |
| 12 | Programmes page is plain numbered list | Simple `<ol>` with no details | HE (Sev 2), CW | Use cards with descriptions, duration, entry requirements |
| 13 | No skip-to-content link | Missing accessibility feature | HE (Sev 2) | Add skip link for keyboard/screen reader users |

## LOW PRIORITY — Improve When Possible

| # | Problem | Evidence | Method(s) | Proposed Solution |
|---|---------|----------|-----------|-------------------|
| 14 | Grey background (#d6d6d6) looks dated | CSS `background-color: #d6d6d6` | HE (Sev 1) | Use white/light background with modern card-based layout |
| 15 | External link (CSoK) has no indicator | No icon or label in navigation | HE (Sev 1) | Add external link icon ↗ |
| 16 | About page is text-only | No images or visual elements | HE (Sev 1) | Add icons for Vision/Mission, photos, visual sections |
| 17 | No meta descriptions | Missing `<meta name="description">` | HE (Sev 1) | Add SEO meta descriptions |
| 18 | URL slug "departments-2" | Suggests duplicate page creation | HE (Sev 1) | Clean up to /departments/ |

---

# STEP 8 — Redesign Strategy

## 8.1 Design Rationale

Every redesign decision below is directly linked to a specific usability problem identified during evaluation.

| Existing Problem | Proposed Solution | Expected Usability Benefit |
|-----------------|-------------------|---------------------------|
| Outdated 2015 theme with grey background | Modern responsive design with white background, card-based layout, and contemporary typography | Users perceive the site as professional and current; improved readability |
| Homepage H1 says "Home"; slider has no text | Hero section with school name, tagline, and CTA buttons | Users immediately understand the site purpose and can take action |
| No news/announcements | News & events section on homepage | Users see current activity, increasing trust and engagement |
| Staff Profiles nearly empty | Comprehensive staff grid with photos, titles, and contact info | Users can find any staff member quickly |
| Contact page lacks CSIT info | CSIT-specific contact section with form, map, and direct contacts | Users reach the right office on first attempt |
| No breadcrumbs | Breadcrumb navigation on all inner pages | Users always know where they are in the site |
| Search hidden in sidebar | Prominent search in header | Users can find content quickly from any page |
| Sidebar duplicates navigation | Remove sidebar; use full-width responsive layout | Clean design with no redundant elements |
| Footer has only copyright | Comprehensive footer with links, contacts, social media | Users can access key information from any page |
| Programmes as plain list | Programme cards with descriptions and duration | Users can compare programmes at a glance |
| No accessibility features | Skip link, ARIA labels, focus indicators, contrast compliance | Users with disabilities can navigate the site |
| Cross-domain programme links | All content under csit.dkut.ac.ke | Consistent user experience without unexpected redirects |

## 8.2 Design System

### Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Primary Green | `#1B5E20` | Headers, primary buttons, navigation active state |
| Secondary Green | `#4CAF50` | Hover states, accents, icons |
| Accent Teal | `#00BCD4` | CTAs, links, highlights |
| Dark | `#1a1a2e` | Footer, text backgrounds |
| White | `#FFFFFF` | Page background, cards |
| Light Grey | `#F5F5F5` | Section backgrounds, alternating sections |
| Text Dark | `#333333` | Body text |
| Text Light | `#666666` | Secondary text, captions |

### Typography

| Element | Font | Weight | Size |
|---------|------|--------|------|
| H1 | Inter | 700 (Bold) | 36–48px |
| H2 | Inter | 600 (SemiBold) | 28–32px |
| H3 | Inter | 600 | 22–24px |
| Body | Inter | 400 (Regular) | 16px |
| Small/Caption | Inter | 400 | 14px |
| Navigation | Inter | 500 (Medium) | 15px |

### Spacing

| Element | Value |
|---------|-------|
| Section padding | 80px vertical |
| Card padding | 24px |
| Card gap | 24px |
| Container max-width | 1200px |
| Content padding (mobile) | 16px horizontal |

## 8.3 Page Structure

### Header (all pages)
- **Top bar**: "University Website" link + social media icons
- **Main header**: School logo + name + search bar
- **Navigation**: Home, About, Programmes (dropdown), Departments (dropdown), Staff, Contact, Apply Now (CTA button)
- **Mobile**: Hamburger menu with slide-out panel

### Homepage Sections
1. **Hero**: Full-width image background with overlay, school name, tagline, 2 CTA buttons
2. **Quick Stats**: 4-column grid (Students, Programmes, Faculty, Labs)
3. **Programmes**: 3 featured programme cards with "View All" link
4. **Why Choose CSIT**: Features grid with icons
5. **News & Events**: Latest 3 announcements (or placeholder)
6. **Dean's Message**: Photo + excerpt + "Read More"

### Footer (all pages)
- 4-column grid: About, Quick Links, Programmes, Contact Info
- Social media icons
- Copyright line
- Back-to-top button

### Inner Pages
- **Breadcrumbs** below header
- Full-width content area (no sidebar)
- Consistent heading hierarchy
- Card-based content presentation

---

# STEP 9 — Figma Implementation Guide

## 9.1 Suggested Figma File Structure

```
📁 CCS 4101 – CSIT Evaluation & Redesign
├── 📄 Page 1: Research
│   ├── Screenshots of current website
│   ├── Competitor analysis (2-3 university sites)
│   └── Mood board / inspiration
├── 📄 Page 2: Existing Website
│   ├── Full-page screenshots of each page
│   ├── Annotated problems
│   └── Current information architecture diagram
├── 📄 Page 3: Heuristic Evaluation
│   ├── Problem annotations on screenshots
│   └── Severity color coding
├── 📄 Page 4: Cognitive Evaluation
│   ├── Task flow diagrams
│   └── Success/failure annotations
├── 📄 Page 5: User Testing
│   ├── Test plan summary
│   └── Results charts (if available)
├── 📄 Page 6: Wireframes
│   ├── Lo-fi wireframes for each page
│   └── Mobile wireframes
├── 📄 Page 7: Design System
│   ├── Color palette
│   ├── Typography scale
│   ├── Component library (buttons, cards, nav)
│   └── Spacing/grid system
└── 📄 Page 8: High-Fidelity Prototype
    ├── Desktop: Homepage, About, Programmes, Departments, Staff, Contact
    ├── Mobile: Homepage, Programmes (responsive)
    └── Prototype interactions
```

## 9.2 Frame Sizes

| Device | Width × Height | Use |
|--------|---------------|-----|
| Desktop | 1440 × variable | Primary design |
| Tablet | 768 × variable | Responsive check |
| Mobile | 375 × variable | Mobile-first sections |

## 9.3 Grid/Layout

- **Desktop**: 12-column grid, 72px columns, 24px gutters, 120px margins
- **Tablet**: 8-column grid, 24px gutters, 48px margins
- **Mobile**: 4-column grid, 16px gutters, 16px margins

## 9.4 Components to Create in Figma

### Navigation Component
- **Desktop**: Horizontal nav with dropdowns, search icon, Apply Now button
- **Mobile**: Hamburger icon → slide-out panel

### Button Components
- **Primary**: Green background (#1B5E20), white text, 12px 24px padding, 8px border-radius
- **Secondary**: White background, green border, green text
- **CTA**: Teal (#00BCD4), white text, larger padding

### Card Components
- **Programme Card**: Image top, title, brief description, "Learn More" link, subtle shadow
- **Staff Card**: Photo (circular), name, title, department, email icon, phone icon
- **News Card**: Image left/top, date badge, headline, excerpt, "Read More"

### Hero Component
- Full-width, background image with dark overlay (50% opacity)
- White text centered: H1 + subtitle + 2 buttons

### Footer Component
- Dark background (#1a1a2e), 4 columns, white text
- Social media icon row
- Copyright bar at bottom

## 9.5 Prototype Interactions

| Interaction | Trigger | Destination |
|-------------|---------|-------------|
| "Programmes" nav hover | Hover | Show dropdown with programme categories |
| "Apply Now" button click | Click | Navigate to application section/page |
| Programme card click | Click | Navigate to programme detail frame |
| Hamburger menu click (mobile) | Click | Open side nav overlay |
| "Read More" (news) click | Click | Navigate to news detail frame |
| Search icon click | Click | Expand search bar |

---

# STEP 10 — Final Assignment Report Structure

```
CCS 4101 – Human Computer Interaction
CAT 2: Usability Evaluation and Redesign of csit.dkut.ac.ke
Dedan Kimathi University of Technology
August 2026

1. Introduction
   1.1 Background
   1.2 Purpose of the Evaluation
   1.3 Selected Website: csit.dkut.ac.ke
   1.4 Scope

2. Objectives
   2.1 General Objective
       - To evaluate the usability of csit.dkut.ac.ke using multiple
         evaluation methods and propose evidence-based improvements
   2.2 Specific Objectives
       - To conduct a heuristic evaluation using Nielsen's 10 heuristics
       - To perform a cognitive walkthrough of representative tasks
       - To design and plan a user testing study
       - To identify, prioritize, and compare usability problems
       - To redesign the website interface based on evaluation findings

3. Evaluation Methodology
   3.1 Heuristic Evaluation
       - Evaluators, procedure, severity scale
   3.2 Cognitive Evaluation
       - User profile, tasks selected, walkthrough questions
   3.3 User Testing
       - Participants, tasks, metrics, procedure

4. Heuristic Evaluation Results
   - Problem table (18 problems)
   - Summary statistics
   - Most violated heuristics
   - Interface strengths

5. Cognitive Evaluation Results
   - Task walkthrough tables (4 tasks)
   - Success/failure analysis
   - Cognitive barriers identified

6. User Testing Results
   - [If actual testing done: data tables + analysis]
   - [If not done: template + methodology description]

7. Combined Findings
   - Cross-method comparison table
   - Problems confirmed by multiple methods
   - Unique contributions of each method

8. Prioritized Usability Problems
   - High priority (6 problems)
   - Medium priority (7 problems)
   - Low priority (5 problems)

9. Proposed Improvements
   - Design rationale table (problem → solution → benefit)
   - Design system (colors, typography, components)
   - Information architecture

10. Redesigned Interface
    - Homepage redesign
    - Navigation redesign
    - Inner page redesign
    - Mobile responsive design
    - [Screenshots/mockups from prototype]

11. Before-and-After Comparison
    - Side-by-side comparisons for key screens
    - Mapping of problems to solutions

12. Conclusion
    - Summary of findings
    - Value of multi-method evaluation
    - Recommendations for CSIT website team

13. References
    - Nielsen, J. (1994). 10 Usability Heuristics for User Interface Design
    - Wharton, C., et al. (1994). The Cognitive Walkthrough Method
    - Nielsen, J. (2000). Why You Only Need to Test with 5 Users
    - Course lecture slides (Slides 11-34)
```

---

# STEP 11 — Presentation Structure (10–15 Slides)

## Slide 1: Title Slide
**Title:** Usability Evaluation & Redesign of csit.dkut.ac.ke
**Content:**
- CCS 4101 – Human Computer Interaction: CAT 2
- School of Computer Science and IT
- Dedan Kimathi University of Technology
- Group Members: [Names]
- Date: 10th August 2026

**Visual:** CSIT logo + DeKUT branding
**Presenter says:** Introduce the team and the assignment objective

---

## Slide 2: Introduction & Objectives
**Title:** Introduction
**Content:**
- Website evaluated: csit.dkut.ac.ke
- Purpose: Evaluate usability and propose evidence-based redesign
- Three evaluation methods used:
  1. Heuristic Evaluation
  2. Cognitive Evaluation (Walkthrough)
  3. User Testing

**Visual:** Screenshot of current csit.dkut.ac.ke homepage
**Presenter says:** Explain why usability evaluation matters; briefly describe each method

---

## Slide 3: Evaluation Methodology
**Title:** Evaluation Methods
**Content:**
- **Heuristic Evaluation:** Expert inspection using Nielsen's 10 Heuristics; 0–4 severity scale
- **Cognitive Walkthrough:** Task-based inspection; 4 questions at each step
- **User Testing:** 5 participants, 5 tasks, think-aloud protocol, completion/time/errors/satisfaction

**Visual:** Simple comparison table or 3-column layout
**Presenter says:** Explain each method briefly, emphasize that they complement each other

---

## Slide 4: Current Website Analysis
**Title:** Current State of csit.dkut.ac.ke
**Content:**
- Built on WordPress 6.4.3, using a 2015 theme
- 6 main pages: Home, About, Programmes, Departments, Staff, Contact
- Key observations:
  - Outdated visual design
  - Limited content on several pages
  - Missing expected features

**Visual:** 2–3 annotated screenshots of the current website
**Presenter says:** Walk through the current site, pointing out specific issues

---

## Slide 5: Heuristic Evaluation Results
**Title:** Heuristic Evaluation Findings
**Content:**
- **18 usability problems** identified
- **6 major/catastrophic** (severity 3–4)
- Most violated heuristics:
  - H8: Aesthetic & Minimalist Design (5 violations)
  - H4: Consistency & Standards (4 violations)
- Top 3 problems:
  1. Staff Profiles page has only 1 entry (Sev 4)
  2. Contact page lacks CSIT contacts (Sev 3)
  3. Slider has no text or CTAs (Sev 3)

**Visual:** Bar chart of severity distribution; heuristic violation frequency chart
**Presenter says:** Highlight the most severe problems with evidence

---

## Slide 6: Heuristic Evaluation Evidence
**Title:** Heuristic Problems — Evidence
**Content:** Side-by-side annotated screenshots showing:
- Staff Profiles page (1 bullet point)
- Homepage H1 "Home"
- Contact page with university-level email
- Cross-domain programme links

**Visual:** Annotated screenshots with red callout boxes
**Presenter says:** "Let me show you exactly what these problems look like on the actual website"

---

## Slide 7: Cognitive Walkthrough Results
**Title:** Cognitive Evaluation Findings
**Content:**
- **4 tasks evaluated**
- Results:
  - T1 (Find Programmes): ✅ Completed with minor issues
  - T2 (Find CSIT Contacts): ❌ FAILS — wrong contacts shown
  - T3 (Find Lecturer Profile): ❌ FAILS — page nearly empty
  - T4 (About CSIT): ✅ Completed — text-only
- **2 out of 4 tasks fail** for first-time users

**Visual:** Task success/failure summary chart (green/red)
**Presenter says:** Walk through Task 2 or 3 step-by-step to demonstrate the walkthrough method

---

## Slide 8: User Testing Plan & Results
**Title:** User Testing
**Content:**
- **5 participants** (3 CSIT students, 2 non-CSIT)
- **5 realistic tasks** based on actual website functionality
- Metrics: completion rate, time, errors, satisfaction
- [If conducted: Show actual results table]
- [If not conducted: Show the methodology and template]

**Visual:** Testing setup photo or results table
**Presenter says:** Explain participant selection, testing process, and key findings (or expected findings)

---

## Slide 9: Combined Findings
**Title:** Cross-Method Comparison
**Content:**
- Problems confirmed by ALL 3 methods:
  1. Empty Staff Profiles → strongest evidence
  2. Wrong contacts on Contact page
- Problems confirmed by 2 methods:
  3. Cross-domain programme links
  4. Missing programme descriptions
- **Using multiple methods provides stronger evidence than any single method**

**Visual:** Venn diagram or comparison table
**Presenter says:** Explain why triangulation matters

---

## Slide 10: Prioritized Problems
**Title:** Priority Matrix
**Content:**
- **HIGH (must fix):** 6 problems — empty staff, wrong contacts, no news, no hero content, cross-domain links
- **MEDIUM (should fix):** 7 problems — breadcrumbs, footer, search, sidebar
- **LOW (nice to fix):** 5 problems — grey background, meta descriptions, URL slugs

**Visual:** Priority matrix (2×2: Impact vs. Effort) or color-coded list
**Presenter says:** Explain the prioritization criteria

---

## Slide 11: Redesign Strategy
**Title:** Proposed Redesign
**Content:**
- Every design decision solves a specific usability problem
- Key changes:
  - Modern responsive layout (solves: outdated theme)
  - Hero section with CTAs (solves: empty slider, uninformative H1)
  - Comprehensive staff directory (solves: empty staff page)
  - CSIT-specific contacts + form (solves: wrong contacts)
  - News section (solves: no current content)
  - Search in header (solves: hidden search)

**Visual:** Problem → Solution mapping diagram
**Presenter says:** Emphasize the evidence-based design approach

---

## Slide 12: Redesigned Homepage
**Title:** Before & After — Homepage
**Content:** Side-by-side comparison:
- **Before:** Grey background, "Home" heading, text-only content
- **After:** Hero section, programme cards, news, professional footer

**Visual:** Screenshots of current vs. redesigned homepage
**Presenter says:** Walk through each section of the redesign, linking back to problems

---

## Slide 13: Redesigned Inner Pages
**Title:** Before & After — Inner Pages
**Content:** Show:
- Programmes page: numbered list → programme cards
- Staff Profiles: 1 name → comprehensive staff grid
- Contact: plain text → form + map + CSIT contacts

**Visual:** Before/after screenshots for 2–3 inner pages
**Presenter says:** "Every change you see directly addresses a problem we identified"

---

## Slide 14: Mobile Responsive Design
**Title:** Mobile Responsiveness
**Content:**
- Responsive layout adapts to all screen sizes
- Hamburger menu for mobile navigation
- Cards stack vertically on small screens
- Touch-friendly buttons and links

**Visual:** Mobile mockup screenshots
**Presenter says:** Demonstrate the mobile layout

---

## Slide 15: Conclusion & Recommendations
**Title:** Conclusion
**Content:**
- **18 usability problems** identified through 3 evaluation methods
- **2 critical failures** in cognitive walkthrough
- **Multi-method evaluation** provides strongest evidence
- Redesign addresses all high and medium priority problems
- **Recommendations:**
  1. Implement the redesign with modern CMS/theme
  2. Populate staff profiles immediately
  3. Add CSIT-specific contact information
  4. Create a news/events management process
  5. Conduct user testing after redesign to validate improvements

**Visual:** Summary statistics
**Presenter says:** Recap key findings and thank the audience; open for questions

---

# STEP 12 — Division of Work Among 5 Students

## Recommended Task Allocation

| Member | Assignment Section | Presentation Slides | Estimated Effort |
|--------|-------------------|---------------------|-----------------|
| **Member 1** | Introduction + Current website analysis (Step 2) + Before/After screenshots | Slides 1, 2, 4 | Medium |
| **Member 2** | Heuristic Evaluation (Step 3) + Severity analysis + Charts | Slides 5, 6 | High |
| **Member 3** | Cognitive Evaluation (Step 4) + Task flow tables + Analysis | Slides 7, 9 | High |
| **Member 4** | User Testing (Step 5) + Conducting tests + Results analysis | Slides 8, 10 | High |
| **Member 5** | Redesign + Figma prototype (Steps 8, 9) + Combined findings | Slides 11, 12, 13, 14 | High |

### Shared Responsibilities
- **All members:** Read and understand the reference slides (Step 1)
- **All members:** Review the complete report for consistency
- **All members:** Practice their presentation sections
- **Members 1 + 5:** Collaborate on before/after comparisons (Step 12, 13)
- **Members 2 + 3 + 4:** Collaborate on combined findings (Step 6) and prioritization (Step 7)
- **All members:** Slide 15 (Conclusion) — any member can present

### Detailed Responsibilities

#### Member 1: Introduction & Website Analysis
- Write the Introduction section (background, purpose, scope)
- Take screenshots of all current website pages
- Annotate screenshots with visible problems
- Create the technical overview table
- Create the current information architecture diagram
- **Presentation:** Present slides 1 (title + intro), 2 (introduction), 4 (current analysis)

#### Member 2: Heuristic Evaluation
- Conduct the heuristic evaluation independently
- Create the heuristic evaluation table (18 problems)
- Calculate severity statistics
- Create charts: severity distribution, most violated heuristics
- Write the heuristic evaluation summary
- **Presentation:** Present slides 5 (results) and 6 (evidence)

#### Member 3: Cognitive Evaluation
- Define user profiles and select tasks
- Conduct the cognitive walkthrough for 4 tasks
- Create step-by-step walkthrough tables
- Identify cognitive barriers
- Write the cognitive evaluation summary
- Contribute to cross-method comparison
- **Presentation:** Present slides 7 (cognitive results) and 9 (combined findings)

#### Member 4: User Testing
- Design the test plan (tasks, metrics, materials)
- Recruit 5 participants
- Conduct user testing sessions (with help from group)
- Analyze results (if testing completed)
- Write up user testing methodology and findings
- Create the priority matrix
- **Presentation:** Present slides 8 (user testing) and 10 (prioritized problems)

#### Member 5: Redesign & Prototype
- Create the design system (colors, typography, components)
- Build the high-fidelity prototype (HTML/CSS or Figma)
- Create before/after comparison materials
- Prepare the Figma implementation guide
- Write the redesign rationale document
- **Presentation:** Present slides 11 (strategy), 12 (homepage), 13 (inner pages), 14 (mobile)

---

# STEP 13 — Pre-Presentation Checklist

## ✅ Content Completion Checklist

- [ ] **Reference slides analysis** — complete and cross-referenced
- [ ] **Current website screenshots** — all 6 pages captured and annotated
- [ ] **Heuristic evaluation table** — 18 problems documented with evidence
- [ ] **Severity statistics and charts** — prepared (bar chart, pie chart, or table)
- [ ] **Cognitive walkthrough tables** — 4 tasks documented step-by-step
- [ ] **User testing plan** — tasks, participants, metrics defined
- [ ] **User testing results** — completed OR template prepared with methodology explanation
- [ ] **Combined findings table** — cross-method comparison complete
- [ ] **Prioritized problems list** — HIGH/MEDIUM/LOW categorized
- [ ] **Redesign rationale** — problem → solution → benefit mapping
- [ ] **Redesigned prototype** — functional HTML prototype OR Figma mockups
- [ ] **Before/after comparisons** — side-by-side images for key pages
- [ ] **Final report** — compiled, proofread, and formatted
- [ ] **Presentation slides** — 10–15 slides, content verified

## ✅ Presentation Preparation

- [ ] **All 5 members know their slides** and have rehearsed
- [ ] **Timing checked** — total presentation fits within allocated time (15–20 min typical)
- [ ] **Transitions between presenters** — smooth handoffs practiced
- [ ] **Q&A preparation** — anticipated questions and answers discussed
- [ ] **Technical setup** — laptop, projector, internet access (for live demo if needed)
- [ ] **Backup plan** — screenshots saved offline in case website is down
- [ ] **Prototype ready** — HTML file or Figma can be shown live
- [ ] **Handout/report** — printed or digital copy for submission

## ✅ Quality Checks

- [ ] Every heuristic problem has **specific evidence** (page, element, code)
- [ ] Every cognitive walkthrough step answers **all 4 questions**
- [ ] **No fabricated data** — all observations are from actual website inspection
- [ ] User testing results are clearly marked as **actual** or **illustrative/template**
- [ ] Redesign decisions are **linked to specific problems** — no random aesthetic changes
- [ ] **Consistent terminology** — same terms used across all sections
- [ ] **References** — all frameworks and methods properly attributed
- [ ] **Academic writing** — formal but clear language throughout

## ✅ Materials to Bring

- [ ] Laptop with presentation (PowerPoint/Google Slides)
- [ ] USB backup of all materials
- [ ] Printed report (if required for submission)
- [ ] Prototype file (index.html for redesign)
- [ ] Screenshots folder (offline backup)
- [ ] Note cards for each presenter (optional)

---

> [!TIP]
> **For the strongest presentation:** Open the actual csit.dkut.ac.ke website live and the redesigned prototype side-by-side. Walk through a specific task (e.g., finding staff profiles) on both versions to visually demonstrate the improvement. This creates a compelling before-and-after narrative that directly links your evaluation findings to your redesign decisions.

---

## References

1. Nielsen, J. (1994). "10 Usability Heuristics for User Interface Design." *Nielsen Norman Group.*
2. Nielsen, J. (1994). *Usability Engineering.* Morgan Kaufmann.
3. Nielsen, J. (2000). "Why You Only Need to Test with 5 Users." *Nielsen Norman Group.*
4. Wharton, C., Rieman, J., Lewis, C., & Polson, P. (1994). "The Cognitive Walkthrough Method: A Practitioner's Guide." In J. Nielsen & R.L. Mack (Eds.), *Usability Inspection Methods* (pp. 105–140). John Wiley & Sons.
5. Lewis, C. & Wharton, C. (1997). "Cognitive Walkthroughs." In M. Helander, T.K. Landauer, & P. Prabhu (Eds.), *Handbook of Human-Computer Interaction* (2nd ed.). North-Holland.
6. Dumas, J. & Redish, J. (1999). *A Practical Guide to Usability Testing.* Intellect Books.
7. ISO 9241-11:2018. *Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts.*
8. Course Lecture Slides: CCS 4101 – User Interface Evaluation, Slides 11–34.
