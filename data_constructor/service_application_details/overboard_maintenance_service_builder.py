from random import random
from services.utils.fake_value_generator import fake_values
import random


class OverboardMaintenanceServiceBuilder:
    def __init__(self):
        self.overboard_maintenance_service = {
            # field values
            "Dangerous Goods On Board":None,
            "Nature of Work to be Carried at Berth or at Anchor":"",
            "Detail Precautions & Safety Measures":"",
            "Details Measures to prevent Pollution":"",
            "From":"",
            "To":"",
            "Emergency 24/7 Phone":"",

        }

    def with_From(self, value: str = ""):
        self.overboard_maintenance_service.update({"From": value})
        return self

    def with_To(self, value: str = ""):
        self.overboard_maintenance_service.update({"To": value})
        return self

    def with_Dangerous_Goods_On_Board(self, value: bool = None):
        bool_val = random.choice([True, False])
        if value is None:
            value = bool_val
        self.overboard_maintenance_service.update({"Dangerous Goods On Board": value})
        return self

    def with_Nature_of_Work_to_be_Carried_at_Berth_or_at_Anchor(self, value: str = fake_values.generate_random_text()):
        self.overboard_maintenance_service.update({"Nature of Work to be Carried at Berth or at Anchor": value})
        return self

    def with_Detail_Precautions_and_Safety_Measures(self, value: str = fake_values.generate_random_text()):
        self.overboard_maintenance_service.update({"Detail Precautions & Safety Measures": value})
        return self

    def with_Details_Measures_to_prevent_Pollution(self, value: str = fake_values.generate_random_text()):
        self.overboard_maintenance_service.update({"Details Measures to prevent Pollution": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.overboard_maintenance_service.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.overboard_maintenance_service