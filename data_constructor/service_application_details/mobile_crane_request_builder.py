from random import random
from services.utils.fake_value_generator import fake_values
import random


class Mobile_Crane_Request_Builder:
    def __init__(self):
        self.mobilecranerequest = {
            # field values
            "Name of Customer":"",
            "Customer Address":"",
            "Customer Post Code":"",
            "Customer Telephone":"",
            "Name of Applicant":"",
            "Applicant Address":"",
            "Applicant Post Code":"",
            "Applicant Telephone":"",
            "Details of Items being lifted":"",
            "Weight of Items being lifted":"",
            "Unit":"",
            "Number of Lifts":"",
            "Type of Lift":"",
            "Maximum radius of lift":"",
            "Requested Start Time":"",
            "Requested End Time":"",
            "Person in Charge":"",
            "Address":"",
            "Employer":"",
            "Postal Code":"",
            "Person in Charge Phone":"",

        }

    def with_Name_of_Customer(self, value: str = fake_values.generate_first_name()):
        self.mobilecranerequest.update({"Name of Customer": value})
        return self

    def with_Customer_Address(self, value: str = fake_values.generate_address()):
        self.mobilecranerequest.update({"Customer Address": value})
        return self

    def with_Customer_Post_Code(self, value: str = fake_values.generate_integer(min_val=1000, max_val=9999)):
        self.mobilecranerequest.update({"Customer Post Code": value})
        return self

    def with_Customer_Telephone(self, value: str = fake_values.generate_phone_number()):
        self.mobilecranerequest.update({"Customer Telephone": value})
        return self

    def with_Name_of_Applicant(self, value: str = fake_values.generate_first_name()):
        self.mobilecranerequest.update({"Name of Applicant": value})
        return self

    def with_Applicant_Address(self, value: str = fake_values.generate_address()):
        self.mobilecranerequest.update({"Applicant Address": value})
        return self

    def with_Applicant_Post_Code(self, value: str = fake_values.generate_integer(min_val=1000, max_val=9999)):
        self.mobilecranerequest.update({"Applicant Post Code": value})
        return self

    def with_Applicant_Telephone(self, value: str = fake_values.generate_phone_number()):
        self.mobilecranerequest.update({"Applicant Telephone": value})
        return self

    def with_Details_of_Items_being_lifted(self, value: str = fake_values.generate_random_text(chars=5)):
        self.mobilecranerequest.update({"Details of Items being lifted": value})
        return self

    def with_Weight_of_Items_being_lifted(self, value: str = fake_values.generate_integer(min_val=5, max_val=20)):
        self.mobilecranerequest.update({"Weight of Items being lifted": value})
        return self

    def with_Number_of_Lifts(self, value: str = fake_values.generate_integer(min_val=1, max_val=5)):
        self.mobilecranerequest.update({"Number of Lifts": value})
        return self

    def with_Maximum_radius_of_lift(self, value: str = fake_values.generate_integer(min_val=5, max_val=10)):
        self.mobilecranerequest.update({"Maximum radius of lift": value})
        return self

    def with_Type_of_Lift(self, value: str = ""):
        options = ["Land to Land", "Land to Water", "Water to Land"]
        if value == "":
            value = random.choice(options)
        self.mobilecranerequest.update({"Type of Lift": value})
        return self

    def with_Unit(self, value: str = ""):
        options = ["Tonnes", "Litres", "KG", "Boxes", "MT", "Pallets", "Units", "Lifts"]
        if value == "":
            value = random.choice(options)
        self.mobilecranerequest.update({"Unit": value})
        return self

    def with_Requested_Start_Time(self, value: str = ""):
        self.mobilecranerequest.update({"Requested Start Time": value})
        return self

    def with_Requested_End_Time(self, value: str = ""):
        self.mobilecranerequest.update({"Requested End Time": value})
        return self

    def with_Person_in_Charge(self, value: str = fake_values.generate_first_name()):
        self.mobilecranerequest.update({"Person in Charge": value})
        return self

    def with_Address(self, value: str = fake_values.generate_address()):
        self.mobilecranerequest.update({"Address": value})
        return self

    def with_Employer(self, value: str = fake_values.generate_company()):
        self.mobilecranerequest.update({"Employer": value})
        return self

    def with_Postal_Code(self, value: str = fake_values.generate_integer(min_val=1000, max_val=9999)):
        self.mobilecranerequest.update({"Postal Code": value})
        return self

    def with_Person_in_Charge_Phone(self, value: str = fake_values.generate_phone_number()):
        self.mobilecranerequest.update({"Person in Charge Phone": value})
        return self

    def build(self):
        return self.mobilecranerequest