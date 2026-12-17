from random import random
from services.utils.fake_value_generator import fake_values
import random


class BulkLiquidTransferServiceBuilder:
    def __init__(self):
        self.bulkliquidtransferservice = {
            # field values
            "Vessel's Maximum Receiving":"",
            "Delivery Method":"",
            "Spacer Barge":"",
            "UNNO":"",
            "Amount":"",
            "Unit":"",
            "Person in Charge":"",
            "Person in Charge Phone":"",

        }

    def with_Vessels_Maximum_Receiving(self, value: str = str(fake_values.generate_integer(min_val=10, max_val=40))):
        self.bulkliquidtransferservice.update({"Vessel's Maximum Receiving": value})
        return self

    def with_Delivery_Method(self, value: str = ""):
        options = ["Barge", "Truck"]
        if value == "":
            value = random.choice(options)
        self.bulkliquidtransferservice.update({"Delivery Method": value})
        return self

    def with_Spacer_Barge(self, value: str = ""):
        options = ["Wilcarry 250", "Wilcarry 300"]
        if value == "":
            value = random.choice(options)
        self.bulkliquidtransferservice.update({"Spacer Barge": value})
        return self

    def with_Unit(self, value: str = ""):
        options = ["Tonnes", "Cubic Metres", "Litres"]
        if value == "":
            value = random.choice(options)
        self.bulkliquidtransferservice.update({"Unit": value})
        return self

    def with_Amount(self, value: str = str(fake_values.generate_integer(min_val=5, max_val=10))):
        self.bulkliquidtransferservice.update({"Amount": value})
        return self

    def with_Person_in_Charge(self, value: str = fake_values.generate_first_name()):
        self.bulkliquidtransferservice.update({"Person in Charge": value})
        return self

    def with_Person_in_Charge_Phone(self, value: str = fake_values.generate_phone_number()):
        self.bulkliquidtransferservice.update({"Person in Charge Phone": value})
        return self

    def build(self):
        return self.bulkliquidtransferservice