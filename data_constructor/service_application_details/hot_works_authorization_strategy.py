from data_constructor.service_application_details.hot_works_authorization_builder import (HotWorksAuthorizationServiceBuilder,)

class Hot_Works_Authorization_Service_Strategy:
    def __init__(self):
        self.hot_works_authorization_service_details = HotWorksAuthorizationServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Hot Works Authorization Service Details Type Not Implemented")

class Hot_Works_Authorization_Service_ApplicationsPermit(Hot_Works_Authorization_Service_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.hot_works_authorization_service_details
            .with_Requested_Hot_Works_Start_Time()
            .with_Requested_Hot_Works_End_Time()
            .with_Dangerous_Goods_On_Board()
            .with_Performed_by()
            .with_Location_of_works()
            .with_Description_of_works()
            .with_Person_in_Charge()
            .with_Person_in_Charge_Phone()
            .build()
        )