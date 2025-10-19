import base64


def svg_to_base64(svg_string):
    """
    Convert SVG string to base64 encoded string

    Args:
        svg_string (str): The SVG content as a string

    Returns:
        str: Base64 encoded SVG with data URI prefix
    """
    # Encode the SVG string to bytes
    svg_bytes = svg_string.encode("utf-8")

    # Encode to base64
    base64_svg = base64.b64encode(svg_bytes).decode("utf-8")

    # Return with data URI prefix
    return f"data:image/svg+xml;base64,{base64_svg}"


def svg_file_to_base64(svg_file_path):
    """
    Convert SVG file to base64 encoded string

    Args:
        svg_file_path (str): Path to the SVG file

    Returns:
        str: Base64 encoded SVG with data URI prefix
    """
    try:
        # Read the SVG file
        with open(svg_file_path, "rb") as file:
            # Read binary data
            svg_data = file.read()

            # Encode to base64
            base64_svg = base64.b64encode(svg_data).decode("utf-8")

            # Return with data URI prefix
            return f"data:image/svg+xml;base64,{base64_svg}"
    except FileNotFoundError:
        return "Error: File not found"
    except Exception as e:
        return f"Error: {str(e)}"


def png_to_base64(png_file_path):
    """
    Convert PNG file to base64 encoded string

    Args:
        png_file_path (str): Path to the PNG file

    Returns:
        str: Base64 encoded PNG with data URI prefix
    """
    try:
        # Read the PNG file in binary mode
        with open(png_file_path, "rb") as image_file:
            # Read the binary data
            binary_data = image_file.read()

            # Encode to base64
            base64_data = base64.b64encode(binary_data).decode("utf-8")

            # Return with data URI prefix
            return f"data:image/png;base64,{base64_data}"
    except FileNotFoundError:
        return "Error: File not found"
    except Exception as e:
        return f"Error: {str(e)}"


def jpg_to_base64(jpg_file_path):
    """
    Convert JPG/JPEG file to base64 encoded string

    Args:
        jpg_file_path (str): Path to the JPG/JPEG file

    Returns:
        str: Base64 encoded JPG with data URI prefix
    """
    try:
        # Read the JPG file in binary mode
        with open(jpg_file_path, "rb") as image_file:
            # Read the binary data
            binary_data = image_file.read()

            # Encode to base64
            base64_data = base64.b64encode(binary_data).decode("utf-8")

            # Return with data URI prefix
            return f"data:image/jpeg;base64,{base64_data}"
    except FileNotFoundError:
        return "Error: File not found"
    except Exception as e:
        return f"Error: {str(e)}"


def get_field_value(data, field_key):
    for field in data["formFields"]:
        if field["key"] == field_key:
            return field["value"]
    return None


def get_config_value(data, config_key):
    """Extract configuration value from plugin configuration data"""
    for config in data.get("configuration", []):
        if config["key"] == config_key:
            return config["value"]
    return None


def create_basic_auth_header(username, password):
    """Create Basic Auth header for HTTP requests"""
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode("utf-8")).decode("utf-8")
    return f"Basic {encoded_credentials}"


def format_date_for_fourth(date_value):
    """Format date value for Fourth API (ISO 8601 format)"""
    if not date_value:
        return None
    
    # If it's already a datetime object, convert to ISO format
    if hasattr(date_value, 'isoformat'):
        return date_value.isoformat() + 'Z' if not date_value.isoformat().endswith('Z') else date_value.isoformat()
    
    # If it's a string, handle various formats
    if isinstance(date_value, str):
        # If already in ISO format, return as is
        if "T" in date_value and "Z" in date_value:
            return date_value
        
        # If it's just a date (YYYY-MM-DD), convert to ISO format
        if len(date_value) == 10 and date_value.count("-") == 2:
            return f"{date_value}T00:00:00Z"
        
        return date_value
    
    return str(date_value)


def convert_to_number(value):
    """Convert string value to number (int or float)"""
    if not value:
        return None
    
    try:
        # Try int first
        if "." not in str(value):
            return int(value)
        else:
            return float(value)
    except (ValueError, TypeError):
        return None


