from random import random
from services.utils.fake_value_generator import fake_values
import random


class NonRoutineTowageServiceBuilder:
    def __init__(self):
        self.non_routine_towage_service = {
            # field values
            "Estimated Movement Time": "",
            "Type of Towage Operation":"",
            "Towage From": "",
            "Towage To": "",
            "Draft": "",
            "Overall tow length": "",
            "Is the tow manned?":None,
            "Are safe boarding arrangements available on each vessel requiring a pilot?":None,
            "Brief Description of towing and mooring operation":"",
            "What functioning propulsion/steerage does the tow have?":"",
            "Name": "",
            "Position": "",
            "Contact Telephone No": "",
            "Email": "",
            "Emergency 24/7 Phone":"",

        }

    def with_Estimated_Movement_Time(self, value: str = ""):
        self.non_routine_towage_service.update({"Estimated Movement Time": value})
        return self

    def with_Type_of_Towage_Operation(self, value: str = ""):
        options = ["Dead Ship", "Barge", "Unusual Object"]
        if value == "":
            value = random.choice(options)
        self.non_routine_towage_service.update({"Type of Towage Operation": value})
        return self

    def with_Towage_From(self, value: str = ""):
        options = ["Berth 1", "Berth 2", "Berth 3", "Berth 4", "Berth 5", "Berth 5B", "Berth 6", "Berth 7", "Berth 8", "Berth 9", "Berth 10",
                   "Berth 11", "Berth 16", "Berth 23", "Berth 24", "Berth 25", "Berth 26", "Anchorage 01", "Anchorage 02", "Anchorage 03",
                   "Anchorage 04", "Anchorage 05", "Anchorage 06", "Anchorage 07", "Anchorage 08", "Anchorage 09", "Anchorage 10", "Anchorage 11",
                   "Anchorage 12", "Anchorage 13", "Anchorage 14", "Anchorage 15", "Anchorage 16"]
        if value == "":
            value = random.choice(options)
        self.non_routine_towage_service.update({"Towage From": value})
        return self

    def with_Towage_To(self, value: str = ""):
        options = ["Berth 1", "Berth 2", "Berth 3", "Berth 4", "Berth 5", "Berth 5B", "Berth 6", "Berth 7", "Berth 8", "Berth 9", "Berth 10",
                   "Berth 11", "Berth 16", "Berth 23", "Berth 24", "Berth 25", "Berth 26", "Anchorage 01", "Anchorage 02", "Anchorage 03",
                   "Anchorage 04", "Anchorage 05", "Anchorage 06", "Anchorage 07", "Anchorage 08", "Anchorage 09", "Anchorage 10", "Anchorage 11",
                   "Anchorage 12", "Anchorage 13", "Anchorage 14", "Anchorage 15", "Anchorage 16"]
        if value == "":
            value = random.choice(options)
        self.non_routine_towage_service.update({"Towage To": value})
        return self

    def with_What_functioning_propulsion_steerage_does_the_tow_have(self, value: str = ""):
        options = ["Propeller(s)", "Thruster(s)", "Rudder(s)"]
        if value == "":
            value = random.choice(options)
        self.non_routine_towage_service.update({"What functioning propulsion/steerage does the tow have?": value})
        return self

    def with_Is_the_tow_manned(self, value: bool = None):
        bool_val = random.choice([True, False])
        if value is None:
            value = bool_val
        self.non_routine_towage_service.update({"Is the tow manned?": value})
        return self

    def with_Are_safe_boarding_arrangements_available_on_each_vessel_requiring_a_pilot(self, value: bool = None):
        bool_val = random.choice([True, False])
        if value is None:
            value = bool_val
        self.non_routine_towage_service.update({"Are safe boarding arrangements available on each vessel requiring a pilot?": value})
        return self

    def with_Draft(self, value: str = fake_values.generate_integer(min_val=1, max_val=10)):
        self.non_routine_towage_service.update({"Draft": value})
        return self

    def with_Overall_tow_length(self, value: str = fake_values.generate_integer(min_val=1, max_val=10)):
        self.non_routine_towage_service.update({"Overall tow length": value})
        return self

    def with_Brief_Description_of_towing_and_mooring_operation(self, value: str = fake_values.generate_random_text()):
        self.non_routine_towage_service.update({"Brief Description of towing and mooring operation": value})
        return self

    def with_Name(self, value: str = fake_values.generate_first_name()):
        self.non_routine_towage_service.update({"Name": value})
        return self

    def with_Position(self, value: str = fake_values.generate_job_title()):
        self.non_routine_towage_service.update({"Position": value})
        return self

    def with_Contact_Telephone_No(self, value: str = fake_values.generate_phone_number()):
        self.non_routine_towage_service.update({"Contact Telephone No": value})
        return self

    def with_Email(self, value: str = fake_values.generate_email()):
        self.non_routine_towage_service.update({"Email": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.non_routine_towage_service.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.non_routine_towage_service