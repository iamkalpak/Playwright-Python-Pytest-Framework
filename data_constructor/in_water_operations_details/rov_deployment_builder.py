from random import random
from services.utils.fake_value_generator import fake_values
import random

class ROVDeploymentBuilder:
    def __init__(self):
        self.rovdeploymentservice = {
            # field values
            "Name Of ROV Deployment Contractor":"",
            "Phone Number": "",
            "On-Site Supervisor": "",
            "Reason for ROV Deployment": "",
            "ROV Operation Start":"",
            "ROV Operation End":"",

        }

    def with_Name_Of_ROV_Deployment_Contractor(self, value: str = ""):
        options = ["Port of Tauranga Limited"]
        if value == "":
            value = random.choice(options)
        self.rovdeploymentservice.update({"Name Of ROV Deployment Contractor": value})
        return self

    def with_Phone_Number(self, value: str = fake_values.generate_phone_number()):
        self.rovdeploymentservice.update({"Phone Number": value})
        return self

    def with_On_Site_Supervisor(self, value: str = fake_values.generate_first_name()):
        self.rovdeploymentservice.update({"On-Site Supervisor": value})
        return self

    def with_Reason_for_ROV_Deployment(self, value: str = ""):
        options = ["Hull Cleaning", "Inspection - Other", "Inspection - Ship", "Sea Trial", "Water Sampling", "Other"]
        if value == "":
            value = random.choice(options)
        self.rovdeploymentservice.update({"Reason for ROV Deployment": value})
        return self

    def with_ROV_Operation_Start(self, date_time: str = ""):
        self.rovdeploymentservice.update({"ROV Operation Start": date_time})
        return self

    def with_ROV_Operation_End(self, date_time: str = ""):
        self.rovdeploymentservice.update({"ROV Operation End": date_time})
        return self

    def build(self):
        return self.rovdeploymentservice