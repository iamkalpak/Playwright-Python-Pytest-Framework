from data_constructor.general_details.general_details_builder import (GeneralDetailsBuilder,)
from services.utils.fake_value_generator import fake_values

class GeneralDetailsStrategy:
    def __init__(self):
        self.base_general_details = GeneralDetailsBuilder()

    def build(self, general_details: dict)-> dict:
        raise NotImplementedError("General Details Type Not Implemented")

class InitialVesselVisit_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_ETAP()
            .with_ETDB()
            # .with_Remarks()
            .build()
        )

class Change_Request_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Vessel_Name("CAROLINE MAERSK")
            .with_ETAP(fake_values._generate_date_or_time(0.25,0.25,0,0))
            .with_ETDB(fake_values._generate_date_or_time(5.25,5.25,0,0))
            .build()
        )