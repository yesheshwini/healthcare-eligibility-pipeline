PARTNER_CONFIG = {
    "acme_health": {
        "file_path": "data/acme.txt",
        "delimiter": "|",
        "partner_code": "ACME",
        "column_mapping": {
            "MBI": "external_id",
            "FNAME": "first_name",
            "LNAME": "last_name",
            "DOB": "dob",
            "EMAIL": "email",
            "PHONE": "phone"
        },
        "date_format": "%m/%d/%Y"
    },
    "better_care": {
        "file_path": "data/bettercare.csv",
        "delimiter": ",",
        "partner_code": "BETTER",
        "column_mapping": {
            "subscriber_id": "external_id",
            "first_name": "first_name",
            "last_name": "last_name",
            "date_of_birth": "dob",
            "email": "email",
            "phone": "phone"
        },
        "date_format": "%Y-%m-%d"
    },
    "healthplus": {
    "file_path": "data/healthplus.dat",
    "delimiter": "^",
    "partner_code": "HEALTHPLUS",
    "column_mapping": {
        "member_id": "external_id",
        "given_name": "first_name",
        "surname": "last_name",
        "birth_date": "dob",
        "email_address": "email",
        "contact_number": "phone"
    },
    "date_format": "%d-%m-%Y"
}
}