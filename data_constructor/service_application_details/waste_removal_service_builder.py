from services.utils.fake_value_generator import fake_values
from random import random
import random

class WasteRemovalServiceApplicationBuilder:
    def __init__(self):
        self.waste_removal_service_application = {
            # field values
            "Date of Last Delivery":"",
            "Estimated End Time":"",
            "Emergency 24/7 Phone":"",
            "Last Port where wastes/residues were delivered":"",
            "Next Port of Delivery":"",
            "Maximum Pumping (Cubic Meters/Hour)":"",
            "Waste Type":"",
            "Waste Subtype":"",
            "Max. Dedicated Storage":"",
            "Amount of wastes/residuals retained on board":"",
            "Port at which remaining wastes/residuals will be delivered":"",
            "Estimate amount of wastes/residuals to be generated between notification and next port of call":"",
            "To Be Discharged":"",
        }

    def with_Date_of_Last_Delivery(self, date_time: str = fake_values._generate_date_or_time(0,0,0,0)):
        self.waste_removal_service_application.update({"Date of Last Delivery": date_time})
        return self

    def with_Maximum_Pumping(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.waste_removal_service_application.update({"Maximum Pumping (Cubic Meters/Hour)": value})
        return self

    def with_Max_Dedicated_Storage(self, value: str = fake_values.generate_integer(min_val=30, max_val=50)):
        self.waste_removal_service_application.update({"Max. Dedicated Storage": value})
        return self

    def with_Amount_of_wastes_residuals_retained_on_board(self, value: str = fake_values.generate_integer(min_val=10, max_val=30)):
        self.waste_removal_service_application.update({"Amount of wastes/residuals retained on board": value})
        return self

    def with_To_Be_Discharged(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.waste_removal_service_application.update({"To Be Discharged": value})
        return self

    def with_Estimate_amount_of_wastes_residuals_to_be_generated_between_notification_and_next_port_of_call(self, value: str = fake_values.generate_integer(min_val=10, max_val=50)):
        self.waste_removal_service_application.update({"Estimate amount of wastes/residuals to be generated between notification and next port of call": value})
        return self

    def with_Waste_Type(self, value: str = ""):
        waste_type = ["Waste Oils", "Cargo Assosiated Waste", "Sewage", "Garbage", "Cargo Residues"]
        if value == "":
            value = random.choice(waste_type)
        self.waste_removal_service_application.update({"Waste Type": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.waste_removal_service_application.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.waste_removal_service_application