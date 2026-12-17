from random import random
from services.utils.fake_value_generator import fake_values
import random


class EngineImmobilizationServiceBuilder:
    def __init__(self):
        self.engine_immobilization_service = {
            # field values
            "Dangerous Goods On Board":None,
            "Reason for the Immobilization":"",
            "Cargo Types":"",
            "Estimated Time to Mobilize Engine in Emergency":"",
            "Requested Engine Immobilization Start Time":"",
            "Requested Engine Immobilization End Time":"",
            "Person in Charge": "",
            "Person in Charge Phone":"",

        }

    def with_Requested_Engine_Immobilization_Start_Time(self, value: str = ""):
        self.engine_immobilization_service.update({"Requested Engine Immobilization Start Time": value})
        return self

    def with_Requested_Engine_Immobilization_End_Time(self, value: str = ""):
        self.engine_immobilization_service.update({"Requested Engine Immobilization End Time": value})
        return self

    def with_Dangerous_Goods_On_Board(self, value: bool = None):
        bool_val = random.choice([True, False])
        if value is None:
            value = bool_val
        self.engine_immobilization_service.update({"Dangerous Goods On Board": value})
        return self

    def with_Reason_for_the_Immobilization(self, value: str = ""):
        options = ["Class/MCA Inspection", "Engine Defect", "Engine Repairs", "Other", "Routine Maintenance"]
        if value == "":
            value = random.choice(options)
        self.engine_immobilization_service.update({"Reason for the Immobilization": value})
        return self

    def with_Cargo_Types(self, value: str = fake_values.generate_random_text()):
        self.engine_immobilization_service.update({"Cargo Types": value})
        return self

    def with_Estimated_Time_to_Mobilize_Engine_in_Emergency(self, value: str = fake_values.generate_integer(min_val=1, max_val=5)):
        self.engine_immobilization_service.update({"Estimated Time to Mobilize Engine in Emergency": value})
        return self

    def with_Person_in_Charge(self, value: str = fake_values.generate_first_name()):
        self.engine_immobilization_service.update({"Person in Charge": value})
        return self

    def with_Person_in_Charge_Phone(self, value: str = fake_values.generate_phone_number()):
        self.engine_immobilization_service.update({"Person in Charge Phone": value})
        return self

    def build(self):
        return self.engine_immobilization_service