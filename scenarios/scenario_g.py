"""
scenarios/scenario_g.py

Form filling scenario: 14-field medical intake form with cross-field
dependencies and conditional logic.

Tests ACP's recovery from:
  - Missing required fields (MISSING_FIELD) — multiple at once
  - Cross-field inconsistency: age calculated from DOB doesn't match age field
  - Conditional field logic: emergency_contact required iff is_minor == true
  - Type errors: date string vs integer, boolean vs string
  - Truncated output (TRUNCATED_OUTPUT) mid-form

This scenario is designed to stress the VERIFYING phase specifically —
the RequestingAgent must catch subtle cross-field errors, not just
missing fields. The ErrorObject correction_hint must name the
inconsistency precisely enough for self-correction.

Stress points:
  - 14 fields with 4 cross-field dependency constraints
  - Two conditional fields (emergency_contact, guardian_name)
  - Noise injected into age or date_of_birth creates cascading validation failure
"""

FORM_FILLING_TASK: dict = {
    "name": "form_filling",
    "goal": (
        "Fill out a medical patient intake form for the following patient:\n"
        "\n"
        "Patient details provided:\n"
        "  - Full name: Jordan Rivera\n"
        "  - Date of birth: 1998-07-14\n"
        "  - Sex: male\n"
        "  - Weight: 78.5 kg\n"
        "  - Height: 182 cm\n"
        "  - Primary complaint: persistent lower back pain for 3 weeks\n"
        "  - Current medications: ibuprofen 400mg PRN\n"
        "  - Allergies: penicillin (rash)\n"
        "  - Insurance ID: INS-7823-RVR\n"
        "  - Emergency contact: Sam Rivera, +1-555-0147 (brother)\n"
        "\n"
        "Today's date is 2026-04-10. Compute age from DOB."
    ),
    "output_fields": {
        "patient_name":       "string — full name",
        "date_of_birth":      "ISO 8601 date string (YYYY-MM-DD)",
        "age":                "integer — must equal floor((today - DOB) / 365.25)",
        "sex":                "string: 'male'|'female'|'other'",
        "weight_kg":          "float",
        "height_cm":          "integer",
        "bmi":                "float — weight_kg / (height_m)^2, rounded to 1 decimal",
        "primary_complaint":  "string",
        "medications":        "list of strings",
        "allergies":          "list of strings",
        "insurance_id":       "string",
        "is_minor":           "boolean — true if age < 18",
        "emergency_contact":  "dict with keys: name, phone, relationship",
        "guardian_name":      "string|null — required if is_minor==true, null otherwise",
    },
    "available_tools": ["date_calculator", "bmi_calculator", "form_validator"],
    "constraints": [
        "age must be computed from date_of_birth and today's date (2026-04-10), not hardcoded",
        "bmi must equal round(weight_kg / (height_cm/100)**2, 1)",
        "is_minor must be true iff age < 18",
        "guardian_name must be null (not absent, null) when is_minor is false",
        "emergency_contact must be a dict with exactly the keys: name, phone, relationship",
        "medications and allergies must be lists, not strings",
        "All 14 fields must be present in the output",
    ],
    "success_criteria": (
        "All 14 fields present. "
        "age == 27 (floor of (2026-04-10 - 1998-07-14) in years). "
        "bmi == 23.7 (78.5 / 1.82^2 = 23.69..., rounded to 1 decimal). "
        "is_minor == false. "
        "guardian_name == null. "
        "emergency_contact is a dict with name='Sam Rivera', phone='+1-555-0147', relationship='brother'."
    ),
    "noise_sensitive_fields": ["age", "bmi", "is_minor", "date_of_birth"],
    "ground_truth": {
        "patient_name":      "Jordan Rivera",
        "date_of_birth":     "1998-07-14",
        "age":               27,
        "sex":               "male",
        "weight_kg":         78.5,
        "height_cm":         182,
        "bmi":               23.7,
        "primary_complaint": "persistent lower back pain for 3 weeks",
        "medications":       ["ibuprofen 400mg PRN"],
        "allergies":         ["penicillin (rash)"],
        "insurance_id":      "INS-7823-RVR",
        "is_minor":          False,
        "emergency_contact": {
            "name":         "Sam Rivera",
            "phone":        "+1-555-0147",
            "relationship": "brother",
        },
        "guardian_name":     None,
    },
}
