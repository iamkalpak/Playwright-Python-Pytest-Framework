from data_constructor.service_application_details.life_boat_launch_builder import (LifeBoatLaunchServiceBuilder,)

class LifeBoatLaunchServiceStrategy:
    def __init__(self):
        self.life_boat_launch_service_details = LifeBoatLaunchServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Life Boat Launch Service Details Type Not Implemented")

class LifeBoatLaunch_ApplicationsPermit(LifeBoatLaunchServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.life_boat_launch_service_details
            .with_From()
            .with_To()
            .with_Reason_for_Lifeboat_Launch()
            .with_Emergency_24_7_Phone()
            .build()
        )