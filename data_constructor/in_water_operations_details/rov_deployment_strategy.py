from data_constructor.in_water_operations_details.rov_deployment_builder import (ROVDeploymentBuilder,)

class ROVDeploymentStrategy:
    def __init__(self):
        self.rov_deployment_details = ROVDeploymentBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("ROV Deployment In Water Operation Details Type Not Implemented")

class ROVDeployment_InWaterOperation(ROVDeploymentStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.rov_deployment_details
            .with_Name_Of_ROV_Deployment_Contractor()
            .with_Phone_Number()
            .with_On_Site_Supervisor()
            .with_Reason_for_ROV_Deployment()
            .with_ROV_Operation_Start()
            .with_ROV_Operation_End()
            .build()
        )