from data_constructor.stop_details.pob_details.pob_details_builder import (StopPOBDetailsBuilder,)
from services.utils.fake_value_generator import fake_values


class POBDetailsStrategy:
    def __init__(self):
        self.base_pob_details = StopPOBDetailsBuilder()

    def build(self, pob_details: dict)-> dict:
        raise NotImplementedError("POB Details Type Not Implemented")

class ChangeRequest_POB(POBDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, pob_details: dict)-> dict:
        return (
            self.base_pob_details
            .with_Passengers_on_Arrival()
            .with_Passengers_on_Departure()
            .with_Crew_on_Arrival()
            .with_Crew_on_Departure()
            .build()
        )