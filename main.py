import httpx
from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

import helpers

# Initialize FastAPI app
app = FastAPI()


class SensitiveInfo(BaseModel):
    EthnicOrigin: Optional[str] = None
    IsDisabled: Optional[str] = None
    DisabledNotes: Optional[str] = None
    Religion: Optional[str] = None
    HasDependants: Optional[str] = None
    DependentChildren: Optional[int] = None
    DependentDisabled: Optional[int] = None
    DependentElderly: Optional[int] = None
    Languages: Optional[str] = None
    SexualOrientation: Optional[str] = None
    Disability: Optional[str] = None
    GenderIdentity: Optional[str] = None


class Employee(BaseModel):
    # Required fields
    FirstName: str
    Surname: str
    DateOfBirth: datetime
    Gender: str
    Address1: str
    Town: str
    Location: str
    Division: str
    JobTitle: str
    StartDate: datetime
    PaidByRota: str
    IncludedInRota: str
    EmploymentType: str
    
    # Optional fields
    EmployeeNumber: Optional[str] = None
    Title: Optional[str] = None
    MiddleName: Optional[str] = None
    PreferredName: Optional[str] = None
    MaritalStatus: Optional[str] = None
    Address2: Optional[str] = None
    Address3: Optional[str] = None
    County: Optional[str] = None
    Postcode: Optional[str] = None
    HomeTel: Optional[str] = None
    MobileTel: Optional[str] = None
    Email: Optional[str] = None
    HomeEmail: Optional[str] = None
    NIN: Optional[str] = None
    TerminationDate: Optional[datetime] = None
    PayType: Optional[str] = None
    RateOfPay: Optional[float] = None
    AnnualSalary: Optional[float] = None
    Contract: Optional[str] = None
    ContractHours: Optional[float] = None
    PaymentMethod: Optional[str] = None
    BankName: Optional[str] = None
    BankAccountName: Optional[str] = None
    BankSortCode: Optional[str] = None
    BankAccountNumber: Optional[str] = None
    BuildingSocietyRollNumber: Optional[str] = None
    NOK1Title: Optional[str] = None
    NOK1Firstname: Optional[str] = None
    NOK1Surname: Optional[str] = None
    NOK1Relationship: Optional[str] = None
    NOK1Phone1: Optional[str] = None
    NOK1Phone2: Optional[str] = None
    NOK1Email: Optional[str] = None
    NOK2Title: Optional[str] = None
    NOK2Firstname: Optional[str] = None
    NOK2Surname: Optional[str] = None
    NOK2Relationship: Optional[str] = None
    NOK2Phone1: Optional[str] = None
    NOK2Phone2: Optional[str] = None
    NOK2Email: Optional[str] = None
    FTE: Optional[float] = None
    OverrideFTE: Optional[str] = None
    FTEDays: Optional[float] = None
    FTEShifts: Optional[float] = None
    FTEHours: Optional[float] = None
    HolidayDaysTaken: Optional[float] = None
    HolidayAverageHoursPerWeek: Optional[float] = None
    HolidayAverageDaysPerWeek: Optional[float] = None
    HolidayEffectiveDate: Optional[datetime] = None
    EmployeeSourceDesc: Optional[str] = None
    EffectiveDate: Optional[datetime] = None
    Nationality: Optional[str] = None
    CountryOfResidence: Optional[str] = None
    ProofOfEligibility: Optional[str] = None
    PassportNumber: Optional[str] = None
    PassportExpiryDate: Optional[datetime] = None
    DrivingLicence: Optional[str] = None
    IndefiniteLeave: Optional[str] = None
    DocumentsSeenAndCopied: Optional[str] = None
    WorkPermit: Optional[str] = None
    WorkPermitType: Optional[str] = None
    WorkPermitNumber: Optional[str] = None
    WorkPermitExpiryDate: Optional[datetime] = None
    StudentVisa: Optional[str] = None
    StudentVisaType: Optional[str] = None
    StudentVisaStartDate: Optional[datetime] = None
    StudentVisaEndDate: Optional[datetime] = None
    StudentVisaNumber: Optional[str] = None
    StudentVisaExemptionStartDate: Optional[datetime] = None
    StudentVisaExemptionEndDate: Optional[datetime] = None
    StudentVisaDocumentsSeenAndCopied: Optional[str] = None
    DrivingLicenceExpiryDate: Optional[datetime] = None
    SettledStatus: Optional[str] = None
    SettledStatusShareCode: Optional[str] = None
    PreSettledStatus: Optional[str] = None
    PreSettledStatusExpiryDate: Optional[datetime] = None
    TemporaryLeaveToRemain: Optional[str] = None
    TemporaryLeaveToRemainExpiryDate: Optional[datetime] = None
    SensitiveInfo: Optional[SensitiveInfo] = None


