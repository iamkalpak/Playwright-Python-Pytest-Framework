from random import random
from services.utils.fake_value_generator import fake_values
import random


class HotWorksAuthorizationServiceBuilder:
    def __init__(self):
        self.hot_works_authorization_service = {
            # field values
            "Dangerous Goods On Board":None,
            "Performed by":"",
            "Location of works":"",
            "Description of works":"",
            "Requested Hot Works Start Time":"",
            "Requested Hot Works End Time":"",
            "Person in Charge": "",
            "Person in Charge Phone":"",

        }

    def with_Requested_Hot_Works_Start_Time(self, value: str = ""):
        self.hot_works_authorization_service.update({"Requested Hot Works Start Time": value})
        return self

    def with_Requested_Hot_Works_End_Time(self, value: str = ""):
        self.hot_works_authorization_service.update({"Requested Hot Works End Time": value})
        return self

    def with_Dangerous_Goods_On_Board(self, value: bool = None):
        bool_val = random.choice([True, False])
        if value is None:
            value = bool_val
        self.hot_works_authorization_service.update({"Dangerous Goods On Board": value})
        return self

    def with_Performed_by(self, value: str = ""):
        options = ["Ship Staff", "Contractor"]
        if value == "":
            value = random.choice(options)
        self.hot_works_authorization_service.update({"Performed by": value})
        return self

    def with_Location_of_works(self, value: str = fake_values.generate_random_text()):
        self.hot_works_authorization_service.update({"Location of works": value})
        return self

    def with_Description_of_works(self, value: str = fake_values.generate_random_text()):
        self.hot_works_authorization_service.update({"Description of works": value})
        return self

    def with_Person_in_Charge(self, value: str = fake_values.generate_first_name()):
        self.hot_works_authorization_service.update({"Person in Charge": value})
        return self

    def with_Person_in_Charge_Phone(self, value: str = fake_values.generate_phone_number()):
        self.hot_works_authorization_service.update({"Person in Charge Phone": value})
        return self

    def build(self):
        return self.hot_works_authorization_service