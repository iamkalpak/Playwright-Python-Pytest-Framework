from data_constructor.service_application_details.waste_removal_service_builder import (WasteRemovalServiceApplicationBuilder,)
from services.utils.fake_value_generator import fake_values

class WasteRemovalServiceApplicationStrategy:
    def __init__(self):
        self.waste_removal_service_application_details = WasteRemovalServiceApplicationBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Waste Removal Service Application Details Type Not Implemented")

class WasteRemovalServiceApplicationsPermit(WasteRemovalServiceApplicationStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.waste_removal_service_application_details
            .with_Date_of_Last_Delivery()
            .with_Amount_of_wastes_residuals_retained_on_board()
            .with_Maximum_Pumping()
            .with_Max_Dedicated_Storage()
            # .with_To_Be_Discharged()
            .with_Estimate_amount_of_wastes_residuals_to_be_generated_between_notification_and_next_port_of_call()
            .with_Waste_Type()
            .with_Emergency_24_7_Phone()
            .build()
        )