# Initial route used to set up integration plugin
@app.post("/")
async def root():
    return {
        "version": "1.0.0",
        "name": "Fourth UK Employee API Integration",
        "logoBase64": helpers.jpg_to_base64("logo.jpg"),
        "actions": [
            {
                "key": "exportCandidate",
                "label": "Send to Fourth",
                "iconSvgBase64": helpers.svg_file_to_base64("icon.svg"),
                "metaEndpoint": "/export",
                "mappings": [
                    # Basic Information
                    {"key": "employeeNumber", "label": "Employee Number", "value": "{{candidate_employee_number}}"},
                    {"key": "title", "label": "Title", "value": "{{candidate_title}}"},
                    {"key": "firstName", "label": "First Name", "value": "{{candidate_first_name}}"},
                    {"key": "middleName", "label": "Middle Name", "value": "{{candidate_middle_name}}"},
                    {"key": "surname", "label": "Surname", "value": "{{candidate_last_name}}"},
                    {"key": "preferredName", "label": "Preferred Name", "value": "{{candidate_preferred_name}}"},
                    {"key": "dateOfBirth", "label": "Date of Birth", "value": "{{candidate_date_of_birth}}"},
                    {"key": "gender", "label": "Gender", "value": "{{candidate_gender}}"},
                    {"key": "maritalStatus", "label": "Marital Status", "value": "{{candidate_marital_status}}"},
                    
                    # Contact Information
                    {"key": "address1", "label": "Address Line 1", "value": "{{candidate_address_1}}"},
                    {"key": "address2", "label": "Address Line 2", "value": "{{candidate_address_2}}"},
                    {"key": "address3", "label": "Address Line 3", "value": "{{candidate_address_3}}"},
                    {"key": "town", "label": "Town", "value": "{{candidate_town}}"},
                    {"key": "county", "label": "County", "value": "{{candidate_county}}"},
                    {"key": "postcode", "label": "Postcode", "value": "{{candidate_postcode}}"},
                    {"key": "homeTel", "label": "Home Telephone", "value": "{{candidate_home_phone}}"},
                    {"key": "mobileTel", "label": "Mobile Telephone", "value": "{{candidate_mobile_phone}}"},
                    {"key": "email", "label": "Email", "value": "{{candidate_email}}"},
                    {"key": "homeEmail", "label": "Home Email", "value": "{{candidate_home_email}}"},
                    {"key": "nin", "label": "National Insurance Number", "value": "{{candidate_nin}}"},
                    
                    # Employment Information
                    {"key": "location", "label": "Location", "value": "{{job_location}}"},
                    {"key": "division", "label": "Division", "value": "{{job_division}}"},
                    {"key": "jobTitle", "label": "Job Title", "value": "{{job_title}}"},
                    {"key": "startDate", "label": "Start Date", "value": "{{candidate_start_date}}"},
                    {"key": "terminationDate", "label": "Termination Date", "value": "{{candidate_termination_date}}"},
                    {"key": "employmentType", "label": "Employment Type", "value": "{{job_employment_type}}"},
                    {"key": "contract", "label": "Contract", "value": "{{job_contract}}"},
                    {"key": "contractHours", "label": "Contract Hours", "value": "{{job_contract_hours}}"},
                    
                    # Pay Information
                    {"key": "payType", "label": "Pay Type", "value": "{{candidate_pay_type}}"},
                    {"key": "rateOfPay", "label": "Rate of Pay", "value": "{{candidate_rate_of_pay}}"},
                    {"key": "annualSalary", "label": "Annual Salary", "value": "{{candidate_annual_salary}}"},
                    {"key": "paymentMethod", "label": "Payment Method", "value": "{{candidate_payment_method}}"},
                    
                    # Banking Information
                    {"key": "bankName", "label": "Bank Name", "value": "{{candidate_bank_name}}"},
                    {"key": "bankAccountName", "label": "Bank Account Name", "value": "{{candidate_bank_account_name}}"},
                    {"key": "bankSortCode", "label": "Bank Sort Code", "value": "{{candidate_bank_sort_code}}"},
                    {"key": "bankAccountNumber", "label": "Bank Account Number", "value": "{{candidate_bank_account_number}}"},
                    {"key": "buildingSocietyRollNumber", "label": "Building Society Roll Number", "value": "{{candidate_building_society_roll_number}}"},
                    
                    # Next of Kin 1
                    {"key": "nok1Title", "label": "NOK1 Title", "value": "{{candidate_nok1_title}}"},
                    {"key": "nok1Firstname", "label": "NOK1 First Name", "value": "{{candidate_nok1_firstname}}"},
                    {"key": "nok1Surname", "label": "NOK1 Surname", "value": "{{candidate_nok1_surname}}"},
                    {"key": "nok1Relationship", "label": "NOK1 Relationship", "value": "{{candidate_nok1_relationship}}"},
                    {"key": "nok1Phone1", "label": "NOK1 Phone 1", "value": "{{candidate_nok1_phone1}}"},
                    {"key": "nok1Phone2", "label": "NOK1 Phone 2", "value": "{{candidate_nok1_phone2}}"},
                    {"key": "nok1Email", "label": "NOK1 Email", "value": "{{candidate_nok1_email}}"},
                    
                    # Next of Kin 2
                    {"key": "nok2Title", "label": "NOK2 Title", "value": "{{candidate_nok2_title}}"},
                    {"key": "nok2Firstname", "label": "NOK2 First Name", "value": "{{candidate_nok2_firstname}}"},
                    {"key": "nok2Surname", "label": "NOK2 Surname", "value": "{{candidate_nok2_surname}}"},
                    {"key": "nok2Relationship", "label": "NOK2 Relationship", "value": "{{candidate_nok2_relationship}}"},
                    {"key": "nok2Phone1", "label": "NOK2 Phone 1", "value": "{{candidate_nok2_phone1}}"},
                    {"key": "nok2Phone2", "label": "NOK2 Phone 2", "value": "{{candidate_nok2_phone2}}"},
                    {"key": "nok2Email", "label": "NOK2 Email", "value": "{{candidate_nok2_email}}"},
                    
                    # FTE Information
                    {"key": "fte", "label": "FTE", "value": "{{candidate_fte}}"},
                    {"key": "fteDays", "label": "FTE Days", "value": "{{candidate_fte_days}}"},
                    {"key": "fteShifts", "label": "FTE Shifts", "value": "{{candidate_fte_shifts}}"},
                    {"key": "fteHours", "label": "FTE Hours", "value": "{{candidate_fte_hours}}"},
                    
                    # Holiday Information
                    {"key": "holidayDaysTaken", "label": "Holiday Days Taken", "value": "{{candidate_holiday_days_taken}}"},
                    {"key": "holidayAverageHoursPerWeek", "label": "Holiday Average Hours Per Week", "value": "{{candidate_holiday_avg_hours_per_week}}"},
                    {"key": "holidayAverageDaysPerWeek", "label": "Holiday Average Days Per Week", "value": "{{candidate_holiday_avg_days_per_week}}"},
                    {"key": "holidayEffectiveDate", "label": "Holiday Effective Date", "value": "{{candidate_holiday_effective_date}}"},
                    
                    # Immigration Information
                    {"key": "nationality", "label": "Nationality", "value": "{{candidate_nationality}}"},
                    {"key": "countryOfResidence", "label": "Country of Residence", "value": "{{candidate_country_of_residence}}"},
                    {"key": "proofOfEligibility", "label": "Proof of Eligibility", "value": "{{candidate_proof_of_eligibility}}"},
                    {"key": "passportNumber", "label": "Passport Number", "value": "{{candidate_passport_number}}"},
                    {"key": "passportExpiryDate", "label": "Passport Expiry Date", "value": "{{candidate_passport_expiry_date}}"},
                    {"key": "drivingLicence", "label": "Driving Licence", "value": "{{candidate_driving_licence}}"},
                    {"key": "drivingLicenceExpiryDate", "label": "Driving Licence Expiry Date", "value": "{{candidate_driving_licence_expiry_date}}"},
                    
                    # Work Permits and Visas
                    {"key": "workPermit", "label": "Work Permit", "value": "{{candidate_work_permit}}"},
                    {"key": "workPermitType", "label": "Work Permit Type", "value": "{{candidate_work_permit_type}}"},
                    {"key": "workPermitNumber", "label": "Work Permit Number", "value": "{{candidate_work_permit_number}}"},
                    {"key": "workPermitExpiryDate", "label": "Work Permit Expiry Date", "value": "{{candidate_work_permit_expiry_date}}"},
                    {"key": "studentVisa", "label": "Student Visa", "value": "{{candidate_student_visa}}"},
                    {"key": "studentVisaType", "label": "Student Visa Type", "value": "{{candidate_student_visa_type}}"},
                    {"key": "studentVisaStartDate", "label": "Student Visa Start Date", "value": "{{candidate_student_visa_start_date}}"},
                    {"key": "studentVisaEndDate", "label": "Student Visa End Date", "value": "{{candidate_student_visa_end_date}}"},
                    {"key": "studentVisaNumber", "label": "Student Visa Number", "value": "{{candidate_student_visa_number}}"},
                    
                    # UK Status
                    {"key": "settledStatus", "label": "Settled Status", "value": "{{candidate_settled_status}}"},
                    {"key": "settledStatusShareCode", "label": "Settled Status Share Code", "value": "{{candidate_settled_status_share_code}}"},
                    {"key": "preSettledStatus", "label": "Pre-Settled Status", "value": "{{candidate_presettled_status}}"},
                    {"key": "preSettledStatusExpiryDate", "label": "Pre-Settled Status Expiry Date", "value": "{{candidate_presettled_status_expiry_date}}"},
                    {"key": "temporaryLeaveToRemain", "label": "Temporary Leave to Remain", "value": "{{candidate_temporary_leave_to_remain}}"},
                    {"key": "temporaryLeaveToRemainExpiryDate", "label": "Temporary Leave to Remain Expiry Date", "value": "{{candidate_temporary_leave_to_remain_expiry_date}}"},
                    
                    # Sensitive Information
                    {"key": "ethnicOrigin", "label": "Ethnic Origin", "value": "{{candidate_ethnic_origin}}"},
                    {"key": "isDisabled", "label": "Is Disabled", "value": "{{candidate_is_disabled}}"},
                    {"key": "disabledNotes", "label": "Disabled Notes", "value": "{{candidate_disabled_notes}}"},
                    {"key": "religion", "label": "Religion", "value": "{{candidate_religion}}"},
                    {"key": "hasDependants", "label": "Has Dependants", "value": "{{candidate_has_dependants}}"},
                    {"key": "dependentChildren", "label": "Dependent Children", "value": "{{candidate_dependent_children}}"},
                    {"key": "dependentDisabled", "label": "Dependent Disabled", "value": "{{candidate_dependent_disabled}}"},
                    {"key": "dependentElderly", "label": "Dependent Elderly", "value": "{{candidate_dependent_elderly}}"},
                    {"key": "languages", "label": "Languages", "value": "{{candidate_languages}}"},
                    {"key": "sexualOrientation", "label": "Sexual Orientation", "value": "{{candidate_sexual_orientation}}"},
                    {"key": "disability", "label": "Disability", "value": "{{candidate_disability}}"},
                    {"key": "genderIdentity", "label": "Gender Identity", "value": "{{candidate_gender_identity}}"},
                ],
            }
        ],
        "configurationFormFields": [
            {
                "key": "username",
                "label": "Fourth Username",
                "type": "string",
                "sensitive": True,
                "required": True,
            },
            {
                "key": "password",
                "label": "Fourth Password",
                "type": "string",
                "sensitive": True,
                "required": True,
            },
            {
                "key": "organisationId",
                "label": "Organisation ID",
                "type": "string",
                "required": True,
            },
            {
                "key": "rootUrl",
                "label": "Root URL",
                "type": "string",
                "required": True,
                "defaultValue": "https://api.fourth.com/ukemployee/v1",
            },
        ],
    }


