from random import random
from services.utils.fake_value_generator import fake_values
import random


class LifeBoatLaunchServiceBuilder:
    def __init__(self):
        self.lifeboatlaunchservice = {
            # field values
            "From":"",
            "To":"",
            "Reason for Lifeboat Launch":"",
            "Emergency 24/7 Phone":"",

        }

    def with_From(self, value: str = ""):
        self.lifeboatlaunchservice.update({"From": value})
        return self

    def with_To(self, value: str = ""):
        self.lifeboatlaunchservice.update({"To": value})
        return self

    def with_Reason_for_Lifeboat_Launch(self, value: str = ""):
        options = ["Lifeboat Maintenance", "Lifeboat Replacement", "Routine Drill or Training", "Other"]
        if value == "":
            value = random.choice(options)
        self.lifeboatlaunchservice.update({"Reason for Lifeboat Launch": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.lifeboatlaunchservice.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.lifeboatlaunchservice