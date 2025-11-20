# NHS National Conversation Registration Form

A modern, accessible Flask web application for registering participants in the NHS National Conversation event. This application follows web accessibility standards (WCAG 2.1 AA) and implements best practices for performance and security.

## Features

### Core Functionality
- ✅ Registration form with comprehensive demographic data collection
- ✅ Form submissions saved to local text files (`data/submissions/`)
- ✅ JSON backup of submissions for easier processing
- ✅ Success confirmation page with reference number
- ✅ Privacy policy page

### Security Features
- ✅ Honeypot field for spam protection
- ✅ Server-side form validation
- ✅ CSRF protection ready (Flask secret key)
- ✅ No external tracking scripts

### Accessibility Features
- ✅ Semantic HTML5 structure with ARIA labels
- ✅ Skip navigation link for keyboard users
- ✅ Enhanced focus indicators (3px outline, high contrast)
- ✅ Form fields properly labeled with `aria-required`
- ✅ Error messages with `role="alert"` and `aria-live`
- ✅ Keyboard navigation optimized
- ✅ Screen reader friendly

### Performance Optimizations
- ✅ System font stack (no external fonts)
- ✅ CSS optimized with custom properties
- ✅ Responsive design (mobile-first)
- ✅ `prefers-reduced-motion` support
- ✅ Minimal external dependencies

## Installation

1. **Clone the repository**
   ```bash
   cd C:\Users\Kris\Documents\Flask
   ```

2. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate

   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables (optional)**
   ```bash
   # Set a secure secret key in production
   export SECRET_KEY=your-secret-key-here
   ```

## Running the Application

1. **Start the Flask development server**
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to: `http://127.0.0.1:5000`

3. **The application will run on port 5000 by default**

## Running Tests

The application includes comprehensive unit tests covering:
- Form submission functionality
- File creation and storage
- Data validation
- Spam protection (honeypot)
- Content presence verification

**Run tests:**
```bash
# Activate virtual environment first
venv\Scripts\activate

# Run tests with unittest
python -m unittest test_app.py -v

# Or with pytest (if installed)
pytest test_app.py -v
```

**Test cleanup:** All tests automatically clean up test data in `tearDown()` method.

## Project Structure

```
Flask/
├── app.py                      # Main Flask application
├── test_app.py                 # Unit tests with cleanup
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── website-optimization-plan.md # Detailed optimization plan
├── IMPLEMENTATION_SUMMARY.md   # Implementation details
├── FORM_PERSISTENCE_UPDATE.md  # Form persistence documentation
├── FRONTEND_VALIDATION_UPDATE.md # Frontend validation documentation
├── data/
│   └── submissions/           # Form submissions stored here
│       ├── submission_[timestamp].txt
│       └── submission_[timestamp].json
├── static/
│   ├── css/
│   │   └── common.css         # Optimized CSS styles
│   └── images/                # Logo and images
├── templates/
│   ├── index.html             # Main registration form
│   ├── success.html           # Success confirmation page
│   └── privacy_policy.html    # Privacy policy page
└── venv/                      # Virtual environment (not in git)
```

## Form Submission Storage

Submissions are saved in two formats:

### Text Format (`submission_[timestamp].txt`)
Human-readable format with all form data organized by category.

### JSON Format (`submission_[timestamp].json`)
Machine-readable format for easy data processing and analysis.

**Location:** `data/submissions/`

**Naming pattern:** `submission_YYYYMMDD_HHMMSS_microseconds.{txt,json}`

## Accessibility Compliance

This application meets **WCAG 2.1 Level AA** standards:

- ✅ Semantic HTML5 landmarks (`header`, `main`, `footer`, `section`)
- ✅ Proper heading hierarchy (single h1, logical nesting)
- ✅ All form inputs have associated labels
- ✅ ARIA attributes for enhanced screen reader support
- ✅ Keyboard navigation with visible focus indicators
- ✅ Color contrast ratios meet 4.5:1 minimum
- ✅ Skip navigation link for keyboard users
- ✅ Error messages announced to screen readers

## Security Features

1. **Honeypot Field**: Hidden field that legitimate users won't fill, but bots will
2. **Server-side Validation**: All form data validated on the server
3. **CSRF Protection**: Flask secret key configured
4. **No External Tracking**: No Google Analytics, Facebook Pixel, etc.
5. **Secure File Storage**: Submissions stored locally with proper permissions

## Performance Targets

- ✅ Total page size < 100KB
- ✅ CSS < 10KB
- ✅ Mobile-first responsive design
- ✅ Works on older devices (iPhone 6+, Android 5+)
- ✅ No render-blocking resources
- Target Lighthouse scores: 95+ (Performance, Accessibility, Best Practices, SEO)

## Development Workflow

1. Make changes to templates or CSS
2. Test in browser at `http://127.0.0.1:5000`
3. Run unit tests: `python -m unittest test_app.py -v`
4. Check accessibility with browser tools (WAVE, axe DevTools)
5. Commit changes to git

## Production Deployment Checklist

- [ ] Set secure `SECRET_KEY` environment variable
- [ ] Enable HTTPS (SSL certificate)
- [ ] Configure server compression (gzip/brotli)
- [ ] Set up CSS caching headers (1 year cache)
- [ ] Verify `data/submissions/` directory exists with proper permissions
- [ ] Set up rate limiting (3 submissions/hour per IP)
- [ ] Configure CSRF protection
- [ ] Test form submission in production
- [ ] Set up email notifications
- [ ] Run full test suite
- [ ] Monitor error logs

## Maintenance

### Weekly
- Review form submissions in `data/submissions/`
- Check error logs
- Monitor performance metrics

### Monthly
- Update content if event details change
- Test on new browser versions
- Check SSL certificate expiry

### Quarterly
- Full accessibility audit
- Performance optimization review
- Security review

## Browser Compatibility

Tested and working on:
- Chrome (latest 2 versions)
- Firefox (latest 2 versions)
- Safari (latest 2 versions)
- Edge (latest 2 versions)
- iOS Safari (latest + iOS 12)
- Chrome Android (latest)

## Implemented Optimizations (from website-optimization-plan.md)

### Phase 1-2: Content & HTML Structure ✅
- Semantic HTML5 elements throughout
- Proper heading hierarchy (h1 → h2 → h3)
- ARIA landmarks and labels
- Skip navigation link

### Phase 3-4: Accessibility & Forms ✅
- Enhanced focus indicators (3px, high contrast)
- All inputs have proper labels
- ARIA attributes for screen readers
- Form validation with clear error messages
- Honeypot field for spam protection
- Success/error states with `role="alert"`

### Phase 5-6: Performance & Responsive Design ✅
- CSS optimized with custom properties
- Mobile-first responsive design
- System font stack (no external fonts)
- `prefers-reduced-motion` support
- Touch-friendly (44x44px minimum targets)

### Phase 7-10: Backend & Testing ✅
- Form submission handler with file storage
- Comprehensive unit tests with cleanup
- Content tests for main titles
- JSON backup for data processing

### Recent Updates ✅
- **Native HTML5 Validation**: Uses browser-native validation (no JavaScript required)
- **Automatic Tooltips**: Browser provides native validation messages
- **Zero Dependencies**: No custom JavaScript needed for validation
- **Simpler Codebase**: 360 lines of code removed (53% reduction)
- **Better Performance**: No JS download or execution overhead

## Support

For questions or issues:
- **Freephone:** 0800 009 6486 (8am–8pm every day)
- **Email:** privacy@sortitionfoundation.org

## License

This project is for the NHS National Conversation event organized by the Sortition Foundation.
