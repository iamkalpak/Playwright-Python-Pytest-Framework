from data_constructor.stop_details.cargo_details.cargo_details_builder import (StopCargoDetailsBuilder,)
from services.utils.fake_value_generator import fake_values


class CargoDetailsStrategy:
    def __init__(self):
        self.base_cargo_details = StopCargoDetailsBuilder()

    def build(self, cargo_details: dict)-> dict:
        raise NotImplementedError("Cargo Details Type Not Implemented")

class ChangeRequest_Cargo(CargoDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, cargo_details: dict)-> dict:
        return (
            self.base_cargo_details
            .with_Cargo_Discharge()
            .with_Cargo_Load()
            .build()
        )