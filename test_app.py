import unittest
import os
import json
import shutil
from datetime import datetime
from app import app, DATA_DIR

class TestFormSubmission(unittest.TestCase):
    """Test suite for form submission functionality"""

    @classmethod
    def setUpClass(cls):
        """Set up test configuration"""
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        cls.client = app.test_client()
        cls.test_data_dir = os.path.join(os.path.dirname(__file__), 'data', 'submissions', 'test')

    def setUp(self):
        """Create test data directory before each test"""
        os.makedirs(self.test_data_dir, exist_ok=True)

    def tearDown(self):
        """Clean up test files after each test"""
        # Remove all test submission files
        if os.path.exists(DATA_DIR):
            for filename in os.listdir(DATA_DIR):
                if filename.startswith('submission_'):
                    filepath = os.path.join(DATA_DIR, filename)
                    try:
                        os.remove(filepath)
                    except Exception as e:
                        print(f"Error removing test file {filepath}: {e}")

        # Remove test directory
        if os.path.exists(self.test_data_dir):
            try:
                shutil.rmtree(self.test_data_dir)
            except Exception as e:
                print(f"Error removing test directory: {e}")

    def get_valid_form_data(self):
        """Return valid form data for testing"""
        return {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com',
            'phone': '01234567890',
            'address1': '123 Test Street',
            'address2': '',
            'city': 'London',
            'postcode': '12345',
            'gender': 'male',
            'dob': '1990-01-15',
            'ethnicity': 'white-uk',
            'health': 'no',
            'nhs_satisfaction': 'quite-satisfied',
            'education': 'level4',
            'attend': 'on',
            'eligible': 'on',
            'consent': 'on',
            'keep_informed': ''
        }

    def test_form_submission_creates_file(self):
        """Test that form submission creates a file in data/submissions/"""
        form_data = self.get_valid_form_data()

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=False)

        # Check redirect to success page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/success', response.location)

        # Verify file was created
        files = [f for f in os.listdir(DATA_DIR) if f.startswith('submission_') and f.endswith('.txt')]
        self.assertGreater(len(files), 0, "No submission file was created")

        # Verify file content
        txt_file = os.path.join(DATA_DIR, files[0])
        with open(txt_file, 'r', encoding='utf-8') as f:
            content = f.read()
            self.assertIn('John', content)
            self.assertIn('Doe', content)
            self.assertIn('john.doe@example.com', content)

    def test_form_submission_creates_json(self):
        """Test that form submission creates a JSON file"""
        form_data = self.get_valid_form_data()

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=False)

        # Verify JSON file was created
        json_files = [f for f in os.listdir(DATA_DIR) if f.startswith('submission_') and f.endswith('.json')]
        self.assertGreater(len(json_files), 0, "No JSON file was created")

        # Verify JSON content
        json_file = os.path.join(DATA_DIR, json_files[0])
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.assertEqual(data['first_name'], 'John')
            self.assertEqual(data['last_name'], 'Doe')
            self.assertEqual(data['email'], 'john.doe@example.com')

    def test_directory_creation(self):
        """Test that data/submissions/ directory is created if it doesn't exist"""
        # This is already tested by the app initialization, but we verify it exists
        self.assertTrue(os.path.exists(DATA_DIR), "Data directory was not created")

    def test_required_field_validation(self):
        """Test that required fields are validated"""
        form_data = self.get_valid_form_data()

        # Remove required field
        del form_data['first_name']

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=True)

        # Check for error
        self.assertIn(b'First Name is required', response.data)

    def test_form_data_persistence_on_error(self):
        """Test that form data is preserved when validation fails"""
        form_data = self.get_valid_form_data()

        # Remove required field to trigger error
        del form_data['first_name']

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=True)

        # Check that other fields are still populated
        self.assertIn(b'value="Doe"', response.data)  # last_name
        self.assertIn(b'value="john.doe@example.com"', response.data)  # email
        self.assertIn(b'value="01234567890"', response.data)  # phone
        self.assertIn(b'value="London"', response.data)  # city

    def test_select_options_preserved_on_error(self):
        """Test that select dropdown values are preserved on error"""
        form_data = self.get_valid_form_data()

        # Remove required field to trigger error
        del form_data['first_name']

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=True)

        # Check that select options are still selected
        self.assertIn(b'value="male" selected', response.data)  # gender
        self.assertIn(b'value="white-uk" selected', response.data)  # ethnicity
        self.assertIn(b'value="level4" selected', response.data)  # education

    def test_checkboxes_preserved_on_error(self):
        """Test that checkbox states are preserved on error"""
        form_data = self.get_valid_form_data()

        # Remove required field to trigger error
        del form_data['first_name']

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=True)

        # Check that checkboxes remain checked
        self.assertIn(b'name="attend" required aria-required="true" checked', response.data)
        self.assertIn(b'name="eligible" required aria-required="true" aria-describedby="eligible-desc" checked', response.data)
        self.assertIn(b'name="consent" required aria-required="true" checked', response.data)

    def test_honeypot_field_rejects_spam(self):
        """Test that honeypot field rejects spam"""
        form_data = self.get_valid_form_data()

        # Add honeypot field (bots fill this in)
        form_data['website'] = 'http://spam.com'

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=False)

        # Should redirect to index without creating file
        self.assertEqual(response.status_code, 302)
        self.assertIn('/', response.location)

        # Verify no file was created
        files = [f for f in os.listdir(DATA_DIR) if f.startswith('submission_')]
        self.assertEqual(len(files), 0, "File should not be created for spam submission")

    def test_consent_checkbox_validation(self):
        """Test that consent checkboxes are required"""
        form_data = self.get_valid_form_data()

        # Remove consent
        del form_data['consent']

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=True)

        # Check for error
        self.assertIn(b'You must consent to the use of your data', response.data)

    def test_email_validation(self):
        """Test that email format is validated"""
        form_data = self.get_valid_form_data()
        form_data['email'] = 'invalid-email'

        response = self.client.post('/submit', data=form_data, follow_redirects=True)
        self.assertIn(b'Email address is not valid', response.data)

    def test_postcode_validation(self):
        """Test that postcode only accepts numbers"""
        form_data = self.get_valid_form_data()
        form_data['postcode'] = 'ABC123'

        response = self.client.post('/submit', data=form_data, follow_redirects=True)
        self.assertIn(b'Post Code must contain only numbers', response.data)

    def test_invalid_gender_selection(self):
        """Test that invalid gender values are rejected"""
        form_data = self.get_valid_form_data()
        form_data['gender'] = 'invalid'

        response = self.client.post('/submit', data=form_data, follow_redirects=True)
        self.assertIn(b'Gender selection is not valid', response.data)

    def test_file_naming_pattern(self):
        """Test that files follow the naming pattern: submission_[timestamp].txt"""
        form_data = self.get_valid_form_data()

        # Submit form
        response = self.client.post('/submit', data=form_data, follow_redirects=False)

        # Check file naming
        files = [f for f in os.listdir(DATA_DIR) if f.endswith('.txt')]
        self.assertGreater(len(files), 0)

        # Verify pattern
        import re
        pattern = r'submission_\d{8}_\d{6}_\d+\.txt'
        self.assertTrue(re.match(pattern, files[0]), f"File name {files[0]} doesn't match expected pattern")

    def test_index_page_loads(self):
        """Test that index page loads successfully"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'National conversation on the future of the NHS', response.data)

    def test_success_page_displays_reference(self):
        """Test that success page displays reference number"""
        response = self.client.get('/success?ref=20241120_120000_123456')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'20241120_120000_123456', response.data)
        self.assertIn(b'Registration Successful', response.data)

    def test_privacy_policy_page_loads(self):
        """Test that privacy policy page loads"""
        response = self.client.get('/privacy_policy')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Privacy Policy', response.data)


class TestContentPresence(unittest.TestCase):
    """Test that main page titles are present"""

    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        cls.client = app.test_client()

    def test_h1_exists(self):
        """Test that h1 exists with expected text"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'National conversation on the future of the NHS', response.data)

    def test_event_details_heading(self):
        """Test that Event Details h2 is present"""
        response = self.client.get('/')
        self.assertIn(b'Event Details', response.data)

    def test_registration_form_heading(self):
        """Test that Registration Form h2 is present"""
        response = self.client.get('/')
        self.assertIn(b'Registration Form', response.data)

    def test_important_notes_heading(self):
        """Test that Important Notes heading is present"""
        response = self.client.get('/')
        self.assertIn(b'Important Notes', response.data)


if __name__ == '__main__':
    unittest.main()
