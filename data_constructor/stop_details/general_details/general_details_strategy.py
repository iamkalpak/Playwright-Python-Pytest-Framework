from data_constructor.stop_details.general_details.general_details_builder import (StopGeneralDetailsBuilder,)
from services.utils.fake_value_generator import fake_values


class GeneralDetailsStrategy:
    def __init__(self):
        self.base_general_details = StopGeneralDetailsBuilder()

    def build(self, general_details: dict)-> dict:
        raise NotImplementedError("General Details Type Not Implemented")

class AnchorageArrivalAndDepartureStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Anchorage")
            .with_Purpose()
            .with_ETA(fake_values._generate_date_or_time(1,1))
            .with_ETD(fake_values._generate_date_or_time(1.5,1.5))
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class BerthArrivalAndDepartureStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Port")
            .with_Purpose("Crew Change")

            .with_ETA(fake_values._generate_date_or_time(1,1))
            .with_ETD(fake_values._generate_date_or_time(2,2))

            .with_Arrival_Draught_Forward()
            # .with_Arrival_Draught_Mid()
            .with_Arrival_Draught_Aft()
            .with_Vessel_Orientation("STBD")
            .with_Arrival_Pilot_Requested("1")
            .with_Arrival_Pilot_Quantity("1")
            .with_Arrival_Tug_requested("1")
            .with_Arrival_Tug_Quantity("2")
            # .with_Arrival_Tug_Service_Provider()
            .with_Arrival_Mooring_Linesmens_Ordered("1")
            .with_Arrival_Mooring_Linesmens_Quantity("4")

            .with_Departure_Draught_Forward()
            .with_Departure_Draught_Mid()
            .with_Departure_Draught_Aft()
            .with_Departure_Pilot_Requested("1")
            .with_Departure_Pilot_Quantity("1")
            .with_Departure_Tug_requested("1")
            .with_Departure_Tug_Quantity("2")
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class ArrivalAnchorageStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Anchorage")
            .with_Purpose()
            .with_ETA(fake_values._generate_date_or_time(1,1))
            .with_ETD(fake_values._generate_date_or_time(1.5,1.5))
            .with_Departure_Draught_Forward()
            .with_Departure_Draught_Mid()
            .with_Departure_Draught_Aft()
            .with_Departure_Pilot_Requested("1")
            .with_Departure_Pilot_Quantity("1")
            .with_Departure_Tug_requested("1")
            .with_Departure_Tug_Quantity("2")
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class AnchorageToBerthStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Port")
            .with_Purpose("Crew Change")

            .with_ETA(fake_values._generate_date_or_time(3,3))
            .with_ETD(fake_values._generate_date_or_time(4,4))

            .with_Arrival_Draught_Forward()
            .with_Arrival_Draught_Mid()
            .with_Arrival_Draught_Aft()
            .with_Vessel_Orientation("STBD")
            .with_Arrival_Pilot_Requested("1")
            .with_Arrival_Pilot_Quantity("1")
            .with_Arrival_Tug_requested("1")
            .with_Arrival_Tug_Quantity("2")
            .with_Arrival_Mooring_Linesmens_Ordered("1")
            .with_Arrival_Mooring_Linesmens_Quantity("4")

            .with_Departure_Draught_Forward()
            .with_Departure_Draught_Mid()
            .with_Departure_Draught_Aft()
            .with_Departure_Pilot_Requested("1")
            .with_Departure_Pilot_Quantity("1")
            .with_Departure_Tug_requested("1")
            .with_Departure_Tug_Quantity("2")
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class BerthToBerthStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Port")
            .with_Purpose("Crew Change")

            .with_ETA(fake_values._generate_date_or_time(5,5))
            .with_ETD(fake_values._generate_date_or_time(6,6))

            .with_Arrival_Draught_Forward()
            .with_Arrival_Draught_Mid()
            .with_Arrival_Draught_Aft()
            .with_Vessel_Orientation("STBD")
            .with_Arrival_Pilot_Requested("1")
            .with_Arrival_Pilot_Quantity("1")
            .with_Arrival_Tug_requested("1")
            .with_Arrival_Tug_Quantity("2")
            # .with_Arrival_Tug_Service_Provider()
            .with_Arrival_Mooring_Linesmens_Ordered("1")
            .with_Arrival_Mooring_Linesmens_Quantity("4")

            .with_Departure_Draught_Forward()
            .with_Departure_Draught_Mid()
            .with_Departure_Draught_Aft()
            .with_Departure_Pilot_Requested("1")
            .with_Departure_Pilot_Quantity("1")
            .with_Departure_Tug_requested("1")
            .with_Departure_Tug_Quantity("2")
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class DepartureAnchorageStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Anchorage")
            .with_Purpose()
            .with_ETA(fake_values._generate_date_or_time(7,7))
            .with_ETD(fake_values._generate_date_or_time(7.34,7.34))
            # .with_Departure_Tug_Service_Provider()
            .with_Remarks()
            .build()
        )

class ChangeRequestAnchorageStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Purpose("Awaiting Berth")
            .with_ETA(fake_values._generate_date_or_time(1.4,1.4))
            .with_ETD(fake_values._generate_date_or_time(1.75,1.75))
            .with_Arrival_Draught_Forward(fake_values.generate_float(min_val=1, max_val=2))
            .with_Arrival_Draught_Mid(fake_values.generate_float(min_val=1, max_val=2))
            .with_Arrival_Draught_Aft(fake_values.generate_float(min_val=1, max_val=2))
            .with_Arrival_Air_Draught(fake_values.generate_float(min_val=1, max_val=2))
            .with_Arrival_Actual_Displacement()
            .with_Arrival_Loaded_Status()
            .with_Departure_Draught_Forward(fake_values.generate_float(min_val=1, max_val=2))
            .with_Departure_Draught_Mid(fake_values.generate_float(min_val=1, max_val=2))
            .with_Departure_Draught_Aft(fake_values.generate_float(min_val=1, max_val=2))
            .with_Departure_Air_Draught(fake_values.generate_float(min_val=1, max_val=2))
            .with_Departure_Actual_Displacement()
            .with_Departure_Loaded_Status()
            .build()
        )

class ChangeRequestBerthStop_General(GeneralDetailsStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, general_details: dict)-> dict:
        return (
            self.base_general_details
            .with_Terminal_Anchorage_Area("Tauranga Port")
            .with_Purpose("Cargo Operations")
            .with_ETA(fake_values._generate_date_or_time(1.5,1.5))
            .with_ETD(fake_values._generate_date_or_time(2,2))
            .with_Arrival_Draught_Forward()
            .with_Arrival_Draught_Aft()
            .with_Vessel_Orientation("STBD")
            .with_Departure_Draught_Forward()
            .with_Departure_Draught_Aft()
            .build()
        )