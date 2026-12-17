from data_constructor.demo_apps.contact_enquiry_builder import ContactEnquiryBuilder


class ContactEnquiryStrategy:
    def build(self, builder: ContactEnquiryBuilder) -> dict:
        raise NotImplementedError("Contact enquiry strategy not implemented")


class DemoBnb_Agent_ContactEnquiry_Create(ContactEnquiryStrategy):
    # Product_Source_Section_Event naming convention
    def build(self, builder: ContactEnquiryBuilder) -> dict:
        return (
            builder
            .with_name()
            .with_email()
            .with_phone()
            .with_subject()
            .with_message()
            .build()
        )
