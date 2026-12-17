import pytest
import allure
from pages.vessel_visit import Vessel_VisitPage
from pages.ahm_planner_page import AHMPlannerPage, BERTH, ANCHORAGE
from data_constructor.data_factory import get_variant
from services.utils.common_utils import get_stops_info

pytestmark = [pytest.mark.smoke, pytest.mark.ui]


@pytest.fixture(autouse=True)
def set_allure_suite():
    allure.dynamic.parent_suite("Vessel Visit")
    allure.dynamic.suite("Vessel Visit Creation and Completion Scenarios")
    allure.dynamic.label("layer", "e2e")


@allure.epic("POTL - Test Automation")
@allure.feature("Vessel Visit")
@allure.story("Create Vessel Visit")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Scenario 01 | Test 01 | Verify Functionality for Single Anchorage Stop")
@allure.tag("ui", "smoke")
@pytest.mark.dependency(name="test_Single_Anchorage_Stop")
def test_Single_Anchorage_Stop(bot, runtime_data_store, pcs_agent, pmis_admin):
    # PCS Vessel Visit Creation
    with allure.step("PCS | Create Vessel Visit with Single Anchorage Stop"):
        pcs_vv = Vessel_VisitPage(pcs_agent, runtime_data_store, bot)
        pcs_vv.navigating_vessel_visit_page()
        vessel_visit_data = get_variant("AnchorageArrivalAndDeparture")
        vv_creation_verification = pcs_vv.create_vessel_visit_from_data(pcs_agent, vessel_visit_data)
        bot.validate_equals(actual=vv_creation_verification, action="Create Vessel Visit", expected=True)

    # PMIS Vessel Visit Completion
    with allure.step("PMIS | Search and Approve the Vessel Visit"):
        pmis_vv = Vessel_VisitPage(pmis_admin, runtime_data_store, bot)
        runtime_data_store_data = runtime_data_store.read("test_Single_Anchorage_Stop")
        pmis_vv.search_and_approve_vessel_visit(runtime_data_store_data["Vessel Visit Details"])

    with allure.step("PMIS | AHM Planner | Verify Sea > Anchorage > Sea"):
        pmis_ahm = AHMPlannerPage(pmis_admin, runtime_data_store, bot)
        pmis_ahm.verify_route_movements(runtime_data_store_data, vessel_visit_data, route=[ANCHORAGE])

    with allure.step("PMIS | Complete the Vessel Visit"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        # pmis_vv.vessel_visit_completion(pmis_admin, "test_Single_Anchorage_Stop")
        vessel_visit_data = runtime_data_store.read("test_Single_Anchorage_Stop")
        stops_count = get_stops_info(vessel_visit_data) or ["Stop"]
        for stop_number in range(len(stops_count)):
            with allure.step(f"PMIS | Complete the Stop {stop_number + 1}"):
                pmis_vv.navigating_stops_arrival(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("arrival")
                pmis_vv.complete_pilot_order(pmis_admin, "arrival", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
                pmis_vv.navigating_stops_departure(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("departure")
                pmis_vv.complete_pilot_order(pmis_admin, "departure", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
        vv_verification = pmis_vv.vessel_visit_completion_verification(runtime_data_store_data["Vessel Visit Details"])
        bot.validate_equals(actual=vv_verification, action="Completed Vessel Visit", expected=True)


@allure.epic("POTL - Test Automation")
@allure.feature("Vessel Visit")
@allure.story("Create Vessel Visit")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Scenario 01 | Test 02 | Verify Functionality for Single Berth Stop")
@allure.tag("ui", "smoke")
@pytest.mark.dependency(name="test_Single_Berth_Stop")
def test_Single_Berth_Stop(bot, runtime_data_store, pcs_agent, pmis_admin):
    with allure.step("PCS | Create Vessel Visit with Single Berth Stop"):
        pcs_vv = Vessel_VisitPage(pcs_agent, runtime_data_store, bot)
        pcs_vv.navigating_vessel_visit_page()
        vessel_visit_data = get_variant("InitialVesselVisit")
        vv_creation_verification = pcs_vv.create_vessel_visit_from_data(pcs_agent, vessel_visit_data)
        bot.validate_equals(actual=vv_creation_verification, action="Create Vessel Visit", expected=True)

    # PMIS Vessel Visit Completion
    with allure.step("PMIS | Search and Approve the Vessel Visit"):
        pmis_vv = Vessel_VisitPage(pmis_admin, runtime_data_store, bot)
        runtime_data_store_data = runtime_data_store.read("test_Single_Berth_Stop")
        pmis_vv.search_and_approve_vessel_visit(runtime_data_store_data["Vessel Visit Details"])

    with allure.step("PMIS | AHM Planner | Verify Sea > Berth > Sea"):
        pmis_ahm = AHMPlannerPage(pmis_admin, runtime_data_store, bot)
        pmis_ahm.verify_route_movements(runtime_data_store_data, vessel_visit_data, route=[BERTH])

    with allure.step("PMIS | Complete the Vessel Visit"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        # pmis_vv.vessel_visit_completion(pmis_admin, "test_Single_Berth_Stop")
        vessel_visit_data = runtime_data_store.read("test_Single_Berth_Stop")
        stops_count = get_stops_info(vessel_visit_data) or ["Stop"]
        for stop_number in range(len(stops_count)):
            with allure.step(f"PMIS | Complete the Stop {stop_number + 1}"):
                pmis_vv.navigating_stops_arrival(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("arrival")
                pmis_vv.complete_pilot_order(pmis_admin, "arrival", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
                pmis_vv.navigating_stops_departure(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("departure")
                pmis_vv.complete_pilot_order(pmis_admin, "departure", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
        vv_verification = pmis_vv.vessel_visit_completion_verification(runtime_data_store_data["Vessel Visit Details"])
        bot.validate_equals(actual=vv_verification, action="Completed Vessel Visit", expected=True)


@allure.epic("POTL - Test Automation")
@allure.feature("Vessel Visit")
@allure.story("Create Vessel Visit")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Scenario 01 | Test 03 | Verify Functionality for Two Stops Anchorage > Berth")
@allure.tag("ui", "smoke")
@pytest.mark.dependency(name="test_Two_Stops_Anchorage_Berth")
def test_Two_Stops_Anchorage_Berth(bot, runtime_data_store, pcs_agent, pmis_admin):
    with allure.step("PCS | Create Vessel Visit with Two Stops Anchorage > Berth"):
        pcs_vv = Vessel_VisitPage(pcs_agent, runtime_data_store, bot)
        pcs_vv.navigating_vessel_visit_page()
        vessel_visit_data = get_variant("MultiStopsWithAnchorageBerth")
        vv_creation_verification = pcs_vv.create_vessel_visit_from_data(pcs_agent, vessel_visit_data)
        bot.validate_equals(actual=vv_creation_verification, action="Create Vessel Visit", expected=True)

    # PMIS Vessel Visit Completion
    with allure.step("PMIS | Search and Approve the Vessel Visit"):
        pmis_vv = Vessel_VisitPage(pmis_admin, runtime_data_store, bot)
        runtime_data_store_data = runtime_data_store.read("test_Two_Stops_Anchorage_Berth")
        pmis_vv.search_and_approve_vessel_visit(runtime_data_store_data["Vessel Visit Details"])

    with allure.step("PMIS | AHM Planner | Verify Sea > Anchorage > Berth > Sea"):
        pmis_ahm = AHMPlannerPage(pmis_admin, runtime_data_store, bot)
        pmis_ahm.verify_route_movements(runtime_data_store_data, vessel_visit_data, route=[ANCHORAGE, BERTH])

    with allure.step("PMIS | Complete the Vessel Visit"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        # pmis_vv.vessel_visit_completion(pmis_admin, "test_Two_Stops_Anchorage_Berth")
        vessel_visit_data = runtime_data_store.read("test_Two_Stops_Anchorage_Berth")
        stops_count = get_stops_info(vessel_visit_data) or ["Stop"]
        for stop_number in range(len(stops_count)):
            with allure.step(f"PMIS | Complete the Stop {stop_number + 1}"):
                pmis_vv.navigating_stops_arrival(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("arrival")
                pmis_vv.complete_pilot_order(pmis_admin, "arrival", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
                pmis_vv.navigating_stops_departure(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("departure")
                pmis_vv.complete_pilot_order(pmis_admin, "departure", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
        vv_verification = pmis_vv.vessel_visit_completion_verification(runtime_data_store_data["Vessel Visit Details"])
        bot.validate_equals(actual=vv_verification, action="Completed Vessel Visit", expected=True)


@allure.epic("POTL - Test Automation")
@allure.feature("Vessel Visit")
@allure.story("Create Vessel Visit")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Scenario 01 | Test 04 | Verify Functionality for Multiple Stops Anchorage > Berth > Berth > Anchorage")
@allure.tag("ui", "smoke")
@pytest.mark.dependency(name="test_MultiStopsWithAnchorageBerthBerthAnchorage")
def test_MultiStopsWithAnchorageBerthBerthAnchorage(bot, runtime_data_store, pcs_agent, pmis_admin):
    with allure.step("PCS | Create Vessel Visit with Multiple Stops Anchorage > Berth > Berth > Anchorage"):
        pcs_vv = Vessel_VisitPage(pcs_agent, runtime_data_store, bot)
        pcs_vv.navigating_vessel_visit_page()
        vessel_visit_data = get_variant("MultiStopsWithAnchorageBerthBerthAnchorage")
        vv_creation_verification = pcs_vv.create_vessel_visit_from_data(pcs_agent, vessel_visit_data)
        bot.validate_equals(actual=vv_creation_verification, action="Create Vessel Visit", expected=True)

    # PMIS Vessel Visit Completion
    with allure.step("PMIS | Search and Approve the Vessel Visit"):
        pmis_vv = Vessel_VisitPage(pmis_admin, runtime_data_store, bot)
        runtime_data_store_data = runtime_data_store.read("test_MultiStopsWithAnchorageBerthBerthAnchorage")
        pmis_vv.search_and_approve_vessel_visit(runtime_data_store_data["Vessel Visit Details"])

    with allure.step("PMIS | AHM Planner | Verify Sea > Anchorage > Berth > Berth > Anchorage > Sea"):
        pmis_ahm = AHMPlannerPage(pmis_admin, runtime_data_store, bot)
        pmis_ahm.verify_route_movements(runtime_data_store_data, vessel_visit_data,
                                        route=[ANCHORAGE, BERTH, BERTH, ANCHORAGE])

    with allure.step("PMIS | Complete the Vessel Visit"):
        pmis_vv.navigating_vessel_visit_page()
        pmis_vv.search_vessel_visit(runtime_data_store_data["Vessel Visit Details"])
        # pmis_vv.vessel_visit_completion(pmis_admin, "test_MultiStopsWithAnchorageBerthBerthAnchorage")
        vessel_visit_data = runtime_data_store.read("test_MultiStopsWithAnchorageBerthBerthAnchorage")
        stops_count = get_stops_info(vessel_visit_data) or ["Stop"]
        for stop_number in range(len(stops_count)):
            with allure.step(f"PMIS | Complete the Stop {stop_number + 1}"):
                pmis_vv.navigating_stops_arrival(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("arrival")
                pmis_vv.complete_pilot_order(pmis_admin, "arrival", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
                pmis_vv.navigating_stops_departure(stop_number + 1)
                pmis_vv.navigating_vessel_movement(pmis_admin)
                pmis_vv.complete_calling_points("departure")
                pmis_vv.complete_pilot_order(pmis_admin, "departure", stops_count[stop_number])
                pmis_vv.complete_movement(pmis_admin, stop_number + 1)
        vv_verification = pmis_vv.vessel_visit_completion_verification(runtime_data_store_data["Vessel Visit Details"])
        bot.validate_equals(actual=vv_verification, action="Completed Vessel Visit", expected=True)