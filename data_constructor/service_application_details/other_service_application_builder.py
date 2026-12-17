from services.utils.fake_value_generator import fake_values


class OtherServiceApplicationBuilder:
    def __init__(self):
        self.other_service_application = {
            # field values
            "Additional precautions to be taken by Port Control/Comments":"",
            "Estimated Start Time":"",
            "Estimated End Time":"",
            "Emergency 24/7 Phone":"",

        }

    def with_Estimated_Start_Time(self, value: str = ""):
        self.other_service_application.update({"Estimated Start Time": value})
        return self

    def with_Estimated_End_Time(self, value: str = ""):
        self.other_service_application.update({"Estimated End Time": value})
        return self

    def with_Additional_precautions_to_be_taken_by_Port_Control_Comments(self, value: str = fake_values.generate_random_text()):
        self.other_service_application.update({"Additional precautions to be taken by Port Control/Comments": value})
        return self

    def with_Emergency_24_7_Phone(self, value: str = fake_values.generate_phone_number()):
        self.other_service_application.update({"Emergency 24/7 Phone": value})
        return self

    def build(self):
        return self.other_service_application