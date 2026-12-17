from data_constructor.service_application_details.engine_immobilization_service_builder import (EngineImmobilizationServiceBuilder,)

class Engine_Immobilization_Service_Strategy:
    def __init__(self):
        self.engine_immobilization_service_details = EngineImmobilizationServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Engine Immobilization Service Details Type Not Implemented")

class Engine_Immobilization_Service_ApplicationsPermit(Engine_Immobilization_Service_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.engine_immobilization_service_details
            .with_Requested_Engine_Immobilization_Start_Time()
            .with_Requested_Engine_Immobilization_End_Time()
            .with_Dangerous_Goods_On_Board()
            .with_Reason_for_the_Immobilization()
            .with_Cargo_Types()
            .with_Estimated_Time_to_Mobilize_Engine_in_Emergency()
            .with_Person_in_Charge()
            .with_Person_in_Charge_Phone()
            .build()
        )