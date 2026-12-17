from __future__ import annotations
from typing import Dict, Any, Optional, Iterable, Type

# ─────────────────────────────────────────────────────────────
# 1) IMPORT BUILDERS + STRATEGIES HERE
#    Add new sections / strategies in this block only.
# ─────────────────────────────────────────────────────────────
from data_constructor.general_details.general_details_builder import GeneralDetailsBuilder
from data_constructor.general_details.general_details_strategy import (
    InitialVesselVisit_General,
    Change_Request_General,
    # 👇 add new General strategies here
)
from data_constructor.stop_details.general_details.general_details_builder import StopGeneralDetailsBuilder
from data_constructor.stop_details.general_details.general_details_strategy import (
    AnchorageArrivalAndDepartureStop_General,
    BerthArrivalAndDepartureStop_General,
    ArrivalAnchorageStop_General,
    AnchorageToBerthStop_General,
    BerthToBerthStop_General,
    DepartureAnchorageStop_General,
    ChangeRequestAnchorageStop_General,
    ChangeRequestBerthStop_General
)
from data_constructor.stop_details.cargo_details.cargo_details_builder import StopCargoDetailsBuilder
from data_constructor.stop_details.cargo_details.cargo_details_strategy import (
    ChangeRequest_Cargo,
)
from data_constructor.stop_details.pob_details.pob_details_builder import StopPOBDetailsBuilder
from data_constructor.stop_details.pob_details.pob_details_strategy import (
    ChangeRequest_POB,
)
from data_constructor.service_application_details.fresh_water_service_builder import FreshWaterServiceBuilder
from data_constructor.service_application_details.fresh_water_service_strategy import (
    FreshWaterRequest_ApplicationsPermit,
)
from data_constructor.service_application_details.anchor_deployment_service_builder import AnchorDeploymentServiceBuilder
from data_constructor.service_application_details.anchor_deployment_service_strategy import (
    AnchorDeploymentRequest_ApplicationsPermit
)
from data_constructor.service_application_details.gangway_service_application_builder import GangwayServiceBuilder
from data_constructor.service_application_details.gangway_service_application_strategy import (
    Gangway_ApplicationsPermit,
)
from data_constructor.service_application_details.overboard_maintenance_service_builder import OverboardMaintenanceServiceBuilder
from data_constructor.service_application_details.overboard_maintenance_service_strategy import (
    OverboardMaintenance_ApplicationsPermit,
)
from data_constructor.service_application_details.other_service_application_builder import OtherServiceApplicationBuilder
from data_constructor.service_application_details.other_service_application_strategy import (
    OtherServiceApplicationsPermit,
)
from data_constructor.service_application_details.waste_removal_service_builder import WasteRemovalServiceApplicationBuilder
from data_constructor.service_application_details.waste_removal_service_strategy import (
    WasteRemovalServiceApplicationsPermit,
)
from data_constructor.service_application_details.airbridge_service_application_builder import AirbridgeServiceBuilder
from data_constructor.service_application_details.airbridge_service_application_strategy import (
    Airbridge_ApplicationsPermit,
)
from data_constructor.service_application_details.bulk_liquid_transfer_service_builder import BulkLiquidTransferServiceBuilder
from data_constructor.service_application_details.bulk_liquid_transfer_service_strategy import (
    BulkLiquidTransfer_ApplicationsPermit,
)
from data_constructor.service_application_details.life_boat_launch_builder import LifeBoatLaunchServiceBuilder
from data_constructor.service_application_details.life_boat_launch_strategy import (
    LifeBoatLaunch_ApplicationsPermit,
)
from data_constructor.service_application_details.special_cargo_request_builder import Special_Cargo_Request_Builder
from data_constructor.service_application_details.special_cargo_request_strategy import (
    Special_Cargo_Request_ApplicationsPermit,
)
from data_constructor.service_application_details.mobile_crane_request_builder import Mobile_Crane_Request_Builder
from data_constructor.service_application_details.mobile_crane_request_strategy import (
    Mobile_Crane_Request_ApplicationsPermit,
)
from data_constructor.service_application_details.crane_hire_request_builder import Crane_Hire_Request_Builder
from data_constructor.service_application_details.crane_hire_request_strategy import (
    Crane_Hire_Request_ApplicationsPermit
)
from data_constructor.service_application_details.engine_immobilization_service_builder import EngineImmobilizationServiceBuilder
from data_constructor.service_application_details.engine_immobilization_service_strategy import (
    Engine_Immobilization_Service_ApplicationsPermit,
)
from data_constructor.service_application_details.hot_works_authorization_builder import HotWorksAuthorizationServiceBuilder
from data_constructor.service_application_details.hot_works_authorization_strategy import (
    Hot_Works_Authorization_Service_ApplicationsPermit,
)
from data_constructor.service_application_details.non_routine_towage_builder import NonRoutineTowageServiceBuilder
from data_constructor.service_application_details.non_routine_towage_strategy import (
    Non_Routine_Towage_Service_ApplicationsPermit,
)
from data_constructor.in_water_operations_details.rov_deployment_builder import (ROVDeploymentBuilder,)
from data_constructor.in_water_operations_details.rov_deployment_strategy import (
    ROVDeployment_InWaterOperation,
)
from data_constructor.demo_apps.contact_enquiry_builder import ContactEnquiryBuilder
from data_constructor.demo_apps.contact_enquiry_strategy import DemoBnb_Agent_ContactEnquiry_Create
from data_constructor.demo_apps.booking_builder import BookingBuilder
from data_constructor.demo_apps.booking_strategy import (
    DemoBooker_Api_Booking_Create,
    DemoBooker_Api_Booking_Update,
)


