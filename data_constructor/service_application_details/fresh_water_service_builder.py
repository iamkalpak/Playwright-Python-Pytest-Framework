from services.utils.fake_value_generator import fake_values


class FreshWaterServiceBuilder:
    def __init__(self):
        self.freshwaterservice = {
            # field values
            "Fresh Water Amount Requested":"",
            "Units Requested":"",
            "Start Operation Requested":"",
            "End Operation Requested":"",

        }

    def with_Fresh_Water_Amount_Requested(self, value: str = fake_values.generate_integer(min_val=3, max_val=8)):
        self.freshwaterservice.update({"Fresh Water Amount Requested": value})
        return self

    def with_Units_Requested(self, option: str = "Cubic Metres"):
        valid_options = ["Cubic Metres", "Tonnes"]
        if option in valid_options:
            self.freshwaterservice.update({"Units Requested": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Start_Operation_Requested(self, date_time: str = fake_values._generate_date_or_time(base_start_hours=1.1, base_end_hours=1.1)):
        self.freshwaterservice.update({"Start Operation Requested": date_time})
        return self

    def with_End_Operation_Requested(self, date_time: str = fake_values._generate_date_or_time(1.9, 1.9)):
        self.freshwaterservice.update({"End Operation Requested": date_time})
        return self

    def build(self):
        return self.freshwaterservice