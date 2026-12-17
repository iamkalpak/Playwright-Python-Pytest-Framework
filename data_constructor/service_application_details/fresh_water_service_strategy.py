from data_constructor.service_application_details.fresh_water_service_builder import (FreshWaterServiceBuilder,)
from services.utils.fake_value_generator import fake_values

class FreshWaterServiceStrategy:
    def __init__(self):
        self.fresh_water_service_details = FreshWaterServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Fresh Water Details Type Not Implemented")

class FreshWaterRequest_ApplicationsPermit(FreshWaterServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.fresh_water_service_details
            .with_Fresh_Water_Amount_Requested()
            .with_Units_Requested()
            # .with_Start_Operation_Requested()
            # .with_End_Operation_Requested()
            .build()
        )