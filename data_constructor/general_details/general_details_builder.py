from services.utils.fake_value_generator import fake_values


class GeneralDetailsBuilder:
    def __init__(self):
        self.general = {
            # field values
            "Booking Reference":"",
            "Status":"",
            "Carrier Service":"",

            "ETAP": "",
            "AM":"",
            "PM": "",

            "ETDB": "",
            "AM.1": "",
            "PM.1": "",

            "Arrival Direction":"",
            "Departure Direction": "",

            "Vessel Name":"",

            "Last Port of Call": "",
            "Not on the List":"",

            "Next Port of Call": "",
            "Not on the List.1": "",

            "Marine Agency": "",
            "Charterer": "",
            "Organization": "",
            "Remarks": "",
        }

    def with_Vessel_Name(self, option=None):
        self.general.update({"Vessel Name": option})
        return self

    def with_ETAP(self, date_time: str = fake_values._generate_date_or_time(0,0,0,0)):
        self.general.update({"ETAP": date_time})
        return self

    def with_ETDB(self, date_time: str = fake_values._generate_date_or_time(6,6,0,0)):
        self.general.update({"ETDB": date_time})
        return self

    def with_Remarks(self, text: str = fake_values.generate_random_text()):
        self.general.update({"Remarks": text})
        return self

    def build(self):
        return self.general