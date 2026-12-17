import random
from typing import Any, Optional
from services.utils.fake_value_generator import fake_values

class StopPOBDetailsBuilder:
    def __init__(self):
        self.pob_details = {
            "Passengers on Arrival":"",
            "Passengers on Departure":"",
            "Crew on Arrival":"",
            "Crew on Departure":"",
        }

    def with_Passengers_on_Arrival(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.pob_details.update({"Passengers on Arrival": str(value)})
        return self

    def with_Passengers_on_Departure(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.pob_details.update({"Passengers on Departure": str(value)})
        return self

    def with_Crew_on_Arrival(self, value: str = fake_values.generate_integer(min_val=5, max_val=20)):
        self.pob_details.update({"Crew on Arrival": str(value)})
        return self

    def with_Crew_on_Departure(self, value: str = fake_values.generate_integer(min_val=5, max_val=20)):
        self.pob_details.update({"Crew on Departure": str(value)})
        return self

    def build(self):
        return self.pob_details