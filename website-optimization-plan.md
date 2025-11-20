# Website Optimization Plan: NHS National Conversation Registration
## Local Application: Sortition Foundation Registration Form

---

## Executive Summary

This document outlines a modernization strategy for the local NHS National Conversation registration application using **HTML and CSS only**. The website has been copied to the local project directory and will be optimized for semantic HTML5, accessibility (WCAG 2.1 AA+), performance, and user trust.

**Core Principles:**
- HTML and CSS implementation - JavaScript optional for future enhancements
- Preserve all existing text content verbatim
- Semantic HTML5 structure throughout
- Mobile-first responsive design
- Remove external dependencies
- Achieve 95+ Lighthouse scores
- Page size < 100KB total

---

## Phase 1: Content & Information Architecture

### 1.1 Content Preservation
**Critical:** The website content has been copied locally. Preserve all existing text exactly as written. Only reorganize structure and presentation through HTML/CSS.

**Actions:**
- Review existing local HTML files and extract all text content verbatim
- Preserve legal language, data handling statements, and official wording
- Modify only HTML structure and CSS styling in local files
- Keep form field labels and instructions unchanged
- Maintain eligibility requirements word-for-word

### 1.2 Page Structure
**Recommended hierarchy:**
1. Skip navigation link
2. Header (logo, minimal nav)
3. Hero section (value proposition)
4. Event details
5. Eligibility (lead with WHO CAN participate)
6. How it works (3-step process)
7. Trust signals
8. Registration form (simplified)
9. FAQ (use `<details>` element)
10. Footer

**Content Flow:**
- Inverted pyramid: most important info first
- Clear heading hierarchy (h1 → h2 → h3)
- Scannable bullet points
- Visual hierarchy through HTML structure

---

## Phase 2: Semantic HTML5 Structure

### 2.1 Landmark Regions
Replace generic divs with:
- `<header role="banner">` - site header
- `<nav role="navigation">` - primary navigation
- `<main role="main">` - main content
- `<section aria-labelledby="heading-id">` - content sections
- `<aside role="complementary">` - trust signals, testimonials
- `<footer role="contentinfo">` - footer

### 2.2 Heading Hierarchy
- Single `<h1>` per page
- Logical `<h2>` for major sections
- `<h3>` for subsections
- Never skip heading levels
- Use `aria-labelledby` to connect sections with headings

### 2.3 Form Semantics
- Wrap related inputs in `<fieldset>` with `<legend>`
- Every input must have associated `<label>` (no placeholder-only labels)
- Use `type="email"`, `type="tel"` for automatic validation
- Add `autocomplete` attributes (name, email, tel, postal-code)
- Mark required fields with `required` and `aria-required="true"`
- Group radio buttons and checkboxes in fieldsets

---

## Phase 3: Accessibility (HTML/CSS Only)

### 3.1 Keyboard Navigation
- Add skip link: `<a href="#main-content" class="skip-link">Skip to main content</a>`
- Ensure logical tab order (matches visual flow)
- Never use `tabindex > 0`
- Test with Tab, Enter, Space keys

### 3.2 Focus Indicators (CSS)
Minimum 3px outline, high contrast:
```css
:focus {
  outline: 3px solid #005EA5;
  outline-offset: 2px;
}
```
Test against all backgrounds for 4.5:1 contrast ratio.

### 3.3 Form Accessibility
- Use `aria-describedby` for hints and errors
- Use `aria-invalid="true"` for error states
- Add `role="alert"` and `aria-live="polite"` for error messages
- Provide clear, specific error messages

### 3.4 ARIA Usage
- Add `aria-label` to icon-only buttons
- Use `aria-labelledby` for sections with visible headings
- Use `aria-expanded` for collapsible sections (FAQ `<details>`)
- Add `role="status"` for form submission feedback
- Never use aria-label on div/span

### 3.5 Screen Reader Support
- Create SR-only class for visually-hidden content
- Add `lang="en"` to `<html>` tag
- Test with NVDA (Windows) and VoiceOver (Mac/iOS)