# Called when "Send to Fourth" is clicked - renders the form
@app.post("/export")
async def export_meta():
    fields = [
        # Basic Information (Required)
        {"key": "firstName", "label": "First Name", "required": True, "type": "string"},
        {"key": "surname", "label": "Surname", "required": True, "type": "string"},
        {"key": "dateOfBirth", "label": "Date of Birth", "required": True, "type": "date"},
        {"key": "gender", "label": "Gender", "required": True, "type": "string", "singleSelectOptions": [
            {"label": "Male", "value": "Male"},
            {"label": "Female", "value": "Female"},
            {"label": "M", "value": "M"},
            {"label": "F", "value": "F"}
        ]},
        
        # Basic Information (Optional)
        {"key": "employeeNumber", "label": "Employee Number", "required": False, "type": "string"},
        {"key": "title", "label": "Title", "required": False, "type": "string"},
        {"key": "middleName", "label": "Middle Name", "required": False, "type": "string"},
        {"key": "preferredName", "label": "Preferred Name", "required": False, "type": "string"},
        {"key": "maritalStatus", "label": "Marital Status", "required": False, "type": "string", "singleSelectOptions": [
            {"label": "Single", "value": "Single"},
            {"label": "Married", "value": "Married"},
            {"label": "Divorced", "value": "Divorced"},
            {"label": "Widowed", "value": "Widowed"},
            {"label": "Separated", "value": "Separated"},
            {"label": "Co-habiting", "value": "Co-habiting"},
            {"label": "Civil Partnership", "value": "Civil Partnership"}
        ]},
        
        # Contact Information (Required)
        {"key": "address1", "label": "Address Line 1", "required": True, "type": "string"},
        {"key": "town", "label": "Town", "required": True, "type": "string"},
        
        # Contact Information (Optional)
        {"key": "address2", "label": "Address Line 2", "required": False, "type": "string"},
        {"key": "address3", "label": "Address Line 3", "required": False, "type": "string"},
        {"key": "county", "label": "County", "required": False, "type": "string"},
        {"key": "postcode", "label": "Postcode", "required": False, "type": "string"},
        {"key": "homeTel", "label": "Home Telephone", "required": False, "type": "string"},
        {"key": "mobileTel", "label": "Mobile Telephone", "required": False, "type": "string"},
        {"key": "email", "label": "Email", "required": False, "type": "string"},
        {"key": "homeEmail", "label": "Home Email", "required": False, "type": "string"},
        {"key": "nin", "label": "National Insurance Number", "required": False, "type": "string"},
        
        # Employment Information (Required)
        {"key": "location", "label": "Location", "required": True, "type": "string"},
        {"key": "division", "label": "Division", "required": True, "type": "string"},
        {"key": "jobTitle", "label": "Job Title", "required": True, "type": "string"},
        {"key": "startDate", "label": "Start Date", "required": True, "type": "date"},
        {"key": "paidByRota", "label": "Paid By Rota", "required": True, "type": "string", "singleSelectOptions": [
            {"label": "Yes", "value": "Yes"},
            {"label": "No", "value": "No"},
            {"label": "Y", "value": "Y"},
            {"label": "N", "value": "N"}
        ]},
        {"key": "includedInRota", "label": "Included In Rota", "required": True, "type": "string", "singleSelectOptions": [
            {"label": "Yes", "value": "Yes"},
            {"label": "No", "value": "No"},
            {"label": "Y", "value": "Y"},
            {"label": "N", "value": "N"}
        ]},
        {"key": "employmentType", "label": "Employment Type", "required": True, "type": "string", "singleSelectOptions": [
            {"label": "Fulltime", "value": "Fulltime"},
            {"label": "Full time", "value": "Full time"},
            {"label": "Parttime", "value": "Parttime"},
            {"label": "Casual", "value": "Casual"},
            {"label": "Flex", "value": "Flex"}
        ]},
        
        # Employment Information (Optional)
        {"key": "terminationDate", "label": "Termination Date", "required": False, "type": "date"},
        {"key": "contract", "label": "Contract", "required": False, "type": "string"},
        {"key": "contractHours", "label": "Contract Hours", "required": False, "type": "number"},
        
        # Pay Information
        {"key": "payType", "label": "Pay Type", "required": False, "type": "string"},
        {"key": "rateOfPay", "label": "Rate of Pay", "required": False, "type": "number"},
        {"key": "annualSalary", "label": "Annual Salary", "required": False, "type": "number"},
        {"key": "paymentMethod", "label": "Payment Method", "required": False, "type": "string"},
        
        # Banking Information
        {"key": "bankName", "label": "Bank Name", "required": False, "type": "string"},
        {"key": "bankAccountName", "label": "Bank Account Name", "required": False, "type": "string"},
        {"key": "bankSortCode", "label": "Bank Sort Code", "required": False, "type": "string"},
        {"key": "bankAccountNumber", "label": "Bank Account Number", "required": False, "type": "string"},
        {"key": "buildingSocietyRollNumber", "label": "Building Society Roll Number", "required": False, "type": "string"},
        
        # Next of Kin 1
        {"key": "nok1Title", "label": "NOK1 Title", "required": False, "type": "string"},
        {"key": "nok1Firstname", "label": "NOK1 First Name", "required": False, "type": "string"},
        {"key": "nok1Surname", "label": "NOK1 Surname", "required": False, "type": "string"},
        {"key": "nok1Relationship", "label": "NOK1 Relationship", "required": False, "type": "string"},
        {"key": "nok1Phone1", "label": "NOK1 Phone 1", "required": False, "type": "string"},
        {"key": "nok1Phone2", "label": "NOK1 Phone 2", "required": False, "type": "string"},
        {"key": "nok1Email", "label": "NOK1 Email", "required": False, "type": "string"},
        
        # Next of Kin 2
        {"key": "nok2Title", "label": "NOK2 Title", "required": False, "type": "string"},
        {"key": "nok2Firstname", "label": "NOK2 First Name", "required": False, "type": "string"},
        {"key": "nok2Surname", "label": "NOK2 Surname", "required": False, "type": "string"},
        {"key": "nok2Relationship", "label": "NOK2 Relationship", "required": False, "type": "string"},
        {"key": "nok2Phone1", "label": "NOK2 Phone 1", "required": False, "type": "string"},
        {"key": "nok2Phone2", "label": "NOK2 Phone 2", "required": False, "type": "string"},
        {"key": "nok2Email", "label": "NOK2 Email", "required": False, "type": "string"},
        
        # FTE Information
        {"key": "fte", "label": "FTE", "required": False, "type": "number"},
        {"key": "fteDays", "label": "FTE Days", "required": False, "type": "number"},
        {"key": "fteShifts", "label": "FTE Shifts", "required": False, "type": "number"},
        {"key": "fteHours", "label": "FTE Hours", "required": False, "type": "number"},
        
        # Holiday Information
        {"key": "holidayDaysTaken", "label": "Holiday Days Taken", "required": False, "type": "number"},
        {"key": "holidayAverageHoursPerWeek", "label": "Holiday Average Hours Per Week", "required": False, "type": "number"},
        {"key": "holidayAverageDaysPerWeek", "label": "Holiday Average Days Per Week", "required": False, "type": "number"},
        {"key": "holidayEffectiveDate", "label": "Holiday Effective Date", "required": False, "type": "date"},
        
        # Immigration Information
        {"key": "nationality", "label": "Nationality", "required": False, "type": "string"},
        {"key": "countryOfResidence", "label": "Country of Residence", "required": False, "type": "string"},
        {"key": "proofOfEligibility", "label": "Proof of Eligibility", "required": False, "type": "string"},
        {"key": "passportNumber", "label": "Passport Number", "required": False, "type": "string"},
        {"key": "passportExpiryDate", "label": "Passport Expiry Date", "required": False, "type": "date"},
        {"key": "drivingLicence", "label": "Driving Licence", "required": False, "type": "string"},
        {"key": "drivingLicenceExpiryDate", "label": "Driving Licence Expiry Date", "required": False, "type": "date"},
        
        # Work Permits and Visas
        {"key": "workPermit", "label": "Work Permit", "required": False, "type": "string"},
        {"key": "workPermitType", "label": "Work Permit Type", "required": False, "type": "string"},
        {"key": "workPermitNumber", "label": "Work Permit Number", "required": False, "type": "string"},
        {"key": "workPermitExpiryDate", "label": "Work Permit Expiry Date", "required": False, "type": "date"},
        {"key": "studentVisa", "label": "Student Visa", "required": False, "type": "string"},
        {"key": "studentVisaType", "label": "Student Visa Type", "required": False, "type": "string"},
        {"key": "studentVisaStartDate", "label": "Student Visa Start Date", "required": False, "type": "date"},
        {"key": "studentVisaEndDate", "label": "Student Visa End Date", "required": False, "type": "date"},
        {"key": "studentVisaNumber", "label": "Student Visa Number", "required": False, "type": "string"},
        
        # UK Status
        {"key": "settledStatus", "label": "Settled Status", "required": False, "type": "string"},
        {"key": "settledStatusShareCode", "label": "Settled Status Share Code", "required": False, "type": "string"},
        {"key": "preSettledStatus", "label": "Pre-Settled Status", "required": False, "type": "string"},
        {"key": "preSettledStatusExpiryDate", "label": "Pre-Settled Status Expiry Date", "required": False, "type": "date"},
        {"key": "temporaryLeaveToRemain", "label": "Temporary Leave to Remain", "required": False, "type": "string"},
        {"key": "temporaryLeaveToRemainExpiryDate", "label": "Temporary Leave to Remain Expiry Date", "required": False, "type": "date"},
        
        # Sensitive Information
        {"key": "ethnicOrigin", "label": "Ethnic Origin", "required": False, "type": "string"},
        {"key": "isDisabled", "label": "Is Disabled", "required": False, "type": "string"},
        {"key": "disabledNotes", "label": "Disabled Notes", "required": False, "type": "string"},
        {"key": "religion", "label": "Religion", "required": False, "type": "string"},
        {"key": "hasDependants", "label": "Has Dependants", "required": False, "type": "string"},
        {"key": "dependentChildren", "label": "Dependent Children", "required": False, "type": "number"},
        {"key": "dependentDisabled", "label": "Dependent Disabled", "required": False, "type": "number"},
        {"key": "dependentElderly", "label": "Dependent Elderly", "required": False, "type": "number"},
        {"key": "languages", "label": "Languages", "required": False, "type": "string"},
        {"key": "sexualOrientation", "label": "Sexual Orientation", "required": False, "type": "string"},
        {"key": "disability", "label": "Disability", "required": False, "type": "string"},
        {"key": "genderIdentity", "label": "Gender Identity", "required": False, "type": "string"},
    ]
    return {
        "actionVersion": "1.0.0",
        "key": "exportCandidate",
        "label": "Export Candidate to Fourth",
        "description": "Export the candidate details to Fourth UK Employee API with comprehensive employee data",
        "formFields": list(fields),
        "submitEndpoint": "/submit",
    }


