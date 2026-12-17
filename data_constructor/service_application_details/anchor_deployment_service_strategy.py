from data_constructor.service_application_details.anchor_deployment_service_builder import (AnchorDeploymentServiceBuilder,)
from services.utils.fake_value_generator import fake_values

class AnchorDeploymentServiceStrategy:
    def __init__(self):
        self.anchor_deployment_service_details = AnchorDeploymentServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Anchor Deployment Details Type Not Implemented")

class AnchorDeploymentRequest_ApplicationsPermit(AnchorDeploymentServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.anchor_deployment_service_details
            .with_From()
            .with_To()
            .with_Reason_for_Request()
            .with_Emergency_Person()
            .with_Emergency_24_7_Phone()
            .build()
        )