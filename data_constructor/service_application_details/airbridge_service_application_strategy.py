from data_constructor.service_application_details.airbridge_service_application_builder import (AirbridgeServiceBuilder,)
from services.utils.fake_value_generator import fake_values

class AirbridgeServiceStrategy:
    def __init__(self):
        self.airbridge_service_details = AirbridgeServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Airbridge Service Details Type Not Implemented")

class Airbridge_ApplicationsPermit(AirbridgeServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.airbridge_service_details
            .with_Airbridge_Quantity()
            .with_Airbridges()
            .with_Emergency_24_7_Phone()
            .build()
        )