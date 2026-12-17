from data_constructor.service_application_details.gangway_service_application_builder import (GangwayServiceBuilder,)
from services.utils.fake_value_generator import fake_values

class GangwayServiceStrategy:
    def __init__(self):
        self.gangway_service_details = GangwayServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Gangway Service Details Type Not Implemented")

class Gangway_ApplicationsPermit(GangwayServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.gangway_service_details
            .with_From()
            .with_To()
            .with_Gangway_Number()
            .with_Gangway()
            .with_Operator()
            .with_Emergency_24_7_Phone()
            .build()
        )