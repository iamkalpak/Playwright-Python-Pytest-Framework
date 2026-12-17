import pytest
import allure
from pages.vessel_visit import Vessel_VisitPage
from data_constructor.data_factory import get_variant


pytestmark = [pytest.mark.smoke, pytest.mark.ui]


@pytest.fixture(autouse=True)
def set_allure_suite():
    allure.dynamic.parent_suite("Vessel Visit")
    allure.dynamic.suite("Change Requests Scenarios")
    allure.dynamic.label("layer", "e2e")


@allure.epic("POTL - Test Automation")
@allure.feature("Vessel Visit")
@allure.story("Change Requests")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Scenario 01 | Test 01 | Verify Functionality for Change Requests")
@allure.tag("ui", "smoke")
@pytest.mark.dependency(name="test_Change_Requests")
def test_Change_Requests(bot, runtime_data_store, pcs_agent, pmis_admin):
    with allure.step("PCS | Create Vessel Visit with Single Anchorage Stop"):
        vessel_visit_data = get_variant("AnchorageArrivalAndDeparture")
        change_requests_data = get_variant("ChangeRequests")
        data = {"Change Requests": change_requests_data}
        runtime_data_store.update(data)
        pcs_vv = Vessel_VisitPage(pcs_agent, runtime_data_store, bot)
        pcs_vv.navigating_vessel_visit_page()
        vv_creation_verification = pcs_vv.create_vessel_visit_from_data(
            pcs_agent, vessel_visit_data, "SEVEN SEAS VOYAGER"
        )
        bot.validate_equals(
            actual=vv_creation_verification,
            action="Create Vessel Visit",
            expected=True,
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")

    # POB Tab Change Requests
    with allure.step("PCS | Raise Change Request for Passenger on Board"):
        pcs_vv.navigating_vessel_visit_page()
        pcs_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pcs_vv.vessel_visit_pob_change_requests(
            pcs_agent, runtime_data_store_data["Change Requests"]["Stops"]["Passenger on Board"]
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")  # Added

    with allure.step("PMIS | Accept Change Request for Passenger on Board"):
        pmis_vv = Vessel_VisitPage(pmis_admin, runtime_data_store, bot)
        pmis_vv.navigating_vessel_visit_page()
        vv_vessel_search = pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        bot.validate_equals(actual=vv_vessel_search, action="Search Vessel Visit", expected=True)
        pmis_vv.admin_vessel_visit_pob_change_request_accept(
            pmis_admin, runtime_data_store_data["Change Requests"]["Stops"]["Passenger on Board"]
        )

    # General Tab Change Requests
    with allure.step("PCS | Raise Change Request for General Tab"):
        pcs_vv.navigating_vessel_visit_page()
        pcs_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pcs_vv.vessel_visit_general_change_requests(
            pcs_agent, runtime_data_store_data["Change Requests"]["General"]
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")

    with allure.step("PMIS | Accept Change Request for General Tab"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pmis_vv.admin_vessel_visit_general_change_request_accept(
            pmis_admin, runtime_data_store_data["Change Requests"]["General"]
        )
        pcs_vv.vessel_visit_data_storage()
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")  # Added

    # Cargo Tab Change Requests
    with allure.step("PCS | Raise Change Request for Cargo"):
        pcs_vv.navigating_vessel_visit_page()
        pcs_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pcs_vv.vessel_visit_cargo_change_requests(
            pcs_agent, runtime_data_store_data["Change Requests"]["Stops"]["Cargo"]
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")

    with allure.step("PMIS | Accept Change Request for Cargo"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pmis_vv.admin_vessel_visit_cargo_change_request_accept(
            pmis_admin, runtime_data_store_data["Change Requests"]["Stops"]["Cargo"]
        )

    # Anchorage Stops General Tab Change Requests
    with allure.step("PCS | Raise Change Request for Stops > General Tab for Anchorage Stop"):
        pcs_vv.navigating_vessel_visit_page()
        pcs_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pcs_vv.vessel_visit_anchorage_stops_general_change_requests(
            pcs_agent, runtime_data_store_data["Change Requests"]["Stops"]["Anchorage Stop"]
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")

    with allure.step("PMIS | Accept Change Request for Stops > General Tab for Anchorage Stop"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pmis_vv.admin_vessel_visit_anchorage_stops_general_change_requests(
            pmis_admin, runtime_data_store_data["Change Requests"]["Stops"]["Anchorage Stop"]
        )

    # Berth Stops General Tab Change Requests
    with allure.step("PCS | Raise Change Request for Stops > General Tab for Berth Stop"):
        pcs_vv.navigating_vessel_visit_page()
        pcs_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pcs_vv.vessel_visit_berth_stops_general_change_requests(
            pcs_agent, runtime_data_store_data["Change Requests"]["Stops"]["Berth Stop"]
        )
        runtime_data_store_data = runtime_data_store.read("test_Change_Requests")

    with allure.step("PMIS | Accept Change Request for Stops > General Tab for Berth Stop"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        pmis_vv.admin_vessel_visit_berth_stops_general_change_requests(
            pmis_admin, runtime_data_store_data["Change Requests"]["Stops"]["Berth Stop"]
        )