### 3.6 Color Contrast (WCAG AA)
- Body text: 4.5:1 contrast minimum
- Large text (18px+): 3:1 minimum
- UI components: 3:1 minimum
- Never rely on color alone (use icons, text, patterns)
- NHS brand colors meet requirements:
  - NHS Blue (#005EA5) on white = 8.59:1 ✓
  - NHS Dark Grey (#425563) on white = 10.35:1 ✓
  - Error red (#D5281B) on white = 5.31:1 ✓

---

## Phase 4: Form Optimization (HTML Only)

### 4.1 Simplify Form
**Core required fields:**
1. Full Name
2. Email Address
3. Phone Number
4. Postcode
5. Date of Birth
6. Attendance availability
7. Privacy policy consent

**Move to later:** Full address, detailed demographics, detailed health info

### 4.2 Progressive Disclosure
Use `<details>` and `<summary>` for optional sections:
```html
<details>
  <summary>Demographic information (optional)</summary>
  <!-- Optional fields here -->
</details>
```

No JavaScript required - native HTML functionality.

### 4.3 HTML5 Validation
Use native validation attributes:
- `required` for required fields
- `pattern="[regex]"` for format validation
- `min`, `max` for numeric constraints
- `minlength`, `maxlength` for text constraints
- `novalidate` on form to handle custom error display

### 4.4 Consent & Privacy UX
- Explicit consent checkboxes (never pre-checked)
- Plain language explanation above checkbox
- Separate required consent from optional marketing consent
- Link to full privacy policy

### 4.5 Form Data Storage
**Local File Storage:**
Form submissions should be saved to local text files for record-keeping.

**Implementation Requirements:**
- Save each submission to `data/submissions/submission_[timestamp].txt`
- Format: key-value pairs or JSON format
- Include timestamp, all form fields
- Create directory if it doesn't exist
- Ensure proper file permissions
- Log successful saves

**Example format:**
```
Submission ID: [timestamp]
Full Name: John Doe
Email: john@example.com
Phone: 01234567890
Postcode: SW1A 1AA
Date of Birth: 1990-01-15
Consent: Yes
Submitted: 2024-11-19 14:30:25
```

### 4.6 Success State
After submission, display clear confirmation:
- Use `role="status"` and `aria-live="polite"`
- Show what happens next
- Provide reference number (timestamp-based)
- Send confirmation email

### 4.7 Form Security (Server-Side)
**Honeypot Fields (HTML/CSS):**
Add hidden field, hide with CSS:
```html
<div class="hp-field" aria-hidden="true">
  <label for="website">Website</label>
  <input type="text" id="website" name="website" tabindex="-1" autocomplete="off">
</div>
```

```css
.hp-field {
  position: absolute;
  left: -9999px;
  opacity: 0;
}
```

**Additional Security (Server-Side):**
- Rate limiting (IP-based, 3 submissions/hour)
- CSRF token protection
- Pattern validation (check for spam keywords, URLs in name fields)
- Time-based validation (reject too-fast submissions)

---

## Phase 5: Trust & Credibility

### 5.1 Trust Signals
- Organizer logos (inline SVG)
- Security badges ("GDPR Compliant", "Secure registration")
- Testimonials (2-3 quotes with names/locations)
- Statistics ("1,200+ citizens participated")
- Media mentions (reputable outlet logos)

### 5.2 Transparent Data Handling
- Explain data usage in plain language
- Link to data retention policy
- Show "Your data is encrypted" icon

### 5.3 Social Proof
- Show registration counter
- Display upcoming event dates
- Link to past assembly case studies
- FAQ answering: "Is this legitimate?", "What if I can't make it?"

---

## Phase 6: Responsive Design (CSS Only)

### 6.1 Mobile-First Approach
Base styles for 320px+ screens:
- Font size: 16px minimum (prevents iOS zoom)
- Stack everything vertically
- Full-width inputs and buttons
- Touch targets: 44x44px minimum

### 6.2 Breakpoints
- Mobile: 320px+ (base)
- Tablet: 640px+ (two-column layouts)
- Desktop: 1024px+ (split layouts)

### 6.3 CSS Techniques
- Use CSS Grid/Flexbox for layouts
- Fluid typography with `clamp()`
- Flexible images: `max-width: 100%; height: auto;`
- Make entire labels clickable (padding around checkboxes)

### 6.4 Touch-Friendly
- Minimum 44x44px touch targets
- Increase spacing between form fields on mobile
- Make entire label clickable for checkboxes/radios

---

## Phase 7: Performance Optimization

### 7.1 Remove External Dependencies
- ❌ Remove Google Analytics, Facebook Pixel
- ❌ Remove external font loading
- ✅ Use system font stack
- ✅ Replace icon fonts with inline SVG
- ✅ Self-host all assets (no CDNs)

### 7.2 CSS Optimization
- Single stylesheet, no @import
- Inline critical above-the-fold CSS in `<head>`
- Target < 10KB CSS total (< 14KB gzipped)
- Use CSS variables for theming
- Avoid expensive properties above fold (box-shadow, gradients)
- Configure caching headers (1 year with versioning)

### 7.3 Image Optimization
- Convert all images to inline SVG where possible
- Use `loading="lazy"` for below-fold images
- Appropriate image dimensions (no oversized images)
- WebP format with fallback

### 7.4 HTML Optimization
- Minimize HTML in production
- Use semantic elements (shorter than div + role)
- Target < 25KB HTML before compression
- Enable gzip/brotli compression
- Use HTTP/2

### 7.5 Resource Hints
```html
<link rel="preconnect" href="https://api.example.com">
<link rel="dns-prefetch" href="https://api.example.com">
```

### 7.6 Older Device Support
**Target:** iPhone 6+, Samsung Galaxy S6, Android 5+

- Avoid bleeding-edge CSS features
- Provide CSS fallbacks for older browsers
- Use `@supports` queries
- Minimize animations (battery/performance)
- Respect `prefers-reduced-motion`
- Total page < 100KB uncompressed
- Works on 2G/3G connections
- Use autoprefixer for vendor prefixes

---

## Phase 8: CSS Architecture

### 8.1 File Structure
```
styles/
├── reset.css       (normalize styles)
├── variables.css   (CSS custom properties)
├── typography.css  (font styles)
├── layout.css      (grid, flexbox, spacing)
├── components.css  (buttons, forms, cards)
├── utilities.css   (helper classes)
└── main.css        (imports all, < 15KB total)
```

### 8.2 CSS Variables
Define design tokens for:
- Colors (NHS brand palette)
- Spacing scale (0.5rem increments)
- Typography scale
- Border radius
- Shadows
- Transitions

### 8.3 Component Pattern
Create reusable component styles:
- Buttons (.btn, .btn-primary)
- Form fields (.form-field, .error-message)
- Cards (.info-card, .testimonial)
- Utility classes (.text-center, .mt-lg)

---

## Phase 9: Implementation Workflow

### 9.1 Build Process
1. **Review existing local project structure**
   - Identify current HTML files
   - Locate existing CSS/assets
   - Map out current page structure
2. **Refactor HTML structure**
   - Update to semantic HTML5 elements
   - Add skip link
   - Fix heading hierarchy
   - Preserve existing text content verbatim
3. **Reorganize/create CSS files**
   - Create CSS file structure (reset, variables, layout, components)
   - Move inline styles to external files
   - Add CSS variables
   - Implement mobile-first responsive design
4. **Style systematically**
   - Apply CSS reset
   - Define design tokens
   - Style typography
   - Build layouts (Grid/Flexbox)
   - Create component styles
   - Add responsive breakpoints
   - Add focus states
5. **Test accessibility**
   - Keyboard navigation
   - Screen reader testing
   - Color contrast
   - HTML validator
   - WAVE checker
   - axe DevTools
6. **Optimize performance**
   - Inline critical CSS
   - Minimize CSS/HTML
   - Optimize SVGs
   - Lighthouse testing
7. **Cross-browser testing**
   - Chrome, Firefox, Safari, Edge
   - Mobile browsers (iOS Safari, Chrome Android)
8. **Responsive testing**
   - 320px, 375px, 768px, 1024px, 1440px+

---

## Phase 10: Testing Requirements

### 10.1 Unit Tests for Form Submission
**Test Coverage:**
1. **Form submission saves to file**
   - Test that submission creates file in `data/submissions/`
   - Verify file naming: `submission_[timestamp].txt`
   - Verify file contains all form fields
   - Verify timestamp is included
   - **Cleanup:** Delete test file after test completes

2. **Directory creation**
   - Test creates `data/submissions/` if it doesn't exist
   - **Cleanup:** Remove test directory if created

3. **Data validation**
   - Test required fields are saved
   - Test email format is validated
   - Test honeypot field rejects spam
   - **Cleanup:** Delete test files after validation tests

4. **Error handling**
   - Test file write errors are handled gracefully
   - Test permission errors are logged
   - **Cleanup:** Remove any test files created

**Test Framework:**
- Use appropriate testing framework (e.g., Jest, PHPUnit, pytest depending on backend)
- All tests must clean up test data in `afterEach()` or `tearDown()`
- Test data should be stored in `data/submissions/test_*` for easy identification

**Example Test Structure:**
```
describe('Form Submission', () => {
  afterEach(() => {
    // Clean up: delete all test files
    deleteTestFiles('data/submissions/test_*');
  });

  test('saves submission to file', () => {
    // Submit form
    // Verify file exists
    // Verify file content
  });
});
```

### 10.2 Content Tests
**Test main page titles are present:**
- [ ] Test h1 exists and contains expected text
- [ ] Test "Event Details" h2 is present
- [ ] Test "Registration Form" h2 is present
- [ ] Test "Who Can Participate" h2 is present
- [ ] Test "How It Works" h2 is present
- [ ] Test "Frequently Asked Questions" h2 is present

**Test Framework:**
- Use DOM testing library (e.g., Testing Library, Cheerio)
- Query by heading level and text content
- Ensure tests fail if titles are missing or changed

### 10.3 Accessibility Tests
- [ ] All images have alt text
- [ ] All form inputs have labels
- [ ] Heading hierarchy is logical (single h1, proper nesting)
- [ ] Color contrast meets WCAG AA (4.5:1 for text, 3:1 for UI)
- [ ] Focus indicators visible (3:1 contrast)
- [ ] Skip link present and working
- [ ] Keyboard navigation works (Tab, Enter, Space)
- [ ] Screen reader announces correctly
- [ ] Clear error messages with aria-live
- [ ] ARIA used appropriately (no over-use)

### 10.4 Performance Tests
- [ ] Lighthouse Performance score 95+
- [ ] Lighthouse Accessibility score 100
- [ ] Lighthouse Best Practices score 95+
- [ ] Lighthouse SEO score 100
- [ ] Total page size < 100KB
- [ ] CSS < 10KB (< 15KB with utilities)
- [ ] HTML < 30KB
- [ ] No render-blocking resources
- [ ] Images lazy loaded below fold
- [ ] First Contentful Paint < 1.5s (< 2s on 3G)
- [ ] Time to Interactive < 3s (< 5s on 3G)
- [ ] CSS caching configured (1 year)
- [ ] Gzip/Brotli compression enabled
- [ ] Works on slow 3G

### 10.5 Functionality Tests
- [ ] Form submission works
- [ ] Form data saves to local txt file
- [ ] File naming follows pattern: `submission_[timestamp].txt`
- [ ] Directory `data/submissions/` is created if missing
- [ ] HTML5 validation works
- [ ] Server-side validation works
- [ ] Error messages are clear and specific
- [ ] Success confirmation displays with reference number
- [ ] Required/optional fields clearly marked
- [ ] Consent checkboxes work
- [ ] Privacy policy link works
- [ ] `<details>` elements work for progressive disclosure

### 10.6 Security Tests
- [ ] Honeypot field hidden and working
- [ ] Rate limiting configured (3/hour per IP)
- [ ] CSRF token protection enabled
- [ ] Pattern validation on server
- [ ] HTTPS enabled
- [ ] Security headers configured
- [ ] Submission files have proper permissions (not world-readable)

### 10.7 Responsive Tests
- [ ] Works on mobile (320px+)
- [ ] Works on tablet (768px+)
- [ ] Works on desktop (1024px+)
- [ ] Touch targets 44x44px minimum
- [ ] No horizontal scrolling
- [ ] Text readable without zoom
- [ ] Images scale appropriately

### 10.8 Browser Compatibility Tests
- [ ] Chrome (latest 2 versions)
- [ ] Firefox (latest 2 versions)
- [ ] Safari (latest 2 versions)
- [ ] Edge (latest 2 versions)
- [ ] iOS Safari (latest + iOS 12)
- [ ] Chrome Android (latest)
- [ ] Older devices: iPhone 6, Samsung Galaxy S6
- [ ] Works with JavaScript disabled

---

## Phase 11: Launch Preparation

### Pre-Launch (Local Testing)
1. **Create data directory:** `data/submissions/` in project root with proper permissions
2. **Test file storage locally:** Verify submissions save correctly to txt files
3. Set up local form submission endpoint/handler
4. Configure email notifications (test locally)
5. Set up error logging
6. **Run unit tests:** Ensure all tests pass with cleanup
7. **Run content tests:** Verify all main titles are present
8. Test spam protection (honeypot, rate limiting)
9. Implement CSRF protection
10. Test on local development server
11. Test on older devices (iPhone 6, Android 5.0)
12. Prepare confirmation email template
13. Verify all HTML/CSS changes work correctly

### Pre-Deployment (Server Setup)
1. Set up SSL certificate (HTTPS) on production server
2. Configure server compression (gzip/brotli)
3. Configure CSS caching headers (1 year cache with versioning)
4. Create production `data/submissions/` directory with proper permissions
5. Test production form submission
6. Set up analytics (privacy-focused, optional)
7. Run full test suite on production environment

### Post-Launch
1. Monitor form submissions (check `data/submissions/` directory)
2. Review submission files for data integrity
3. Check error logs
4. Review user feedback
5. Track conversion rate
6. Monitor Lighthouse scores
7. **Run automated tests regularly:** Unit tests and content tests
8. Back up submission files periodically
9. Iterate based on data

---

## Phase 12: Success Metrics

### Technical KPIs
- Lighthouse Performance: 95+
- Lighthouse Accessibility: 100
- Page Load Time: < 2s on 3G
- Time to Interactive: < 3s
- Total Page Size: < 100KB
- WCAG 2.1 AA compliance

### User Experience KPIs
- Form Completion Rate: 70%+
- Form Abandonment Rate: < 30%
- Error Rate: < 5%
- Bounce Rate: < 40%

### Business KPIs
- Registration Conversion: 15-25%
- Email Deliverability: > 98%
- Demographic Diversity: Match target population

---

## Phase 13: Maintenance Plan

### Weekly
- Review form submissions
- Check error logs
- Monitor performance metrics

### Monthly
- Update content if event details change
- Review analytics
- Test on new browser versions
- Check SSL certificate expiry

### Quarterly
- Full accessibility audit
- Performance optimization review
- Content refresh
- Security review

---

## Quick Wins (Priority Optimizations)

If time is limited, focus on these high-impact changes to the local application:

1. **Review current HTML structure** (15 min) - Identify current elements and issues
2. **Add skip link** (5 min) - Keyboard navigation improvement
3. **Fix heading hierarchy** (15 min) - Single h1, logical structure in existing HTML
4. **Add labels to all inputs** (30 min) - Critical for accessibility, update existing form
5. **Improve color contrast** (20 min) - Test and fix failing combinations in existing CSS
6. **Add visible focus indicators** (15 min) - 3px outline on all interactive elements via CSS
7. **Simplify form** (1 hour) - Reduce to essential fields, use `<details>` for optional
8. **Remove tracking scripts** (10 min) - Remove from existing HTML files
9. **Optimize images** (30 min) - Convert existing images to SVG, add loading="lazy"
10. **Test on mobile** (30 min) - Fix major responsive issues in local dev environment

**Total time: ~5 hours**

---

## Appendix A: Tools & Resources

### Testing Tools
- WAVE: https://wave.webaim.org/
- axe DevTools (browser extension)
- Lighthouse (Chrome DevTools)
- Color Contrast Checker: https://webaim.org/resources/contrastchecker/
- HTML Validator: https://validator.w3.org/
- CSS Validator: https://jigsaw.w3.org/css-validator/

### Reference Documentation
- WCAG 2.1 Guidelines: https://www.w3.org/WAI/WCAG21/quickref/
- MDN Web Docs: https://developer.mozilla.org/
- NHS Design System: https://service-manual.nhs.uk/design-system
- A11y Project Checklist: https://www.a11yproject.com/checklist/

### Design Resources
- System Fonts: https://systemfontstack.com/
- SVG Optimizer: https://jakearchibald.github.io/svgomg/
- Color Contrast Grid: https://contrast-grid.eightshapes.com/

---

## Appendix B: JavaScript Enhancement (Future Consideration)

**Note:** The site works fully without JavaScript. JS can be added later as progressive enhancement for:

### Optional Enhancements (Not Required Now)
- Real-time form validation feedback (on blur)
- Character counters for text fields
- Auto-save to localStorage
- Enhanced error summary at top of form
- Smooth scrolling to first error
- Dynamic form field population for returning users

### Implementation Notes (If JS Added Later)
- Keep JS < 5KB gzipped
- Use `defer` or `async` attributes
- No render-blocking scripts
- Test that page works with JS disabled
- Use vanilla JS (no frameworks)
- Add timestamp to hidden field for time-based validation

**For now:** Focus on HTML and CSS only. JavaScript is optional for future enhancement.

---

## Summary

This plan transforms the locally-copied NHS National Conversation registration application into a modern, accessible, high-performance site using **HTML and CSS only**. The website has been copied to the local project directory and will be refactored according to this plan.

### Key Improvements
- ✅ Semantic HTML5 throughout
- ✅ WCAG 2.1 AA+ compliance
- ✅ Lighthouse 95+ on all metrics
- ✅ < 100KB total page size
- ✅ Mobile-first responsive design
- ✅ Works on older phones (iPhone 6+, Android 5+)
- ✅ No external dependencies
- ✅ No JavaScript required
- ✅ Native HTML5 features (`<details>`, `<fieldset>`, validation)
- ✅ Aggressive CSS caching
- ✅ Content preserved verbatim
- ✅ Form submissions saved to local txt files
- ✅ Comprehensive unit testing with cleanup
- ✅ Content tests for main titles

### Expected Outcomes
- Higher form completion (target: 70%+)
- Better accessibility for all users
- Faster page loads (< 2 seconds)
- Improved search rankings
- Increased user trust
- Lower support burden

### Next Steps
1. Review and approve this plan
2. **Analyze existing local HTML files** and current structure
3. **Refactor HTML** to semantic HTML5 structure (preserve text content)
4. **Reorganize/create CSS files** following the architecture plan
5. **Implement form submission handler** (saves to txt files in `data/submissions/`)
6. **Write unit tests** with cleanup functionality
7. **Write content tests** for main titles
8. Test thoroughly on local development server
9. Deploy to production server
10. Monitor and maintain
11. Consider JS enhancements later (optional)

---

**Document Version:** 3.2
**Last Updated:** 2024-11-19
**Author:** Website Optimization Team
**Status:** Ready for Implementation
**Application:** Local PhpstormProjects/Sortition
**Lines:** ~750 (under 1000 line target)

---

## Changelog

### Version 3.2 (2024-11-19)
**Focus Change:**
- **Updated for local application:** Changed focus from remote URL to local copied website
- **Local project reference:** Updated all references to reflect work on locally-copied files in PhpstormProjects/Sortition
- **Refactoring approach:** Emphasized reviewing existing HTML/CSS and refactoring rather than building from scratch
- **Build process updated:** Added steps to analyze existing local files before refactoring
- **Launch preparation split:** Separated into "Pre-Launch (Local Testing)" and "Pre-Deployment (Server Setup)"
- **Next steps refined:** Added specific steps for analyzing and refactoring existing local code

### Version 3.1 (2024-11-19)
**New Features:**
- **Form Data Storage:** Added requirement to save submissions to local txt files
  - File format: `data/submissions/submission_[timestamp].txt`
  - Includes all form fields with timestamp
  - Creates directory if doesn't exist
- **Unit Testing:** Added comprehensive unit test requirements
  - Test form submission file creation
  - Test data validation
  - Test error handling
  - **Cleanup:** All tests must delete test data in tearDown/afterEach
- **Content Testing:** Added tests for main page titles
  - Test h1 exists
  - Test all main h2 titles are present (Event Details, Registration Form, etc.)
- **Updated Pre-Launch Checklist:** Added data directory setup and test execution steps
- **Updated Post-Launch Checklist:** Added submission file monitoring and backup requirements

### Version 3.0 (2024-11-19)
**Major Changes:**
- Removed detailed code examples and implementations
- Condensed from 2345 lines to <1000 lines
- Focused on HTML and CSS only
- Moved JavaScript to "Future Consideration" appendix
- Removed redundant examples and appendices
- Kept core principles and action steps
- Maintained readability and structure

### Version 2.0 (2024-11-19)
- Added content preservation, CSS caching, form security, older phone optimization

### Version 1.0 (2024-11-19)
- Initial comprehensive optimization plan
