# Fourth UK Employee API Plugin for Pinpoint

This plugin integrates Pinpoint with the Fourth UK Employee API, allowing users to export candidate data from Pinpoint to Fourth as employee records.

## Features

- **Authentication**: HTTP Basic Auth with username and password
- **Data Export**: Sends candidate data to Fourth UK Employee API via JSON POST requests
- **Field Mapping**: Maps Pinpoint candidate fields to Fourth employee fields
- **Error Handling**: Comprehensive error handling with user-friendly messages

## Configuration Fields

The plugin requires the following configuration:

- **Fourth Username**: Your Fourth API username (sensitive)
- **Fourth Password**: Your Fourth API password (sensitive)  
- **Organisation ID**: Your Fourth organisation identifier
- **Root URL**: Fourth API base URL (defaults to `https://api.fourth.com/ukemployee/v1`)

## Field Mappings

The plugin supports comprehensive field mapping from Pinpoint to Fourth, including:

### Basic Information
- Employee Number, Title, First Name, Middle Name, Surname, Preferred Name
- Date of Birth, Gender, Marital Status

### Contact Information
- Complete address (3 lines), Town, County, Postcode
- Home/Mobile telephone, Email addresses
- National Insurance Number

### Employment Information
- Location, Division, Job Title, Start/Termination Dates
- Employment Type, Contract details, Contract Hours

### Pay & Banking Information
- Pay Type, Rate of Pay, Annual Salary, Payment Method
- Complete banking details (Bank Name, Account Name, Sort Code, Account Number)

### Next of Kin Information
- Two complete Next of Kin records with contact details

### FTE & Holiday Information
- FTE calculations, Holiday tracking and averages

### Immigration & Legal Information
- Nationality, Country of Residence, Proof of Eligibility
- Passport details, Driving Licence information
- Work Permits, Student Visas, UK Status (Settled/Pre-settled)

### Sensitive Information (GDPR Compliant)
- Ethnic Origin, Disability information, Religion
- Dependants, Languages, Sexual Orientation, Gender Identity

### Required Fields

The following fields are **required** according to the Fourth API specification:

**Basic Information:**
- First Name
- Surname  
- Date of Birth
- Gender (Male/Female/M/F)

**Contact Information:**
- Address Line 1
- Town
- Either Home Telephone OR Mobile Telephone

**Employment Information:**
- Location (must match existing Fourth location)
- Division (must match existing Fourth division)
- Job Title (must match existing Fourth job title)
- Start Date
- Paid By Rota (Yes/No/Y/N)
- Included In Rota (Yes/No/Y/N)
- Employment Type (Fulltime/Parttime/Casual/Flex)

**Pay Information (conditional):**
- If Paid By Rota = Yes: PayType and RateOfPay are required
- If Paid By Rota = No: AnnualSalary is required

All other fields are optional and can be left blank.

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd pinpoint-plugin-python-fourth
   ```

2. Create and activate virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the FastAPI application:
```bash
uvicorn main:app --reload
```

The plugin will be available at `http://localhost:8000`

## Plugin Endpoints

1. **`POST /`** - Plugin configuration and setup endpoint
2. **`POST /export`** - Export form metadata endpoint (called when "Send to Fourth" is clicked)
3. **`POST /submit`** - Form submission endpoint (sends data to Fourth API)

## Testing

### Local Testing

Run the test script to verify plugin functionality:
```bash
python test_plugin.py
```

### Fourth API Testing

1. Configure the plugin with your Fourth API credentials
2. Use the Fourth sandbox environment for testing
3. Check error messages in the Pinpoint interface for troubleshooting

### Example API Request

The plugin sends a comprehensive JSON payload to Fourth. Here's an example with all available fields:

```json
{
  "EmployeeNumber": "EMP001",
  "Title": "Mr",
  "FirstName": "John",
  "MiddleName": "Michael",
  "Surname": "Smith",
  "PreferredName": "Johnny",
  "DateOfBirth": "1990-05-15T00:00:00Z",
  "Gender": "Male",
  "MaritalStatus": "Single",
  "Address1": "123 Main Street",
  "Address2": "Apartment 4B",
  "Town": "London",
  "County": "Greater London",
  "Postcode": "SW1A 1AA",
  "HomeTel": "020 7123 4567",
  "MobileTel": "07123 456789",
  "Email": "john.smith@example.com",
  "NIN": "AB123456C",
  "Location": "London Office",
  "Division": "Engineering",
  "JobTitle": "Software Engineer",
  "StartDate": "2025-01-15T00:00:00Z",
  "EmploymentType": "Full-time",
  "ContractHours": 40.0,
  "PayType": "Salary",
  "AnnualSalary": 50000.0,
  "PaymentMethod": "Bank Transfer",
  "BankName": "HSBC",
  "BankAccountName": "John Smith",
  "BankSortCode": "40-02-26",
  "BankAccountNumber": "12345678",
  "NOK1Title": "Mrs",
  "NOK1Firstname": "Jane",
  "NOK1Surname": "Smith",
  "NOK1Relationship": "Mother",
  "NOK1Phone1": "020 7123 4568",
  "NOK1Email": "jane.smith@example.com",
  "FTE": 1.0,
  "FTEHours": 40.0,
  "Nationality": "British",
  "CountryOfResidence": "United Kingdom",
  "PassportNumber": "123456789",
  "PassportExpiryDate": "2030-05-15T00:00:00Z",
  "SensitiveInfo": {
    "EthnicOrigin": "White British",
    "IsDisabled": "No",
    "Religion": "None",
    "HasDependants": "No",
    "Languages": "English"
  }
}
```

**Note**: Only fields with values are included in the payload. Empty or null fields are omitted to keep the request clean and efficient.

### Response Format

**Success Response (200-201):**
```json
{
  "resultVersion": "1.0.0",
  "key": "exportCandidate",
  "success": true,
  "message": "John Smith successfully sent to Fourth."
}
```

**Error Response:**
```json
{
  "resultVersion": "1.0.0",
  "key": "exportCandidate", 
  "success": false,
  "errors": [{"key": "api", "error": "Fourth API returned 400"}],
  "toast": {"error": "Fourth API Error: Invalid request"}
}
```

## Error Handling

The plugin handles various error scenarios:

- **Configuration Errors**: Missing required configuration values
- **Form Validation**: Missing required form fields
- **Network Errors**: Timeouts, connection issues
- **API Errors**: Fourth API error responses
- **Unexpected Errors**: General exception handling

All errors return user-friendly messages suitable for display in the Pinpoint interface.

## Development

### Code Structure

- `main.py` - FastAPI application with all endpoints
- `helpers.py` - Utility functions for Base64 encoding, field extraction, and Basic Auth
- `plugin_types.py` - Pydantic models for plugin schema validation
- `test_plugin.py` - Test script for local development

### Dependencies

- `fastapi` - Web framework
- `httpx` - HTTP client for API requests
- `pydantic` - Data validation
- `uvicorn` - ASGI server

## Security Notes

- All sensitive configuration fields are marked as `sensitive: true`
- Passwords are handled securely and not logged
- Basic Auth credentials are properly encoded
- All API requests use HTTPS

## Support

For issues or questions:
1. Check error messages in the Pinpoint interface
2. Verify Fourth API credentials and organisation ID
3. Test with Fourth sandbox environment first
4. Ensure all required fields are provided in the form
