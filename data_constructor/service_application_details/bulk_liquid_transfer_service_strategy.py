from data_constructor.service_application_details.bulk_liquid_transfer_service_builder import (BulkLiquidTransferServiceBuilder,)

class BulkLiquidTransferServiceStrategy:
    def __init__(self):
        self.bulk_liquid_transfer_service_details = BulkLiquidTransferServiceBuilder()

    def build(self, applications_permits_details: dict)-> dict:
        raise NotImplementedError("Bulk Liquid Transfer Service Details Type Not Implemented")

class BulkLiquidTransfer_ApplicationsPermit(BulkLiquidTransferServiceStrategy):
    #Product_Name_SOurce_Section_Event_Scenario <- naming convention for strategy classes
    def build(self, applications_permits_details: dict)-> dict:
        return (
            self.bulk_liquid_transfer_service_details
            .with_Vessels_Maximum_Receiving()
            .with_Delivery_Method()
            .with_Spacer_Barge()
            .with_Unit()
            .with_Amount()
            .with_Person_in_Charge()
            .with_Person_in_Charge_Phone()
            .build()
        )