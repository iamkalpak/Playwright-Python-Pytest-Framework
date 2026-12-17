import uuid

from services.utils.fake_value_generator import fake_values


class ContactEnquiryBuilder:
    """Fields of the Restful-Booker Platform front-page contact form (B&B "agent" side).

    Values are generated inside each method, not in default arguments, so every build
    gets fresh data. Site validation: phone 11-21 chars, subject 5-100, message 20-2000.
    """

    def __init__(self):
        self.enquiry = {
            "Name": "",
            "Email": "",
            "Phone": "",
            "Subject": "",
            "Message": "",
        }

    def with_name(self, value: str = ""):
        self.enquiry["Name"] = value or f"{fake_values.generate_first_name()} {fake_values.generate_last_name()}"
        return self

    def with_email(self, value: str = ""):
        # example.com is reserved for documentation, so no real mailbox is targeted.
        self.enquiry["Email"] = value or f"qa.{uuid.uuid4().hex[:8]}@example.com"
        return self

    def with_phone(self, value: str = ""):
        self.enquiry["Phone"] = value or "07" + "".join(str(fake_values.generate_integer(0, 9)) for _ in range(9))
        return self

    def with_subject(self, value: str = ""):
        # Unique token so the admin side can find exactly this message on a shared demo site.
        self.enquiry["Subject"] = value or f"Automation enquiry {uuid.uuid4().hex[:8].upper()}"
        return self

    def with_message(self, value: str = ""):
        self.enquiry["Message"] = value or (
            "Automated framework demo message: please confirm availability for a double room."
        )
        return self

    def build(self) -> dict:
        return dict(self.enquiry)