# ─────────────────────────────────────────────────────────────
# 2) SECTION CONFIG  →  which Builder belongs to which section
# ─────────────────────────────────────────────────────────────
SECTION_BUILDERS: Dict[str, Type] = {
    "General": GeneralDetailsBuilder,
    "Stop":  StopGeneralDetailsBuilder,
    "Cargo Stop": StopCargoDetailsBuilder,
    "POB Stop": StopPOBDetailsBuilder,
    "Fresh Water Service Application": FreshWaterServiceBuilder,
    "Anchor Deployment Service Application": AnchorDeploymentServiceBuilder,
    "Gangway Service Application": GangwayServiceBuilder,
    "Overboard Maintenance Service Application": OverboardMaintenanceServiceBuilder,
    "Other Service Application": OtherServiceApplicationBuilder,
    "Waste Removal Service Application": WasteRemovalServiceApplicationBuilder,
    "Airbridge Service Application": AirbridgeServiceBuilder,
    "Bulk Liquid Transfer Service Application": BulkLiquidTransferServiceBuilder,
    "Life Boat Launch Service Application": LifeBoatLaunchServiceBuilder,
    "Special Cargo Request Service Application": Special_Cargo_Request_Builder,
    "Mobile Crane Request Service Application": Mobile_Crane_Request_Builder,
    "Crane Hire Request Service Application": Crane_Hire_Request_Builder,
    "Engine Immobilization Service Application": EngineImmobilizationServiceBuilder,
    "Hot Works Authorization Service Application": HotWorksAuthorizationServiceBuilder,
    "Non-Routine Towage Service Application": Non_Routine_Towage_Service_ApplicationsPermit,
    "ROV Deployment In Water Operation": ROVDeployment_InWaterOperation,
    "Demo Contact Enquiry": ContactEnquiryBuilder,
    "Demo Booking": BookingBuilder,
}


# ─────────────────────────────────────────────────────────────
# 3) VARIANT REGISTRY  →  scenario name → which strategies to use
#    A "variant" can bundle multiple sections together.
# ─────────────────────────────────────────────────────────────
VARIANTS: Dict[str, Dict[str, Any]] = {
    "InitialVesselVisit": {
        "General": InitialVesselVisit_General,
        "Stop":  BerthArrivalAndDepartureStop_General,
    },
    "AnchorageArrivalAndDeparture": {
        "General": InitialVesselVisit_General,
        "Stop": AnchorageArrivalAndDepartureStop_General,
    },
    "MultiStopsWithAnchorageBerth": {
        "General": InitialVesselVisit_General,
        "Stops": {
            "Stop 1": ArrivalAnchorageStop_General,
            "Stop 2": AnchorageToBerthStop_General,
        }
    },
    "MultiStopsWithAnchorageBerthBerthAnchorage": {
        "General": InitialVesselVisit_General,
        "Stops": {
            "Stop 1": ArrivalAnchorageStop_General,
            "Stop 2": AnchorageToBerthStop_General,
            "Stop 3": BerthToBerthStop_General,
            "Stop 4": DepartureAnchorageStop_General,

        }
    },
    "ChangeRequests": {
        "General": Change_Request_General,
        "Stops":{
            "Anchorage Stop": ChangeRequestAnchorageStop_General,
            "Berth Stop": ChangeRequestBerthStop_General,
            "Cargo":ChangeRequest_Cargo,
            "Passenger on Board":ChangeRequest_POB,
        }
    },
    "FreshWaterServiceRequest": {
        "Fresh Water Service Application": FreshWaterRequest_ApplicationsPermit
    },
    "AnchorDeploymentServiceRequest": {
        "Anchor Deployment Service Application": AnchorDeploymentRequest_ApplicationsPermit
    },
    "GangwayServiceRequest": {
        "Gangway Service Application": Gangway_ApplicationsPermit
    },
    "OverboardMaintenanceServiceRequest": {
        "Overboard Maintenance Service Application": OverboardMaintenance_ApplicationsPermit
    },
    "OtherServiceRequest": {
        "Other Service Application": OtherServiceApplicationsPermit
    },
    "WasteRemovalServiceRequest": {
        "Waste Removal Service Application": WasteRemovalServiceApplicationsPermit
    },
    "AirbridgeServiceRequest": {
        "Airbridge Service Application": Airbridge_ApplicationsPermit
    },
    "BulkLiquidTransferServiceRequest": {
        "Bulk Liquid Transfer Service Application": BulkLiquidTransfer_ApplicationsPermit
    },
    "LifeBoatLaunchServiceRequest": {
        "Life Boat Launch Service Application": LifeBoatLaunch_ApplicationsPermit
    },
    "SpecialCargoRequestServiceRequest": {
        "Special Cargo Request Service Application": Special_Cargo_Request_ApplicationsPermit
    },
    "MobileCraneRequestServiceRequest": {
        "Mobile Crane Request Service Application": Mobile_Crane_Request_ApplicationsPermit
    },
    "CraneHireRequestServiceRequest": {
        "Crane Hire Request Service Application": Crane_Hire_Request_ApplicationsPermit
    },
    "EngineImmobilizationServiceRequest": {
        "Engine Immobilization Service Application": Engine_Immobilization_Service_ApplicationsPermit
    },
    "HotWorksAuthorizationServiceRequest": {
        "Hot Works Authorization Service Application": Hot_Works_Authorization_Service_ApplicationsPermit
    },
    "NonRoutineTowageServiceRequest": {
        "Non-Routine Towage Service Application": Non_Routine_Towage_Service_ApplicationsPermit
    },
    "ROVDeploymentInWaterOperation": {
        "ROV Deployment In Water Operation": ROVDeployment_InWaterOperation
    },
    # Public demo apps (test/test_000_Framework_Demo)
    "DemoContactEnquiry": {
        "Demo Contact Enquiry": DemoBnb_Agent_ContactEnquiry_Create,
    },
    "DemoBookingCreate": {
        "Demo Booking": DemoBooker_Api_Booking_Create,
    },
    "DemoBookingUpdate": {
        "Demo Booking": DemoBooker_Api_Booking_Update,
    },
    # 👇 add new scenarios here
}


