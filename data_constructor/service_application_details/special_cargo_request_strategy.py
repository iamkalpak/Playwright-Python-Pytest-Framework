from data_constructor.service_application_details.special_cargo_request_builder import (Special_Cargo_Request_Builder,)

class Special_Cargo_Request_Strategy:
    def __init__(self):
        self.special_cargo_request_details = Special_Cargo_Request_Builder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Special Cargo Request Details Type Not Implemented")

class Special_Cargo_Request_ApplicationsPermit(Special_Cargo_Request_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.special_cargo_request_details
            .with_Dangerous_Goods_Dwell_Time()
            .with_UNNO()
            .with_Net_Explosive_Quantity()
            .with_Unit()
            .with_Purpose()
            .with_Emergency_24_7_Phone()
            .build()
        )