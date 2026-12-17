from data_constructor.service_application_details.non_routine_towage_builder import (NonRoutineTowageServiceBuilder,)

class Non_Routine_Towage_Service_Strategy:
    def __init__(self):
        self.non_routine_towage_service_details = NonRoutineTowageServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Non-Routine Towage Service Details Type Not Implemented")

class Non_Routine_Towage_Service_ApplicationsPermit(Non_Routine_Towage_Service_Strategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.non_routine_towage_service_details
            .with_Estimated_Movement_Time()
            .with_Type_of_Towage_Operation()
            .with_Towage_From()
            .with_Towage_To()
            .with_Is_the_tow_manned()
            .with_Are_safe_boarding_arrangements_available_on_each_vessel_requiring_a_pilot()
            .with_Draft()
            .with_Overall_tow_length()
            .with_Brief_Description_of_towing_and_mooring_operation()
            .with_What_functioning_propulsion_steerage_does_the_tow_have()
            .with_Name()
            .with_Position()
            .with_Contact_Telephone_No()
            .with_Email()
            .with_Emergency_24_7_Phone()
            .build()
        )