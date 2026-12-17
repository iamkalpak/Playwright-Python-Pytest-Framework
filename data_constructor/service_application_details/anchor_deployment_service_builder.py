from services.utils.fake_value_generator import fake_values


class AnchorDeploymentServiceBuilder:
    def __init__(self):
        self.anchordeploymentservice = {
            # field values
            "From":"",
            "To":"",
            "Reason for the Request":"",
            "Emergency Person":"",
            "Emergency 24/7 Phone":"",

        }

    def with_From(self, value: str = ""):
        self.anchordeploymentservice.update({"From": value})
        return self

    def with_To(self, value: str = ""):
        self.anchordeploymentservice.update({"To": value})
        return self

    def with_Reason_for_Request(self, option: str = "Offshore Wind"):
        valid_options = ["Offshore Wind", "Anchor Replacement", "Routine Maintenance", "Other", "Clearing Fouled Anchor"]
        if option in valid_options:
            self.anchordeploymentservice.update({"Reason for the Request": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Emergency_Person(self, value: str = fake_values.generate_first_name()):
        self.anchordeploymentservice.update({"Emergency Person": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.anchordeploymentservice.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.anchordeploymentservice