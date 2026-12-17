from random import random

from services.utils.fake_value_generator import fake_values
import random


class AirbridgeServiceBuilder:
    def __init__(self):
        self.airbridgeservice = {
            # field values
            "Airbridge Quantity":"",
            "Airbridges":"",
            "Emergency 24/7 Phone":"",

        }

    def with_Airbridge_Quantity(self, value: str = str(fake_values.generate_integer(min_val=1, max_val=2))):
        self.airbridgeservice.update({"Airbridge Quantity": value})
        return self

    def with_Airbridges(self, value: str = ""):
        airbridge_options = ["Airbridge 1"]
        if value == "":
            value = random.choice(airbridge_options)
        self.airbridgeservice.update({"Airbridges": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.airbridgeservice.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.airbridgeservice