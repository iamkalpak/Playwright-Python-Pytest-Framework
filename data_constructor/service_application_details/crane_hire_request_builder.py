from random import random
from services.utils.fake_value_generator import fake_values
import random


class Crane_Hire_Request_Builder:
    def __init__(self):
        self.cranehirerequest = {
            # field values
            "Crane Number":"",
            "Start Time":"",
            "End Time":"",
            "Details of Items being lifted":"",
            "Maximum Weight of Items being lifted*":"",
            "Unit":"",
            "Number of Lifts":"",
            "Type of Lift":"",
            "Lifting Equipment":"",
            "Maximum radius of lift":"",
            "Are you providing a service to a customer":"",
            "Contact Name":"",
            "Contact Number":"",
            "Company Name":"",
            "Person in Charge":"",
            "Address":"",
            "Employer":"",
            "Postal Code":"",
            "Person in Charge Phone":"",

        }

    def with_Crane_Number(self, value: str = "Crane 01"):
        self.cranehirerequest.update({"Crane Number": value})
        return self

    def with_Are_you_providing_a_service_to_a_customer(self, value: str = ""):
        options = ["Yes", "No"]
        if value == "":
            value = random.choice(options)
        self.cranehirerequest.update({"Are you providing a service to a customer": value})
        return self

    def with_Details_of_Items_being_lifted(self, value: str = fake_values.generate_random_text(chars=5)):
        self.cranehirerequest.update({"Details of Items being lifted": value})
        return self

    def with_Maximum_Weight_of_Items_being_lifted(self, value: str = fake_values.generate_integer(min_val=5, max_val=20)):
        self.cranehirerequest.update({"Maximum Weight of Items being lifted*": value})
        return self

    def with_Number_of_Lifts(self, value: str = fake_values.generate_integer(min_val=1, max_val=5)):
        self.cranehirerequest.update({"Number of Lifts": value})
        return self

    def with_Maximum_radius_of_lift(self, value: str = fake_values.generate_integer(min_val=5, max_val=10)):
        self.cranehirerequest.update({"Maximum radius of lift": value})
        return self

    def with_Type_of_Lift(self, value: str = ""):
        options = ["Land to Land", "Land to Water", "Water to Land"]
        if value == "":
            value = random.choice(options)
        self.cranehirerequest.update({"Type of Lift": value})
        return self

    def with_Unit(self, value: str = ""):
        options = ["Tonnes", "Litres", "KG", "Boxes", "MT", "Pallets", "Units", "Lifts"]
        if value == "":
            value = random.choice(options)
        self.cranehirerequest.update({"Unit": value})
        return self

    def with_Lifting_Equipment(self, value: str = ""):
        options = ["Hook", "Brommer"]
        if value == "":
            value = random.choice(options)
        self.cranehirerequest.update({"Lifting Equipment": value})
        return self

    def with_Contact_Name(self, value: str = fake_values.generate_first_name()):
        if self.cranehirerequest.get("Are you providing a service to a customer") == "Yes":
            self.cranehirerequest.update({"Contact Name": value})
        return self

    def with_Contact_Number(self, value: str = fake_values.generate_phone_number()):
        if self.cranehirerequest.get("Are you providing a service to a customer") == "Yes":
            self.cranehirerequest.update({"Contact Number": value})
        return self

    def with_Company_Name(self, value: str = fake_values.generate_company()):
        if self.cranehirerequest.get("Are you providing a service to a customer") == "Yes":
            self.cranehirerequest.update({"Company Name": value})
        return self

    def with_Person_in_Charge(self, value: str = fake_values.generate_first_name()):
        self.cranehirerequest.update({"Person in Charge": value})
        return self

    def with_Address(self, value: str = fake_values.generate_address()):
        self.cranehirerequest.update({"Address": value})
        return self

    def with_Employer(self, value: str = fake_values.generate_company()):
        self.cranehirerequest.update({"Employer": value})
        return self

    def with_Postal_Code(self, value: str = fake_values.generate_integer(min_val=1000, max_val=9999)):
        self.cranehirerequest.update({"Postal Code": value})
        return self

    def with_Person_in_Charge_Phone(self, value: str = fake_values.generate_phone_number()):
        self.cranehirerequest.update({"Person in Charge Phone": value})
        return self

    def build(self):
        return self.cranehirerequest