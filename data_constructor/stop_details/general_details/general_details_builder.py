import random
from typing import Any, Optional
from services.utils.fake_value_generator import fake_values


class StopGeneralDetailsBuilder:
    def __init__(self):
        self.general = {
            "Marine Agency": "",

            "Port": "",
            "Terminal/Anchorage Area/Area": "",
            # "Berth/Anchorage": "",
            "Status": "",
            "Purpose": "",
            "ETA": "",
            "ETD": "",
            "Draught Forward": "",
            "Draught Mid": "",
            "Draught Aft": "",
            "Air Draught": "",
            "Actual Displacement": "",
            "Loaded Status": "",
            "Loaded Status.1": "",
            "Vessel Orientation": "",

            # Arrival
            "Pilot Requested": "",
            "Pilot Quantity": "",
            "Pilot Boarding": "",
            "Pilot Service Provider": "",

            "Tug Requested": "",
            "Tug Service Provider": "",
            "Tug Activity Type": "",
            "Tug Quantity": "",

            "PEC": "",
            "PEC Applicant": "",

            "Mooring Linesmens Ordered": "",
            "Mooring Number of Linesmen": "",
            "Mooring Service Provider": "",

            "Gangway Requested": "",
            "Gangway Quantity": "",

            # Departure
            "Pilot Requested.1": "",
            "Pilot Quantity.1": "",
            "Pilot Boarding.1": "",
            "Pilot Service Provider.1": "",

            "Tug Requested.1": "",
            "Tug Service Provider.1": "",
            "Tug Activity Type.1": "",
            "Tug Quantity.1": "",

            "PEC.1": "",
            "PEC Applicant.1": "",

            "Mooring Linesmens Ordered.1": "",
            "Mooring Number of Linesmen.1": "",
            "Mooring Service Provider.1": "",

            "Gangway Requested.1": "",
            "Gangway Quantity.1": "",

            "Windage": "",
            "Maximum Arrival Windage": "",
            "Maximum Departure Windage": "",

            "Remarks": "",
        }

    def _stop_time_window(self, stop_index: int) -> dict:
        """Generate ETAP/ETDB with a fixed 1-hour ETAP->ETDB gap.

        Stop 1 ETAP starts at now + 1 hour.
        For stop N: ETAP is now + N hours, ETDB is now + (N + 1) hours.
        """
        etap_delta = stop_index + 0.5
        etdb_delta = stop_index + 1.5

        return {
            "ETAP": fake_values.etap_generate_date_or_time(
                cur_delta_time=etap_delta,
                end_delta_time=etap_delta - 1,
            ),
            "ETDB": fake_values.etdb_generate_date_or_time(
                cur_delta_time=etdb_delta,
                end_delta_time=etdb_delta - 5,
            ),
        }

    def with_ETA(self, date_time: Optional[dict] = None):
        self.general.update({"ETA": date_time or fake_values._generate_date_or_time(1, 1)})
        return self

    def with_ETD(self, date_time: Optional[dict] = None):
        self.general.update({"ETD": date_time or fake_values._generate_date_or_time(2.5, 2.5)})
        return self

    def with_Terminal_Anchorage_Area(self, option: str = "Tauranga Port"):
        valid_options = ["Tauranga Anchorage", "Tauranga Port"]
        if option in valid_options:
            self.general.update({"Terminal/Anchorage Area/Area": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Purpose(self, option: str = "Crew Change"):
        self.general.update({"Purpose": option})
        return self

    # def with_Berth_Anchorage(self, option: str):
    #     valid_options = ["Berth 1", "Berth 2", "Berth 3", "Berth 4", "Berth 5", "Berth 5B", "Berth 6", "Berth 7", "Berth 8", "Berth 9", "Berth 10", "Berth 11", "Berth 16", "Berth 23", "Berth 24", "Berth 25"]
    #     if option in valid_options:
    #         self.general.update({"Berth/Anchorage": option})
    #     else:
    #         raise ValueError(f"'{option}' is not a valid option for this field")
    #     return self

    def with_Arrival_Draught_Forward(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Forward": value})
        return self

    def with_Arrival_Draught_Mid(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Mid": value})
        return self

    def with_Arrival_Draught_Aft(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Aft": value})
        return self

    def with_Arrival_Air_Draught(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Air Draught": value})
        return self

    def with_Arrival_Actual_Displacement(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Actual Displacement": value})
        return self

    def with_Vessel_Orientation(self, option: str = "TBC"):
        valid_options = ["PORT", "STBD", "STERN", "TBC"]
        if option in valid_options:
            self.general.update({"Vessel Orientation": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Arrival_Loaded_Status(self, option: str = "Loaded"):
        valid_options = ["Ballast", "Loaded", "Part Loaded", "Ballast (GasFree or Inerted)"]
        if option in valid_options:
            self.general.update({"Loaded Status": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Arrival_Pilot_Requested(self, value: str = '0'):
        self.general.update({"Pilot Requested": value})
        return self

    def with_Arrival_Pilot_Quantity(self, value: str = '0'):
        self.general.update({"Pilot Quantity": value})
        return self

    def with_Arrival_Tug_requested(self, value: str = '0'):
        self.general.update({"Tug Requested": value})
        return self

    def with_Arrival_Tug_Quantity(self, value: str = '0'):
        self.general.update({"Tug Quantity": value})
        return self

    def with_Arrival_Tug_Activity_Type(self, option: str = "Attend/Assit Ship"):
        valid_options = ["Boarding Pilot", "Escort", "Attend/Assit Ship", "Standby"]
        if option in valid_options:
            self.general.update({"Tug Activity Type": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Arrival_Tug_Service_Provider(self, option: str = "Port of Tauranga Limited"):
        valid_options = ["Port of Tauranga Limited"]
        if option in valid_options:
            self.general.update({"Tug Service Provider": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Arrival_Pec(self, value: str = '0'):
        self.general.update({"PEC": value})
        return self

    def with_Arrival_Mooring_Linesmens_Ordered(self, value: str = '0'):
        self.general.update({"Mooring Linesmens Ordered": value})
        return self

    def with_Arrival_Mooring_Linesmens_Quantity(self, value: str = '0'):
        self.general.update({"Mooring Number of Linesmen": value})
        return self

    def with_Arrival_Gangway_Requested(self, value: str = '0'):
        self.general.update({"Gangway Requested": value})
        return self

    def with_Departure_Draught_Forward(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Forward.1": value})
        return self

    def with_Departure_Draught_Mid(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Mid.1": value})
        return self

    def with_Departure_Draught_Aft(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Draught Aft.1": value})
        return self

    def with_Departure_Air_Draught(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Air Draught.1": value})
        return self

    def with_Departure_Actual_Displacement(self, value: str = fake_values.generate_float(min_val=3, max_val=8)):
        self.general.update({"Actual Displacement.1": value})
        return self

    def with_Departure_Loaded_Status(self, option: str = "Loaded"):
        valid_options = ["Ballast", "Loaded", "Part Loaded", "Ballast (GasFree or Inerted)"]
        if option in valid_options:
            self.general.update({"Loaded Status.1": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Departure_Pilot_Requested(self, value: str = '0'):
        self.general.update({"Pilot Requested.1": value})
        return self

    def with_Departure_Pilot_Quantity(self, value: str = '0'):
        self.general.update({"Pilot Quantity.1": value})
        return self

    def with_Departure_Tug_requested(self, value: str = '0'):
        self.general.update({"Tug Requested.1": value})
        return self

    def with_Departure_Tug_Quantity(self, value: str = '0'):
        self.general.update({"Tug Quantity.1": value})
        return self

    def with_Departure_Tug_Activity_Type(self, option: str = "Attend/Assit Ship"):
        valid_options = ["Boarding Pilot", "Escort", "Attend/Assit Ship", "Standby"]
        if option in valid_options:
            self.general.update({"Tug Activity Type.1": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Departure_Tug_Service_Provider(self, option: str = "Port of Tauranga Limited"):
        valid_options = ["Port of Tauranga Limited"]
        if option in valid_options:
            self.general.update({"Tug Service Provider.1": option})
        else:
            raise ValueError(f"'{option}' is not a valid option for this field")
        return self

    def with_Departure_Pec(self, value: str = '0'):
        self.general.update({"PEC.1": value})
        return self

    def with_Departure_Mooring_Linesmens_Ordered(self, value: str = '0'):
        self.general.update({"Mooring Linesmens Ordered.1": value})
        return self

    def with_Departure_Mooring_Linesmens_Quantity(self, value: str = '0'):
        self.general.update({"Mooring Number of Linesmen.1": value})
        return self

    def with_Departure_Gangway_Requested(self, value: str = '0'):
        self.general.update({"Gangway Requested.1": value})
        return self

    def with_Windage(self, value: str = '0'):
        self.general.update({"Windage": value})
        return self

    def with_Remarks(self, text: str = fake_values.generate_random_text()):
        self.general.update({"Remarks": text})
        return self

    def build(self):
        return self.general