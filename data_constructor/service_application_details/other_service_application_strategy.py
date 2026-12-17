from data_constructor.service_application_details.other_service_application_builder import (OtherServiceApplicationBuilder,)
from services.utils.fake_value_generator import fake_values

class OtherServiceApplicationStrategy:
    def __init__(self):
        self.other_service_application_details = OtherServiceApplicationBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Other Service Application Details Type Not Implemented")

class OtherServiceApplicationsPermit(OtherServiceApplicationStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.other_service_application_details
            .with_Estimated_Start_Time()
            .with_Estimated_End_Time()
            .with_Additional_precautions_to_be_taken_by_Port_Control_Comments()
            .with_Emergency_24_7_Phone()
            .build()
        )