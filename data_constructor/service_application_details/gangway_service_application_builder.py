from random import random

from services.utils.fake_value_generator import fake_values
import random


class GangwayServiceBuilder:
    def __init__(self):
        self.gangwayservice = {
            # field values
            "Gangway Number":"",
            "Gangway":"",
            "Operator":"",
            "From":"",
            "To":"",
            "Emergency 24/7 Phone":"",

        }

    def with_From(self, value: str = ""):
        self.gangwayservice.update({"From": value})
        return self

    def with_To(self, value: str = ""):
        self.gangwayservice.update({"To": value})
        return self

    def with_Gangway_Number(self, value: str = str(fake_values.generate_integer(min_val=1, max_val=2))):
        self.gangwayservice.update({"Gangway Number": value})
        return self

    def with_Gangway(self, value: str = ""):
        gangway_options = ["Cruise Single 01", "Cruise Single 02", "Cruise Single 03", "Cruise Single 04", "Cruise Single 05", "Cruise Single 06", "Cruise High Box 01", "Cruise High Box 02", "10m X 0.7m", "4m brow", "10m X 1m"]
        if value == "":
            value = random.choice(gangway_options)
        self.gangwayservice.update({"Gangway": value})
        return self

    def with_Operator(self, value: str = "Port of Tauranga Limited"):
        self.gangwayservice.update({"Operator": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.gangwayservice.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.gangwayservice