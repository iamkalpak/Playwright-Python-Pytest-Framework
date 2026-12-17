from data_constructor.service_application_details.overboard_maintenance_service_builder import (OverboardMaintenanceServiceBuilder,)
from services.utils.fake_value_generator import fake_values

class OverboardMaintenanceServiceStrategy:
    def __init__(self):
        self.overboard_maintenance_service_details = OverboardMaintenanceServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Overboard Maintenance Service Details Type Not Implemented")

class OverboardMaintenance_ApplicationsPermit(OverboardMaintenanceServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.overboard_maintenance_service_details
            .with_Dangerous_Goods_On_Board()
            .with_From()
            .with_To()
            .with_Nature_of_Work_to_be_Carried_at_Berth_or_at_Anchor()
            .with_Detail_Precautions_and_Safety_Measures()
            .with_Details_Measures_to_prevent_Pollution()
            .with_Emergency_24_7_Phone()
            .build()
        )