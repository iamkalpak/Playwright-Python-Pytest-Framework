from data_constructor.service_application_details.mobile_crane_request_builder import (Mobile_Crane_Request_Builder,)

class Mobile_Crane_Request_Strategy:
    def __init__(self):
        self.mobile_crane_request_details = Mobile_Crane_Request_Builder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Mobile Crane Request Details Type Not Implemented")

class Mobile_Crane_Request_ApplicationsPermit(Mobile_Crane_Request_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.mobile_crane_request_details
            .with_Name_of_Customer()
            .with_Customer_Address()
            .with_Customer_Post_Code()
            .with_Customer_Telephone()
            .with_Name_of_Applicant()
            .with_Applicant_Address()
            .with_Applicant_Post_Code()
            .with_Applicant_Telephone()
            .with_Details_of_Items_being_lifted()
            .with_Weight_of_Items_being_lifted()
            .with_Unit()
            .with_Number_of_Lifts()
            .with_Type_of_Lift()
            .with_Maximum_radius_of_lift()
            .with_Requested_Start_Time()
            .with_Requested_End_Time()
            .with_Person_in_Charge()
            .with_Address()
            .with_Employer()
            .with_Postal_Code()
            .with_Person_in_Charge_Phone()
            .build()
        )