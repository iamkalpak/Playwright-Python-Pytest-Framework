from random import random
from services.utils.fake_value_generator import fake_values
import random


class Special_Cargo_Request_Builder:
    def __init__(self):
        self.specialcargorequest = {
            # field values
            "Dangerous Goods Dwell Time":"",
            "UNNO":"",
            "Net Explosive Quantity":"",
            "Unit":"",
            "Purpose":"",
            "Emergency 24/7 Phone":"",

        }

    def with_Dangerous_Goods_Dwell_Time(self, value: str = fake_values.generate_integer(min_val=1, max_val=5)):
        self.specialcargorequest.update({"Dangerous Goods Dwell Time": value})
        return self

    def with_UNNO(self, value: str = ""):
        self.specialcargorequest.update({"UNNO": value})
        return self

    def with_Net_Explosive_Quantity(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.specialcargorequest.update({"Net Explosive Quantity": value})
        return self

    def with_Purpose(self, value: str = fake_values.generate_random_text(chars=5)):
        self.specialcargorequest.update({"Purpose": value})
        return self

    def with_Unit(self, value: str = ""):
        options = ["Tonnes", "Cubic Metres", "Kilograms"]
        if value == "":
            value = random.choice(options)
        self.specialcargorequest.update({"Unit": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.specialcargorequest.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.specialcargorequest