# Called when submit is clicked - sends data to Fourth API
@app.post("/submit")
async def submit(payload: dict):
    try:
        # Extract configuration values
        username = helpers.get_config_value(payload, "username")
        password = helpers.get_config_value(payload, "password")
        organisation_id = helpers.get_config_value(payload, "organisationId")
        root_url = helpers.get_config_value(payload, "rootUrl")
        
        # Extract all form field values into a dictionary
        form_data = {}
        for field in payload.get("formFields", []):
            form_data[field["key"]] = field.get("value")
        
        # Validate required configuration
        if not all([username, password, organisation_id, root_url]):
            return {
                "resultVersion": "1.0.0",
                "key": "exportCandidate",
                "success": False,
                "errors": [{"key": "configuration", "error": "Missing required configuration values"}],
                "toast": {"error": "Configuration Error: Missing required Fourth API credentials"},
            }
        
        # Validate required form fields according to Fourth API specification
        required_fields = [
            "firstName", "surname", "dateOfBirth", "gender", "address1", "town",
            "location", "division", "jobTitle", "startDate", "paidByRota", 
            "includedInRota", "employmentType"
        ]
        missing_fields = [field for field in required_fields if not form_data.get(field)]
        
        if missing_fields:
            return {
                "resultVersion": "1.0.0",
                "key": "exportCandidate",
                "success": False,
                "errors": [{"key": "form", "error": f"Missing required fields: {', '.join(missing_fields)}"}],
                "toast": {"error": f"Form Error: Missing required fields: {', '.join(missing_fields)}"},
            }
        
        # Validate phone number requirement (either HomeTel or MobileTel required)
        if not form_data.get("homeTel") and not form_data.get("mobileTel"):
            return {
                "resultVersion": "1.0.0",
                "key": "exportCandidate",
                "success": False,
                "errors": [{"key": "form", "error": "Either Home Telephone or Mobile Telephone is required"}],
                "toast": {"error": "Form Error: Either Home Telephone or Mobile Telephone is required"},
            }
        
        # Validate pay-related fields based on PaidByRota
        paid_by_rota = form_data.get("paidByRota", "").lower()
        if paid_by_rota in ["yes", "y"]:
            # For hourly/shift workers, PayType and RateOfPay are required
            if not form_data.get("payType"):
                return {
                    "resultVersion": "1.0.0",
                    "key": "exportCandidate",
                    "success": False,
                    "errors": [{"key": "form", "error": "PayType is required when PaidByRota is Yes"}],
                    "toast": {"error": "Form Error: PayType is required when PaidByRota is Yes"},
                }
        elif paid_by_rota in ["no", "n"]:
            # For salaried workers, AnnualSalary is required
            if not form_data.get("annualSalary"):
                return {
                    "resultVersion": "1.0.0",
                    "key": "exportCandidate",
                    "success": False,
                    "errors": [{"key": "form", "error": "AnnualSalary is required when PaidByRota is No"}],
                    "toast": {"error": "Form Error: AnnualSalary is required when PaidByRota is No"},
                }
        
        # Build the complete employee payload using helper function
        employee_data = helpers.build_employee_payload(form_data)
        
        # Create Basic Auth header
        auth_header = helpers.create_basic_auth_header(username, password)
        
        # Construct the API URL
        api_url = f"{root_url}/{organisation_id}/employees"
        
        # Send POST request to Fourth API
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                api_url,
                json=employee_data,
                headers={
                    "Authorization": auth_header,
                    "Content-Type": "application/json",
                },
            )
            
            # Handle successful response (200-201)
            if response.status_code in [200, 201]:
                first_name = form_data.get("firstName", "Employee")
                surname = form_data.get("surname", "")
                return {
                    "resultVersion": "1.0.0",
                    "key": "exportCandidate",
                    "success": True,
                    "message": f"{first_name} {surname} successfully sent to Fourth.",
                }
            
            # Handle error response
            else:
                error_message = f"Fourth API returned {response.status_code}"
                try:
                    error_detail = response.json()
                    if isinstance(error_detail, dict) and "message" in error_detail:
                        error_message += f": {error_detail['message']}"
                except:
                    error_message += f": {response.text}"
                
                return {
                    "resultVersion": "1.0.0",
                    "key": "exportCandidate",
                    "success": False,
                    "errors": [{"key": "api", "error": f"Fourth API returned {response.status_code}"}],
                    "toast": {"error": f"Fourth API Error: {error_message}"},
                }
    
    except httpx.TimeoutException:
        return {
            "resultVersion": "1.0.0",
            "key": "exportCandidate",
            "success": False,
            "errors": [{"key": "timeout", "error": "Request timeout"}],
            "toast": {"error": "Fourth API Error: Request timeout"},
        }
    
    except httpx.RequestError as e:
        return {
            "resultVersion": "1.0.0",
            "key": "exportCandidate",
            "success": False,
            "errors": [{"key": "request", "error": "Network error"}],
            "toast": {"error": f"Fourth API Error: Network error - {str(e)}"},
        }
    
    except Exception as e:
        return {
            "resultVersion": "1.0.0",
            "key": "exportCandidate",
            "success": False,
            "errors": [{"key": "unexpected", "error": "Unexpected error occurred"}],
            "toast": {"error": f"Fourth API Error: {str(e)}"},
        }