def build_employee_payload(form_data):
    """Build complete employee payload from form data"""
    from datetime import datetime
    
    # Helper function to get field value safely
    def get_value(key):
        return form_data.get(key)
    
    # Helper function to parse date strings to datetime objects
    def parse_date(date_string):
        if not date_string:
            return None
        try:
            # Handle ISO format dates
            if "T" in date_string:
                return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
            # Handle simple date format (YYYY-MM-DD)
            elif len(date_string) == 10 and date_string.count("-") == 2:
                return datetime.strptime(date_string, "%Y-%m-%d")
            else:
                return None
        except (ValueError, TypeError):
            return None
    
    # Build SensitiveInfo object if any sensitive fields are provided
    sensitive_info = None
    sensitive_fields = [
        "ethnicOrigin", "isDisabled", "disabledNotes", "religion", "hasDependants",
        "dependentChildren", "dependentDisabled", "dependentElderly", "languages",
        "sexualOrientation", "disability", "genderIdentity"
    ]
    
    sensitive_data = {}
    for field in sensitive_fields:
        value = get_value(field)
        if value is not None:
            if field in ["dependentChildren", "dependentDisabled", "dependentElderly"]:
                sensitive_data[field] = convert_to_number(value)
            else:
                sensitive_data[field] = value
    
    if sensitive_data:
        sensitive_info = sensitive_data
    
    # Build main employee data dictionary
    employee_data = {}
    
    # Required Basic Information
    employee_data["FirstName"] = get_value("firstName")
    employee_data["Surname"] = get_value("surname")
    employee_data["DateOfBirth"] = parse_date(get_value("dateOfBirth"))
    employee_data["Gender"] = get_value("gender")
    
    # Optional Basic Information
    if get_value("employeeNumber"): employee_data["EmployeeNumber"] = get_value("employeeNumber")
    if get_value("title"): employee_data["Title"] = get_value("title")
    if get_value("middleName"): employee_data["MiddleName"] = get_value("middleName")
    if get_value("preferredName"): employee_data["PreferredName"] = get_value("preferredName")
    if get_value("maritalStatus"): employee_data["MaritalStatus"] = get_value("maritalStatus")
    
    # Required Contact Information
    employee_data["Address1"] = get_value("address1")
    employee_data["Town"] = get_value("town")
    
    # Optional Contact Information
    if get_value("address2"): employee_data["Address2"] = get_value("address2")
    if get_value("address3"): employee_data["Address3"] = get_value("address3")
    if get_value("county"): employee_data["County"] = get_value("county")
    if get_value("postcode"): employee_data["Postcode"] = get_value("postcode")
    if get_value("homeTel"): employee_data["HomeTel"] = get_value("homeTel")
    if get_value("mobileTel"): employee_data["MobileTel"] = get_value("mobileTel")
    if get_value("email"): employee_data["Email"] = get_value("email")
    if get_value("homeEmail"): employee_data["HomeEmail"] = get_value("homeEmail")
    if get_value("nin"): employee_data["NIN"] = get_value("nin")
    
    # Required Employment Information
    employee_data["Location"] = get_value("location")
    employee_data["Division"] = get_value("division")
    employee_data["JobTitle"] = get_value("jobTitle")
    employee_data["StartDate"] = parse_date(get_value("startDate"))
    employee_data["PaidByRota"] = get_value("paidByRota")
    employee_data["IncludedInRota"] = get_value("includedInRota")
    employee_data["EmploymentType"] = get_value("employmentType")
    
    # Optional Employment Information
    if get_value("terminationDate"): employee_data["TerminationDate"] = parse_date(get_value("terminationDate"))
    if get_value("contract"): employee_data["Contract"] = get_value("contract")
    if get_value("contractHours"): employee_data["ContractHours"] = convert_to_number(get_value("contractHours"))
    
    # Pay Information
    if get_value("payType"): employee_data["PayType"] = get_value("payType")
    if get_value("rateOfPay"): employee_data["RateOfPay"] = convert_to_number(get_value("rateOfPay"))
    if get_value("annualSalary"): employee_data["AnnualSalary"] = convert_to_number(get_value("annualSalary"))
    if get_value("paymentMethod"): employee_data["PaymentMethod"] = get_value("paymentMethod")
    
    # Banking Information
    if get_value("bankName"): employee_data["BankName"] = get_value("bankName")
    if get_value("bankAccountName"): employee_data["BankAccountName"] = get_value("bankAccountName")
    if get_value("bankSortCode"): employee_data["BankSortCode"] = get_value("bankSortCode")
    if get_value("bankAccountNumber"): employee_data["BankAccountNumber"] = get_value("bankAccountNumber")
    if get_value("buildingSocietyRollNumber"): employee_data["BuildingSocietyRollNumber"] = get_value("buildingSocietyRollNumber")
    
    # Next of Kin 1
    if get_value("nok1Title"): employee_data["NOK1Title"] = get_value("nok1Title")
    if get_value("nok1Firstname"): employee_data["NOK1Firstname"] = get_value("nok1Firstname")
    if get_value("nok1Surname"): employee_data["NOK1Surname"] = get_value("nok1Surname")
    if get_value("nok1Relationship"): employee_data["NOK1Relationship"] = get_value("nok1Relationship")
    if get_value("nok1Phone1"): employee_data["NOK1Phone1"] = get_value("nok1Phone1")
    if get_value("nok1Phone2"): employee_data["NOK1Phone2"] = get_value("nok1Phone2")
    if get_value("nok1Email"): employee_data["NOK1Email"] = get_value("nok1Email")
    
    # Next of Kin 2
    if get_value("nok2Title"): employee_data["NOK2Title"] = get_value("nok2Title")
    if get_value("nok2Firstname"): employee_data["NOK2Firstname"] = get_value("nok2Firstname")
    if get_value("nok2Surname"): employee_data["NOK2Surname"] = get_value("nok2Surname")
    if get_value("nok2Relationship"): employee_data["NOK2Relationship"] = get_value("nok2Relationship")
    if get_value("nok2Phone1"): employee_data["NOK2Phone1"] = get_value("nok2Phone1")
    if get_value("nok2Phone2"): employee_data["NOK2Phone2"] = get_value("nok2Phone2")
    if get_value("nok2Email"): employee_data["NOK2Email"] = get_value("nok2Email")
    
    # FTE Information
    if get_value("fte"): employee_data["FTE"] = convert_to_number(get_value("fte"))
    if get_value("fteDays"): employee_data["FTEDays"] = convert_to_number(get_value("fteDays"))
    if get_value("fteShifts"): employee_data["FTEShifts"] = convert_to_number(get_value("fteShifts"))
    if get_value("fteHours"): employee_data["FTEHours"] = convert_to_number(get_value("fteHours"))
    
    # Holiday Information
    if get_value("holidayDaysTaken"): employee_data["HolidayDaysTaken"] = convert_to_number(get_value("holidayDaysTaken"))
    if get_value("holidayAverageHoursPerWeek"): employee_data["HolidayAverageHoursPerWeek"] = convert_to_number(get_value("holidayAverageHoursPerWeek"))
    if get_value("holidayAverageDaysPerWeek"): employee_data["HolidayAverageDaysPerWeek"] = convert_to_number(get_value("holidayAverageDaysPerWeek"))
    if get_value("holidayEffectiveDate"): employee_data["HolidayEffectiveDate"] = parse_date(get_value("holidayEffectiveDate"))
    
    # Immigration Information
    if get_value("nationality"): employee_data["Nationality"] = get_value("nationality")
    if get_value("countryOfResidence"): employee_data["CountryOfResidence"] = get_value("countryOfResidence")
    if get_value("proofOfEligibility"): employee_data["ProofOfEligibility"] = get_value("proofOfEligibility")
    if get_value("passportNumber"): employee_data["PassportNumber"] = get_value("passportNumber")
    if get_value("passportExpiryDate"): employee_data["PassportExpiryDate"] = parse_date(get_value("passportExpiryDate"))
    if get_value("drivingLicence"): employee_data["DrivingLicence"] = get_value("drivingLicence")
    if get_value("drivingLicenceExpiryDate"): employee_data["DrivingLicenceExpiryDate"] = parse_date(get_value("drivingLicenceExpiryDate"))
    
    # Work Permits and Visas
    if get_value("workPermit"): employee_data["WorkPermit"] = get_value("workPermit")
    if get_value("workPermitType"): employee_data["WorkPermitType"] = get_value("workPermitType")
    if get_value("workPermitNumber"): employee_data["WorkPermitNumber"] = get_value("workPermitNumber")
    if get_value("workPermitExpiryDate"): employee_data["WorkPermitExpiryDate"] = parse_date(get_value("workPermitExpiryDate"))
    if get_value("studentVisa"): employee_data["StudentVisa"] = get_value("studentVisa")
    if get_value("studentVisaType"): employee_data["StudentVisaType"] = get_value("studentVisaType")
    if get_value("studentVisaStartDate"): employee_data["StudentVisaStartDate"] = parse_date(get_value("studentVisaStartDate"))
    if get_value("studentVisaEndDate"): employee_data["StudentVisaEndDate"] = parse_date(get_value("studentVisaEndDate"))
    if get_value("studentVisaNumber"): employee_data["StudentVisaNumber"] = get_value("studentVisaNumber")
    
    # UK Status
    if get_value("settledStatus"): employee_data["SettledStatus"] = get_value("settledStatus")
    if get_value("settledStatusShareCode"): employee_data["SettledStatusShareCode"] = get_value("settledStatusShareCode")
    if get_value("preSettledStatus"): employee_data["PreSettledStatus"] = get_value("preSettledStatus")
    if get_value("preSettledStatusExpiryDate"): employee_data["PreSettledStatusExpiryDate"] = parse_date(get_value("preSettledStatusExpiryDate"))
    if get_value("temporaryLeaveToRemain"): employee_data["TemporaryLeaveToRemain"] = get_value("temporaryLeaveToRemain")
    if get_value("temporaryLeaveToRemainExpiryDate"): employee_data["TemporaryLeaveToRemainExpiryDate"] = parse_date(get_value("temporaryLeaveToRemainExpiryDate"))
    
    # Add SensitiveInfo if present
    if sensitive_info:
        employee_data["SensitiveInfo"] = sensitive_info
    
    return employee_data
