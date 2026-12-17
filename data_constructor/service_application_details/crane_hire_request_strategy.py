from data_constructor.service_application_details.crane_hire_request_builder import (Crane_Hire_Request_Builder,)

class Crane_Hire_Request_Strategy:
    def __init__(self):
        self.crane_hire_request_details = Crane_Hire_Request_Builder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Crane Hire Request Details Type Not Implemented")

class Crane_Hire_Request_ApplicationsPermit(Crane_Hire_Request_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.crane_hire_request_details
            .with_Crane_Number()
            .with_Are_you_providing_a_service_to_a_customer()
            .with_Details_of_Items_being_lifted()
            .with_Maximum_Weight_of_Items_being_lifted()
            .with_Unit()
            .with_Number_of_Lifts()
            .with_Type_of_Lift()
            .with_Lifting_Equipment()
            .with_Maximum_radius_of_lift()
            .with_Contact_Name()
            .with_Contact_Number()
            .with_Company_Name()
            .with_Person_in_Charge()
            .with_Address()
            .with_Employer()
            .with_Postal_Code()
            .with_Person_in_Charge_Phone()
            .build()
        )