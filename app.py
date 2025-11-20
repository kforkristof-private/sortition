from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import os
import json
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# Ensure data directory exists
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data', 'submissions')
os.makedirs(DATA_DIR, exist_ok=True)

def validate_form_data(form):
    """
    Validates all form fields and returns a list of errors.
    Returns empty list if validation passes.
    """
    errors = []

    # Required text fields
    required_fields = {
        'first_name': 'First Name',
        'last_name': 'Last Name',
        'email': 'Email',
        'phone': 'Phone',
        'address1': 'Address Line 1',
        'city': 'City',
        'postcode': 'Post Code',
        'gender': 'Gender',
        'dob': 'Date of Birth',
        'ethnicity': 'Ethnicity',
        'health': 'Health Status',
        'nhs_satisfaction': 'NHS Satisfaction',
        'education': 'Education'
    }

    # Check required fields are not empty
    for field, label in required_fields.items():
        value = form.get(field, '').strip()
        if not value:
            errors.append(f"{label} is required")

    # Validate email format
    email = form.get('email', '').strip()
    if email:
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            errors.append("Email address is not valid")

    # Validate postcode (numbers only)
    postcode = form.get('postcode', '').strip()
    if postcode:
        if not re.match(r'^[0-9]+$', postcode):
            errors.append("Post Code must contain only numbers")

    # Validate date of birth format
    dob = form.get('dob', '').strip()
    if dob:
        try:
            datetime.strptime(dob, '%Y-%m-%d')
        except ValueError:
            errors.append("Date of Birth must be in valid format (YYYY-MM-DD)")

    # Validate select field values
    valid_genders = ['female', 'male', 'nonbinary']
    if form.get('gender') not in valid_genders:
        errors.append("Gender selection is not valid")

    valid_ethnicities = ['asian', 'black', 'mixed', 'white-uk', 'white-irish', 'white-other', 'other']
    if form.get('ethnicity') not in valid_ethnicities:
        errors.append("Ethnicity selection is not valid")

    valid_health = ['limited-little', 'limited-lot', 'no']
    if form.get('health') not in valid_health:
        errors.append("Health status selection is not valid")

    valid_nhs_satisfaction = ['very-satisfied', 'quite-satisfied', 'neither', 'quite-dissatisfied', 'very-dissatisfied']
    if form.get('nhs_satisfaction') not in valid_nhs_satisfaction:
        errors.append("NHS satisfaction selection is not valid")

    valid_education = ['none', 'level1', 'level2', 'level3', 'level4', 'apprenticeship']
    if form.get('education') not in valid_education:
        errors.append("Education selection is not valid")

    # Validate required checkboxes
    if not form.get('attend'):
        errors.append("You must confirm that you can attend all dates")

    if not form.get('eligible'):
        errors.append("You must confirm that you are eligible to attend")

    if not form.get('consent'):
        errors.append("You must consent to the use of your data")

    return errors

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # Honeypot check - if filled, reject as spam (silently redirect)
    if request.form.get('website'):
        return redirect(url_for('index'))

    # Validate form data
    validation_errors = validate_form_data(request.form)
    if validation_errors:
        return render_template('index.html', errors=validation_errors)

    form_data = {
        'timestamp': datetime.now().isoformat(),
        'first_name': request.form.get('first_name', ''),
        'last_name': request.form.get('last_name', ''),
        'email': request.form.get('email', ''),
        'phone': request.form.get('phone', ''),
        'address1': request.form.get('address1', ''),
        'address2': request.form.get('address2', ''),
        'city': request.form.get('city', ''),
        'postcode': request.form.get('postcode', ''),
        'gender': request.form.get('gender', ''),
        'dob': request.form.get('dob', ''),
        'ethnicity': request.form.get('ethnicity', ''),
        'health': request.form.get('health', ''),
        'nhs_satisfaction': request.form.get('nhs_satisfaction', ''),
        'education': request.form.get('education', ''),
        'attend': request.form.get('attend', 'off'),
        'eligible': request.form.get('eligible', 'off'),
        'consent': request.form.get('consent', 'off'),
        'keep_informed': request.form.get('keep_informed', 'off')
    }

    # Generate submission ID
    submission_id = datetime.now().strftime('%Y%m%d_%H%M%S_%f')

    # Save to text file
    filename = f'submission_{submission_id}.txt'
    filepath = os.path.join(DATA_DIR, filename)

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"Submission ID: {submission_id}\n")
            f.write(f"Submitted: {form_data['timestamp']}\n")
            f.write("-" * 50 + "\n\n")
            f.write("PERSONAL INFORMATION\n")
            f.write(f"Name: {form_data['first_name']} {form_data['last_name']}\n")
            f.write(f"Email: {form_data['email']}\n")
            f.write(f"Phone: {form_data['phone']}\n")
            f.write(f"Address: {form_data['address1']}\n")
            if form_data['address2']:
                f.write(f"         {form_data['address2']}\n")
            f.write(f"         {form_data['city']}\n")
            f.write(f"         {form_data['postcode']}\n\n")
            f.write("DEMOGRAPHIC INFORMATION\n")
            f.write(f"Gender: {form_data['gender']}\n")
            f.write(f"Date of Birth: {form_data['dob']}\n")
            f.write(f"Ethnicity: {form_data['ethnicity']}\n")
            f.write(f"Health Status: {form_data['health']}\n")
            f.write(f"Education: {form_data['education']}\n\n")
            f.write("NHS SATISFACTION\n")
            f.write(f"Satisfaction Level: {form_data['nhs_satisfaction']}\n\n")
            f.write("CONSENT\n")
            f.write(f"Can Attend: {form_data['attend']}\n")
            f.write(f"Eligible: {form_data['eligible']}\n")
            f.write(f"Data Consent: {form_data['consent']}\n")
            f.write(f"Keep Informed: {form_data['keep_informed']}\n")

        # Also save JSON version for easier processing
        json_filepath = os.path.join(DATA_DIR, f'submission_{submission_id}.json')
        with open(json_filepath, 'w', encoding='utf-8') as f:
            json.dump(form_data, f, indent=2)

        return redirect(url_for('success', ref=submission_id))

    except Exception as e:
        app.logger.error(f"Error saving submission: {e}")
        return render_template('index.html', error='An error occurred. Please try again.')

@app.route('/success')
def success():
    ref = request.args.get('ref', '')
    return render_template('success.html', reference=ref)

@app.route('/privacy_policy')
def privacy_policy():
    return render_template('privacy_policy.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
