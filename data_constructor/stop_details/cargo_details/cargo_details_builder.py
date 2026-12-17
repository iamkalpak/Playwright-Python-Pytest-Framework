import random
from typing import Any, Optional
from services.utils.fake_value_generator import fake_values

class StopCargoDetailsBuilder:
    def __init__(self):
        self.cargo_details = {
            "Cargo": "",
            "Discharge": "",
            "Load": "",

        }

    def with_Cargo_Discharge(self, value: str = fake_values.generate_integer(min_val=400, max_val=800)):
        self.cargo_details.update({"Discharge": str(value)})
        return self

    def with_Cargo_Load(self, value: str = fake_values.generate_integer(min_val=400, max_val=800)):
        self.cargo_details.update({"Load": str(value)})
        return self


    def build(self):
        return self.cargo_details