# ─────────────────────────────────────────────────────────────
# 4) ENGINE — you don't touch this when adding strategies
# ─────────────────────────────────────────────────────────────
def _build_single_stop(StrategyCls: Type, overrides: Optional[dict]) -> Dict[str, Any]:
    """Build one stop using StopGeneralDetailsBuilder."""
    BuilderCls = SECTION_BUILDERS.get("Stop")
    payload = StrategyCls().build(BuilderCls())
    if not isinstance(payload, dict):
        raise TypeError(f"{StrategyCls.__name__}.build() must return a dict")
    if overrides:
        payload.update(overrides)
    return {k: v for k, v in payload.items() if v not in (None, "", [], {})}


def _build_section(section: str, StrategyCls: Type,
                   overrides: Optional[dict]) -> Dict[str, Any]:
    BuilderCls = SECTION_BUILDERS.get(section)
    if BuilderCls is None:
        raise KeyError(f"No builder registered for section '{section}'. "
                       f"Add it to SECTION_BUILDERS.")

    payload = StrategyCls().build(BuilderCls())
    if not isinstance(payload, dict):
        raise TypeError(f"{StrategyCls.__name__}.build() must return a dict")

    if overrides:
        payload.update(overrides)

    # remove empty values
    return {k: v for k, v in payload.items() if v not in (None, "", [], {})}


def get_variant(
    variant_name: str,
    *,
    only: Optional[Iterable[str]] = None,
    overrides: Optional[Dict[str, dict]] = None,
) -> Dict[str, Any]:
    """
    Build a full data bundle for a scenario.

    Args:
        variant_name : key from VARIANTS, e.g. "InitialVesselVisit"
        only         : optional list of section names to include
        overrides    : per-section field overrides
                       e.g. {"General": {"ETAP": "16/06/1988"}}
                       For multi-stop overrides use stop labels as keys:
                       e.g. {"Stops": {"Stop 0": {"ETA": "..."}, "Stop 1": {...}}}

    Returns:
        {"General": {...}, "Stop": {...}}  or
        {"General": {...}, "Stops": [{"Stop 0": {...}}, {"Stop 1": {...}}, ...]}
    """
    if variant_name not in VARIANTS:
        raise KeyError(f"Unknown variant '{variant_name}'. "
                       f"Known: {list(VARIANTS)}")

    sections = VARIANTS[variant_name]
    if only is not None:
        only_set = set(only)
        sections = {s: cls for s, cls in sections.items() if s in only_set}

    overrides = overrides or {}
    result: Dict[str, Any] = {}

    for section, value in sections.items():
        if section == "Stops" and isinstance(value, dict):
            # value is {"Stop 0": StrategyCls, "Stop 1": StrategyCls, ...}
            stops_overrides = overrides.get("Stops", {})
            result["Stops"] = {
                stop_label: _build_single_stop(StrategyCls, stops_overrides.get(stop_label))
                for stop_label, StrategyCls in value.items()
            }
        else:
            result[section] = _build_section(section, value, overrides.get(section))

    return result