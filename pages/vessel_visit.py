import allure
import random
import time
from pytest_playwright.pytest_playwright import page
from services.utils.fake_value_generator import fake_values
from services.runtime_store import RuntimeDataStore
from services.orchestrator import BasePage
from playwright.sync_api import Page
from services.utils.common_utils import get_stops_info, add_time, run_action_if_key_present, format_date_time_display
from pages.locators import GlobalLocators

class Vessel_VisitPage(BasePage):

    # ----- Locators (page-specific) -----

    def __init__(self, page, runtime_store: RuntimeDataStore, bot=None):
        super().__init__(page,bot)
        self.runtime_store = runtime_store

    def navigating_vessel_visit_page(self):
        with allure.step("Navigate to Vessel Visit Page"):
            self.click(GlobalLocators.SIDE_MENU, "Side Menu")
            self.hover(GlobalLocators.SIDE_MENU_PORT_OPERATIONS_HEADER, "Port Operations Menu Header")
            self.click(GlobalLocators.SIDE_MENU_VESSEL_VISIT, "Vessel Visit")
            while not self.is_visible(GlobalLocators.VESSEL_VISIT_PAGE_VALIDATION):
                pass
            start_time = time.time()
            while self.is_visible(GlobalLocators.VESSEL_VISIT_NO_RECORDS_VALIDATE):
                stop_time = time.time()
                if (stop_time - start_time) > 20:
                    break
                pass

    def create_new_vessel_visit(self,page:Page, input_data, vessel = None):
        with allure.step("Fill Details for Vessel Visit in General Tab"):
            self.click(GlobalLocators.ADD_VESSEL_VISIT, "Add Vessel Visit")
            # self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_DATE, "ETAP Date")
            # self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE,key="Control+A", description="ETAP Date")
            # self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE,key="Backspace", description="ETAP Date")
            # self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAP_DATE, description="ETAP Date", text=input_data["ETAP"]["date"])
            # self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_TIME, "ETAP Time")
            # self.press(GlobalLocators.VESSEL_VISIT_ETAP_TIME,key="Control+A", description="ETAP Time")
            # self.press(GlobalLocators.VESSEL_VISIT_ETAP_TIME,key="Backspace", description="ETAP Time")
            # self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAP_TIME, description="ETAP Time", text=input_data["ETAP"]["time"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAD_DATE, "ETDB Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_DATE,key="Control+A", description="ETDB Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_DATE,key="Backspace", description="ETDB Date")
            self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAD_DATE, description="ETDB Date", text=input_data["ETDB"]["date"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAD_TIME, "ETDB Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_TIME,key="Control+A", description="ETDB Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_TIME,key="Backspace", description="ETDB Time")
            self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAD_TIME, description="ETDB Time", text=input_data["ETDB"]["time"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_DATE, "ETAP Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE, key="Control+A", description="ETAP Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE, key="Backspace", description="ETAP Date")
            self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAP_DATE, description="ETAP Date",text=input_data["ETAP"]["date"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_TIME, "ETAP Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_TIME, key="Control+A", description="ETAP Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_TIME, key="Backspace", description="ETAP Time")
            self.press_sequentially(GlobalLocators.VESSEL_VISIT_ETAP_TIME, description="ETAP Time",text=input_data["ETAP"]["time"])
            if vessel is None:
                gt = -1
                while gt < 500:
                    self.fill(GlobalLocators.VV_VESSEL_SEARCH, fake_values.generate_letter(), "Vessel Search")
                    time.sleep(5)
                    vessel_name = random.choice(page.locator(GlobalLocators.VESSEL_SELECT_OPTIONS).all())
                    self.runtime_store.set(["General", "Vessel Name"], vessel_name.inner_text())
                    vessel_name.click()
                    time.sleep(5)
                    gt = int(self.get_inner_value(GlobalLocators.VESSEL_SELECT_GT))
            else:
                self.fill(GlobalLocators.VV_VESSEL_SEARCH, vessel, "Vessel Search")
                time.sleep(5)
                vessel_name = random.choice(page.locator(GlobalLocators.VESSEL_SELECT_OPTIONS).all())
                self.runtime_store.set(["General","Vessel Name"], vessel_name.inner_text())
                vessel_name.click()
            self.click(GlobalLocators.VV_VESSEL_INFO_CORRECT_ACK, "I confirm that the vessel information is correct.")
            self.fill(GlobalLocators.VV_LAST_PORT, fake_values.generate_letter(), "Last Port of Call")
            time.sleep(5)
            last_port = random.choice(page.locator(GlobalLocators.VV_PORT_SELECT).all())
            self.runtime_store.set(["General","Last Port of Call"], last_port.inner_text())
            last_port.click()
            self.fill(GlobalLocators.VV_NEXT_PORT, fake_values.generate_letter(), "Next Port of Call")
            time.sleep(5)
            next_port = random.choice(page.locator(GlobalLocators.VV_PORT_SELECT).all())
            self.runtime_store.set(["General","Next Port of Call"], next_port.inner_text())
            next_port.click()
            self.click(GlobalLocators.VV_ADD_CHARTER, "Add: Charterer")
            self.click(GlobalLocators.VV_CHARTER_ORG, "Charterer Organization")
            time.sleep(5)
            charter_select = random.choice(page.locator(GlobalLocators.VV_PORT_SELECT).all())
            charter_select.click()
            self.click(GlobalLocators.CHARTER_ASSIGN_BTN, "Assign Charterer")
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            page.locator(GlobalLocators.VV_GENERAL_SAVE_BTN).scroll_into_view_if_needed()
            time.sleep(2)
            self.click(GlobalLocators.VV_GENERAL_SAVE_BTN, "Save")
            self.click(GlobalLocators.VV_CREATE_ACK, "Vessel Visit Creation Acknowledgement")
            time.sleep(2)
            try:
                if self.is_visible(GlobalLocators.VV_SKIP_ALREADY_AVAILABLE):
                    page.wait_for_load_state("networkidle")
                    self.click(GlobalLocators.VV_SKIP_ALREADY_AVAILABLE, "Skip as Vessel Visit Already Available", force=True)
            except:
                pass

    def first_stop(self, page:Page, input_data, data_path):
        with allure.step("Fill Details in Stop Tab for Stop 1"):
            if input_data["Terminal/Anchorage Area/Area"] == "Tauranga Port":
                self.runtime_store.set(data_path+["Marine Agency"],self.get_text(GlobalLocators.VV_MARINE_AGENCY))
                self.runtime_store.set(data_path+["Port"],self.get_inner_value(GlobalLocators.VV_PORT))
                self.click(GlobalLocators.VV_TERMINAL_LOCATION, "Terminal / Anchorage Area / Area", force=True)
                self.click(GlobalLocators.VV_TERMINAL_LOCATION_PORT, "Tauranga Port")
                self.click(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[1]", "Berth / Anchorage", force=True)
                # berth_number = random.choice(page.locator(GlobalLocators.VV_BERTH_AVL_ASSIGN).all())
                time.sleep(2)
                try:
                    berth_options = [
                        berth for berth in page.locator(GlobalLocators.VV_BERTH_AVL_ASSIGN).all()
                        if berth.text_content().strip() != "Berth 5B"
                    ]
                    berth_number = random.choice(berth_options)
                    berth_number_text = berth_number.inner_text()
                    self.runtime_store.set(data_path + ["Berth/Anchorage"], berth_number_text)
                    berth_number.click()
                except:
                    berth_options = [
                        berth for berth in page.locator(GlobalLocators.VV_BERTH_UNAVL_ASSIGN).all()
                        if berth.text_content().strip() != "Berth 5B"
                    ]
                    berth_number = random.choice(berth_options)
                    berth_number_text = berth_number.inner_text()
                    self.runtime_store.set(data_path + ["Berth/Anchorage"], berth_number_text)
                    berth_number.click()
                if self.is_visible(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[2]"):
                    self.click(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[2]", "Secondary Berth / Anchorage", force=True)
                    time.sleep(1)
                    # multiple_berth = f"{berth_number.inner_text()}, {self.get_text(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]")}"
                    multiple_berth = self.get_text(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]")
                    self.runtime_store.set(data_path+["Berth/Anchorage"],f"{berth_number_text},{multiple_berth}")
                    self.click(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]", force=True)
                ################################### Purpose NTD #################################
                time.sleep(2)
                self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
                time.sleep(2)
                self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
                ################################ Date Time Input NTD ############################### need to add update in json file
                # self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
                # self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
                # self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
                # self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", text=input_data["ETA"]["date"])
                # self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
                # self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
                # self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", text=input_data["ETA"]["time"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
                self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", text=input_data["ETD"]["date"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", text=input_data["ETD"]["time"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
                self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date",text=input_data["ETA"]["date"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time",text=input_data["ETA"]["time"])
                ##############################Draughts and Orientation Input NTD ##################################
                run_action_if_key_present(input_data, "Draught Forward",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward", force=True),
                                          GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                          self)
                run_action_if_key_present(input_data, "Draught Aft",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft", force=True),
                                          GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                              self)
                self.click(GlobalLocators.VV_VESSEL_ORIENTATION, "Vessel Orientation", force=True)
                self.fill(GlobalLocators.VV_VESSEL_ORIENTATION, input_data['Vessel Orientation'],input_data["Vessel Orientation"], force=True)
                self.press(GlobalLocators.VV_VESSEL_ORIENTATION, "Enter", "Vessel Orientation")
                run_action_if_key_present(input_data, "Draught Forward.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward", force=True),
                                          GlobalLocators.VV_DEPT_DRAFT_FWD,
                                          self)
                run_action_if_key_present(input_data, "Draught Aft.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft", force=True),
                                          GlobalLocators.VV_DEPT_DRAFT_AFT,
                                          self)
                ####################################### Arrival ##################################
                # if "Pilot Requested" in input_data:
                    # if not self.is_disabled_by_property(self.ARRIVAL_VV_PILOT_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY):
                    run_action_if_key_present(input_data, "Pilot Requested",
                                              lambda: self.click(GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED, "Arrival Pilot Requested Checkbox", force=True),
                                              GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Pilot Quantity",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY, input_data["Pilot Quantity"], "Arrival Pilot Quantity", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY,
                                          self)
                run_action_if_key_present(input_data, "Pilot Boarding",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_BOARDING, input_data["Pilot Boarding"], "Arrival Pilot Boarding", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_BOARDING,
                                          self)
                # if "Pilot Boarding" in input_data:
                #     self.fill(GlobalLocators.VV_ARRIVAL_PILOT_BOARDING, input_data["Pilot Boarding"], force=True)
                # if "Pilot Service Provider" in input_data:
                run_action_if_key_present(input_data, "Pilot Service Provider",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider"], "Arrival Pilot Service Provider", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER,
                                          self)
                # if "Tug Requested" in input_data:
                    # if not self.is_disabled_by_property(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                    run_action_if_key_present(input_data, "Tug Requested",
                                              lambda: self.click(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED, "Arrival Tug Requested Checkbox"),
                                              GlobalLocators.VV_ARRIVAL_TUG_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Tug Quantity",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_QUANTITY, input_data["Tug Quantity"], "Arrival Tug Quantity", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_QUANTITY,
                                          self)
                # run_action_if_key_present(input_data, "Tug Service Provider",
                #                           lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider"], "Arrival Tug Service Provider", force=True),
                #                           GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER,
                #                           self)
                if "Tug Service Provider" in input_data and self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                    while self.get_inner_value(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider"]:
                        try:
                            self.click(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Arrival Tug Service Provider", force=True)
                            time.sleep(2)
                            self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider']}')]/..", input_data["Tug Service Provider"], timeout=10, force=True)
                            time.sleep(5)
                        except:
                            pass
                    # self.press(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Enter", "Arrival Tug Service Provider")
                run_action_if_key_present(input_data, "Tug Activity Type",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type"], "Arrival Tug Activity Type", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE,
                                          self)
                #################################### PEC HAndling NTD ########################################
                run_action_if_key_present(input_data, "PEC",
                                          lambda: self.click(GlobalLocators.ARRIVAL_PEC_CHECKBOX, "Arrival PEC Checkbox"),
                                          GlobalLocators.ARRIVAL_PEC_CHECKBOX,
                                          self)
                run_action_if_key_present(input_data, "PEC",
                                          lambda: self.click(GlobalLocators.ARRIVAL_PEC_DROPDOWN, "Arrival PEC Dropdown"),
                                          GlobalLocators.ARRIVAL_PEC_DROPDOWN,
                                          self)
                run_action_if_key_present(input_data, "PEC Applicant",
                                          lambda: self.fill(GlobalLocators.ARRIVAL_PEC_APPLICANT_DROPDOWN, input_data["PEC Applicant"], "Arrival PEC Applicant"),
                                          GlobalLocators.ARRIVAL_PEC_APPLICANT_DROPDOWN,
                                          self)
                # if "Mooring Linesmens Ordered" in input_data:
                #     if self.is_visible(self.ARRIVAL_MOORING_LINESMEN_CHECKBOX) and not self.is_disabled_by_property(
                #             self.ARRIVAL_MOORING_LINESMEN_CHECKBOX):
                if not self.is_visible(GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN):
                    run_action_if_key_present(input_data, "Mooring Linesmens Ordered",
                                              lambda: self.click(GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX, "Arrival Mooring Linesmens Ordered"),
                                              GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX,
                                              self)
                run_action_if_key_present(input_data, "Mooring Number of Linesmen",
                                          lambda: self.fill(GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen"], "Arrival Mooring Number of Linesmen",
                                                            force=True),
                                          GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN,
                                          self)
                run_action_if_key_present(input_data, "Mooring Service Provider",
                                          lambda: self.fill(GlobalLocators.ARRIVAL_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider"], "Arrival Mooring Service Provider",
                                                            force=True),
                                          GlobalLocators.ARRIVAL_MOORING_SERVICE_PROVIDER,
                                          self)
                # if "Gangway Requested" in input_data:
                #     if not self.is_disabled_by_property(self.ARRIVAL_GANGWAY_REQUESTED):
                if not self.is_visible(GlobalLocators.ARRIVAL_GANGWAY_QUANTITY):
                    run_action_if_key_present(input_data, "Gangway Requested",
                                              lambda: self.click(GlobalLocators.ARRIVAL_GANGWAY_REQUESTED, "Arrival Gangway Requested Checkbox"),
                                              GlobalLocators.ARRIVAL_GANGWAY_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Gangway Quantity",
                                          lambda: self.fill(GlobalLocators.ARRIVAL_GANGWAY_QUANTITY, input_data["Gangway Quantity"], "Arrival Gangway Quantity", force=True),
                                          GlobalLocators.ARRIVAL_GANGWAY_QUANTITY,
                                          self)
                #################################### Departure ###############################
                # if "Pilot Requested.1" in input_data:
                #     if not self.is_disabled_by_property(self.DEPT_VV_PILOT_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_DEPT_PILOT_QUANTITY):
                    run_action_if_key_present(input_data, "Pilot Requested.1",
                                              lambda: self.click(GlobalLocators.DEPT_VV_PILOT_REQUESTED, "Departure Pilot Requested Checkbox"),
                                              GlobalLocators.DEPT_VV_PILOT_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Pilot Quantity.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_QUANTITY, input_data["Pilot Quantity.1"], "Departure Pilot Quantity", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_QUANTITY,
                                          self)
                run_action_if_key_present(input_data, "Pilot Boarding.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_BOARDING, input_data["Pilot Boarding.1"], "Departure Pilot Boarding", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_BOARDING,
                                          self)
                run_action_if_key_present(input_data, "Pilot Service Provider.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider.1"], "Departure Pilot Service Provider", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER,
                                          self)
                # if "Tug Requested.1" in input_data:
                #     if not self.is_disabled_by_property(self.VV_DEPT_TUG_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                    run_action_if_key_present(input_data, "Tug Requested.1",
                                              lambda: self.click(GlobalLocators.VV_DEPT_TUG_REQUESTED, "Departure Tug Requested Checkbox"),
                                              GlobalLocators.VV_DEPT_TUG_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Tug Quantity.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_TUG_QUANTITY, input_data["Tug Quantity.1"], "Departure Tug Quantity", force=True),
                                          GlobalLocators.VV_DEPT_TUG_QUANTITY,
                                          self)
                # run_action_if_key_present(input_data, "Tug Service Provider.1",
                #                           lambda: self.fill(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider.1"], "Departure Tug Service Provider", force=True),
                #                           GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER,
                #                           self)
                if "Tug Service Provider.1" in input_data and self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                    while self.get_inner_value(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider.1"]:
                        try:
                            self.click(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Departure Tug Service Provider", force=True)
                            time.sleep(2)
                            self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider.1']}')]/..", input_data["Tug Service Provider.1"], timeout=10, force=True)
                            time.sleep(5)
                        except:
                            pass
                    # self.press(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Enter", "Departure Tug Service Provider")
                run_action_if_key_present(input_data, "Tug Activity Type.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type.1"], "Departure Tug Activity Type", force=True),
                                          GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE,
                                          self)
                #################################### PEC HAndling NTD ########################################
                run_action_if_key_present(input_data, "PEC.1",
                                          lambda: self.click(GlobalLocators.DEPT_PEC_CHECKBOX, "Departure PEC Checkbox"),
                                          GlobalLocators.DEPT_PEC_CHECKBOX,
                                          self)
                run_action_if_key_present(input_data, "PEC.1",
                                          lambda: self.click(GlobalLocators.DEPT_PEC_DROPDOWN, "Departure PEC Dropdown"),
                                          GlobalLocators.DEPT_PEC_DROPDOWN,
                                          self)
                if "PEC Applicant.1" in input_data:
                    self.fill(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, input_data["PEC Applicant.1"], "Departure PEC Applicant", force=True)
                    self.press(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, "Enter", "Departure PEC Applicant")
                # if "Mooring Linesmens Ordered.1" in input_data:
                #     if not self.is_disabled_by_property(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX):
                if not  self.is_visible(GlobalLocators.DEPT_MOORING_NO_LINESMEN):
                    run_action_if_key_present(input_data, "Mooring Linesmens Ordered.1",
                                              lambda: self.click(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX, "Departure Mooring Linesmen Checkbox", force=True),
                                              GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX,
                                              self)
                run_action_if_key_present(input_data, "Mooring Number of Linesmen.1",
                                          lambda: self.fill(GlobalLocators.DEPT_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen.1"], "Departure Mooring Number of Linesmen", force=True),
                                          GlobalLocators.DEPT_MOORING_NO_LINESMEN,
                                          self)
                run_action_if_key_present(input_data, "Mooring Service Provider.1",
                                          lambda: self.fill(GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider.1"], "Departure Mooring Service Provider", force=True),
                                          GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER,
                                          self)
                # if "Gangway Requested.1" in input_data:
                #     if not self.is_disabled_by_property(GlobalLocators.DEPT_GANGWAY_REQUESTED):
                if not self.is_visible(GlobalLocators.DEPT_GANGWAY_QUANTITY):
                    run_action_if_key_present(input_data, "Gangway Requested.1",
                                              lambda: self.click(GlobalLocators.DEPT_GANGWAY_REQUESTED, "Departure Gangway Requested", force=True),
                                              GlobalLocators.DEPT_GANGWAY_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Gangway Quantity.1",
                                          lambda: self.fill(GlobalLocators.DEPT_GANGWAY_QUANTITY, input_data["Gangway Quantity.1"], "Departure Gangway Quantity", force=True),
                                          GlobalLocators.DEPT_GANGWAY_QUANTITY,
                                          self)
                if "Windage" in input_data:
                    if not self.is_visible(GlobalLocators.MAX_DEPARTURE_WINDAGE):
                        self.click(GlobalLocators.WINDAGE_CHECKBOX, "Windage Checkbox", force=True)
                    self.fill(GlobalLocators.MAX_ARRIVAL_WINDAGE, input_data["Maximum Arrival Windage"], "Maximum Arrival Windage")
                    self.fill(GlobalLocators.MAX_DEPARTURE_WINDAGE, input_data["Maximum Departure Windage"], "Maximum Departure Windage")
                self.click(GlobalLocators.VV_TITLE, "Vessel Visit Title")
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save Vessel Visit", force=True)
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION)
            else:
                ########################################Anchorage################################
                self.runtime_store.set(data_path + ["Marine Agency"],self.get_text(GlobalLocators.VV_MARINE_AGENCY))
                self.runtime_store.set(data_path + ["Port"],self.get_inner_value(GlobalLocators.VV_PORT))
                self.click(GlobalLocators.VV_TERMINAL_LOCATION, "Terminal / Anchorage Area / Area", force= True)
                self.click(GlobalLocators.VV_TERMINAL_LOCATION_ANCHOR, "Tauranga Anchorage")
                self.click(GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT, "Berth / Anchorage", force=True)
                anchor_select = random.choice(page.locator(GlobalLocators.VV_SELECT_ANCHOR).all())
                self.runtime_store.set(data_path+["Berth/Anchorage"], anchor_select.inner_text())
                anchor_select.click()
                ################################### Purpose NTD #################################
                time.sleep(2)
                self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
                time.sleep(2)
                self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
                ################################ Date Time Input NTD ###############################
                self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
                self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", text=input_data["ETA"]["date"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", text=input_data["ETA"]["time"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
                self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", text=input_data["ETD"]["date"])
                self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
                self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
                self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", text=input_data["ETD"]["time"])
                ###############################################Draught ###########################
                run_action_if_key_present(input_data, "Draught Forward",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward", force=True),
                                          GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                          self)
                run_action_if_key_present(input_data, "Draught Mid",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_MID, f"{input_data['Draught Mid']}", "Arrival Draught Mid", force=True),
                                          GlobalLocators.VV_ARRIVAL_DRAFT_MID,
                                          self)
                run_action_if_key_present(input_data, "Draught Aft",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft", force=True),
                                          GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                          self)
                run_action_if_key_present(input_data, "Air Draught",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_AIR_DRAFT, f"{input_data['Air Draught']}", "Arrival Air Draught", force=True),
                                          GlobalLocators.VV_ARRIVAL_AIR_DRAFT,
                                          self)
                run_action_if_key_present(input_data, "Actual Displacement",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT, f"{input_data['Actual Displacement']}", "Arrival Actual Displacement", force=True),
                                          GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT,
                                          self)
                if "Loaded Status" in input_data:
                    self.click(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Arrival Loaded Status")
                    self.fill(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, input_data["Loaded Status"], "Arrival Loaded Status")
                    self.press(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Enter", "Arrival Loaded Status")
                run_action_if_key_present(input_data, "Draught Forward.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward", force=True),
                                          GlobalLocators.VV_DEPT_DRAFT_FWD,
                                          self)
                run_action_if_key_present(input_data, "Draught Mid.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_MID, f"{input_data['Draught Mid.1']}", "Departure Draught Mid", force=True),
                                          GlobalLocators.VV_DEPT_DRAFT_MID,
                                          self)
                run_action_if_key_present(input_data, "Draught Aft.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft", force=True),
                                          GlobalLocators.VV_DEPT_DRAFT_AFT,
                                          self)
                run_action_if_key_present(input_data, "Air Draught.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_AIR_DRAFT, f"{input_data['Air Draught.1']}", "Departure Air Draught", force=True),
                                          GlobalLocators.VV_DEPT_AIR_DRAFT,
                                          self)
                run_action_if_key_present(input_data, "Actual Displacement.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT, f"{input_data['Actual Displacement.1']}", "Departure Actual Displacement", force=True),
                                          GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT,
                                          self)
                if "Loaded Status.1" in input_data:
                    self.click(GlobalLocators.DEPT_VV_LOADED_STATUS, "Departure Loaded Status")
                    self.fill(GlobalLocators.DEPT_VV_LOADED_STATUS, input_data["Loaded Status.1"], "Departure Loaded Status")
                    self.press(GlobalLocators.DEPT_VV_LOADED_STATUS, "Enter", "Departure Loaded Status")
                ####################################### Arrival ##################################
                # if "Pilot Requested" in input_data:
                #     if not self.is_disabled_by_property(self.ARRIVAL_VV_PILOT_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY):
                    run_action_if_key_present(input_data, "Pilot Requested",
                                              lambda: self.click(GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED, "Arrival Pilot Requested Checkbox", force=True),
                                              GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Pilot Quantity",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY, input_data["Pilot Quantity"], "Arrival Pilot Quantity", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY,
                                          self)
                run_action_if_key_present(input_data, "Pilot Boarding",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_BOARDING, input_data["Pilot Boarding"], "Arrival Pilot Boarding", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_BOARDING,
                                          self)
                run_action_if_key_present(input_data, "Pilot Service Provider",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider"], "Arrival Pilot Service Provider", force=True),
                                          GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER,
                                          self)
                # if "Tug Requested" in input_data:
                #     if not self.is_disabled_by_property(self.VV_ARRIVAL_TUG_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                    run_action_if_key_present(input_data, "Tug Requested",
                                              lambda: self.click(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED, "Arrival Tug Requested Checkbox", force=True),
                                              GlobalLocators.VV_ARRIVAL_TUG_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Tug Quantity",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_QUANTITY, input_data["Tug Quantity"], "Arrival Tug Quantity", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_QUANTITY,
                                          self)
                # run_action_if_key_present(input_data, "Tug Service Provider",
                #                           lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider"], "Arrival Tug Service Provider", force=True),
                #                           GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER,
                #                           self)
                if "Tug Service Provider" in input_data and self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                    while self.get_inner_value(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider"]:
                        try:
                            self.click(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Arrival Tug Service Provider", force=True)
                            time.sleep(2)
                            self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider']}')]/..", input_data["Tug Service Provider"], timeout=10, force=True)
                            time.sleep(5)
                        except:
                            pass
                    # self.press(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Enter", "Arrival Tug Service Provider")
                run_action_if_key_present(input_data, "Tug Activity Type",
                                          lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type"], "Arrival Tug Activity Type", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE,
                                          self)
                #################################### PEC HAndling NTD ########################################
                if "PEC" in input_data:
                    self.click(GlobalLocators.ARRIVAL_PEC_CHECKBOX, "Arrival PEC Checkbox")
                    self.click(GlobalLocators.ARRIVAL_PEC_DROPDOWN, "Arrival PEC Dropdown")
                if "PEC Applicant" in input_data:
                    self.click(GlobalLocators.ARRIVAL_PEC_APPLICANT_DROPDOWN, "Arrival PEC Applicant Dropdown")
                #################################### Departure ###############################
                # if "Pilot Requested.1" in input_data:
                #     if not self.is_disabled_by_property(self.DEPT_VV_PILOT_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_DEPT_PILOT_QUANTITY):
                    run_action_if_key_present(input_data, "Pilot Requested.1",
                                              lambda: self.click(GlobalLocators.DEPT_VV_PILOT_REQUESTED, "Departure Pilot Requested Checkbox"),
                                              GlobalLocators.DEPT_VV_PILOT_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Pilot Quantity.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_QUANTITY, input_data["Pilot Quantity.1"], "Departure Pilot Quantity", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_QUANTITY,
                                          self)
                run_action_if_key_present(input_data, "Pilot Boarding.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_BOARDING, input_data["Pilot Boarding.1"], "Departure Pilot Boarding", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_BOARDING,
                                          self)
                run_action_if_key_present(input_data, "Pilot Service Provider.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider.1"], "Departure Pilot Service Provider", force=True),
                                          GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER,
                                          self)
                # if "Tug Requested.1" in input_data:
                #     if not self.is_disabled_by_property(GlobalLocators.VV_DEPT_TUG_REQUESTED):
                if not self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                    run_action_if_key_present(input_data, "Tug Requested.1",
                                              lambda: self.click(GlobalLocators.VV_DEPT_TUG_REQUESTED, "Departure Tug Requested Checkbox"),
                                              GlobalLocators.VV_DEPT_TUG_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Tug Quantity.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_TUG_QUANTITY, input_data["Tug Quantity.1"], "Departure Tug Quantity", force=True),
                                          GlobalLocators.VV_DEPT_TUG_QUANTITY,
                                          self)
                # run_action_if_key_present(input_data, "Tug Service Provider.1",
                #                           lambda: self.fill(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider.1"], "Departure Tug Service Provider", force=True),
                #                           GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER,
                #                           self)
                # time.sleep(2)
                if "Tug Service Provider.1" in input_data and self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                    while self.get_inner_value(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider.1"]:
                        try:
                            self.click(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Departure Tug Service Provider", force=True)
                            time.sleep(2)
                            self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider.1']}')]/..", input_data["Tug Service Provider.1"], timeout=10, force=True)
                            time.sleep(5)
                        except:
                            pass
                    # self.press(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Enter", "Departure Tug Service Provider")
                run_action_if_key_present(input_data, "Tug Activity Type.1",
                                          lambda: self.fill(GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type.1"], "Departure Tug Activity Type", force=True),
                                          GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE,
                                          self)
                #################################### PEC HAndling NTD ########################################
                if "PEC.1" in input_data:
                    self.click(GlobalLocators.DEPT_PEC_CHECKBOX, "Departure PEC Checkbox")
                    self.click(GlobalLocators.DEPT_PEC_DROPDOWN, "Departure PEC Dropdown")
                if "PEC Applicant.1" in input_data:
                    self.click(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, "Departure PEC Applicant Dropdown")
                # if "Mooring Linesmens Ordered.1" in input_data:
                #     if not self.is_disabled_by_property(self.DEPT_MOORING_LINESMEN_CHECKBOX):
                if not  self.is_visible(GlobalLocators.DEPT_MOORING_NO_LINESMEN):
                    run_action_if_key_present(input_data, "Mooring Linesmens Ordered.1",
                                              lambda: self.click(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX, "Departure Mooring Linesmen Checkbox", force=True),
                                              GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX,
                                              self)
                run_action_if_key_present(input_data, "Mooring Number of Linesmen.1",
                                          lambda: self.fill(GlobalLocators.DEPT_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen.1"], "Departure Mooring Number of Linesmen"),
                                          GlobalLocators.DEPT_MOORING_NO_LINESMEN,
                                          self)
                run_action_if_key_present(input_data, "Mooring Service Provider.1",
                                          lambda: self.fill(GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider.1"], "Departure Mooring Service Provider"),
                                          GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER,
                                          self)
                # if "Gangway Requested.1" in input_data:
                #     if not self.is_disabled_by_property(self.DEPT_GANGWAY_REQUESTED):
                if not self.is_visible(GlobalLocators.DEPT_GANGWAY_QUANTITY):
                    run_action_if_key_present(input_data, "Gangway Requested.1",
                                              lambda: self.click(GlobalLocators.DEPT_GANGWAY_REQUESTED, "Departure Gangway Requested", force=True),
                                              GlobalLocators.DEPT_GANGWAY_REQUESTED,
                                              self)
                run_action_if_key_present(input_data, "Gangway Quantity.1",
                                          lambda: self.fill(GlobalLocators.DEPT_GANGWAY_QUANTITY, input_data["Gangway Quantity.1"], "Departure Gangway Quantity"),
                                          GlobalLocators.DEPT_GANGWAY_QUANTITY,
                                          self)
                if "Windage" in input_data:
                    if not self.is_visible(GlobalLocators.MAX_DEPARTURE_WINDAGE):
                        self.click(GlobalLocators.WINDAGE_CHECKBOX, "Windage Checkbox", force=True)
                    self.fill(GlobalLocators.MAX_ARRIVAL_WINDAGE, input_data["Maximum Arrival Windage"], "Maximum Arrival Windage")
                    self.fill(GlobalLocators.MAX_DEPARTURE_WINDAGE, input_data["Maximum Departure Windage"], "Maximum Departure Windage")
                time.sleep(2)
                self.click(GlobalLocators.VV_TITLE, "Vessel Visit Title")
                time.sleep(2)
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save Vessel Visit", force=True)
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save Vessel Visit")
            time.sleep(5)

    def anchorage_stops(self, page:Page, input_data, data_path):
        with allure.step(f"Fill Details in Stop Tab for {data_path[-1]}"):
            ########################################Anchorage################################
            self.runtime_store.set(data_path + ["Marine Agency"], self.get_text(GlobalLocators.VV_MARINE_AGENCY))
            self.runtime_store.set(data_path + ["Port"], self.get_inner_value(GlobalLocators.VV_PORT))
            self.click(GlobalLocators.VV_TERMINAL_LOCATION, "Terminal / Anchorage Area / Area", force=True)
            self.click(GlobalLocators.VV_TERMINAL_LOCATION_ANCHOR, "Tauranga Anchorage")
            self.click(GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT, "Berth / Anchorage", force=True)
            anchor_select = random.choice(page.locator(GlobalLocators.VV_SELECT_ANCHOR).all())
            self.runtime_store.set(data_path + ["Berth/Anchorage"], anchor_select.inner_text())
            anchor_select.click()
            ################################### Purpose NTD #################################
            time.sleep(2)
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            time.sleep(2)
            self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
            ############################### Date Time Input NTD ###############################
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", text=input_data["ETA"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", text=input_data["ETA"]["time"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", text=input_data["ETD"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", text=input_data["ETD"]["time"])
            ###############################################Draught ###########################
            run_action_if_key_present(input_data, "Draught Forward",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward", force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Mid",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_MID, f"{input_data['Draught Mid']}", "Arrival Draught Mid", force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_MID,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft", force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                      self)
            run_action_if_key_present(input_data, "Air Draught",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_AIR_DRAFT, f"{input_data['Air Draught']}", "Arrival Air Draught", force=True),
                                      GlobalLocators.VV_ARRIVAL_AIR_DRAFT,
                                      self)
            run_action_if_key_present(input_data, "Actual Displacement",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT, f"{input_data['Actual Displacement']}", "Arrival Actual Displacement", force=True),
                                      GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT,
                                      self)
            if "Loaded Status" in input_data:
                self.click(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Arrival Loaded Status")
                self.fill(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, input_data["Loaded Status"], "Arrival Loaded Status")
                self.press(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Enter", "Arrival Loaded Status")
            run_action_if_key_present(input_data, "Draught Forward.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward", force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Mid.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_MID, f"{input_data['Draught Mid.1']}", "Departure Draught Mid", force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_MID,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft", force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_AFT,
                                      self)
            run_action_if_key_present(input_data, "Air Draught.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_AIR_DRAFT, f"{input_data['Air Draught.1']}", "Departure Air Draught", force=True),
                                      GlobalLocators.VV_DEPT_AIR_DRAFT,
                                      self)
            run_action_if_key_present(input_data, "Actual Displacement.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT, f"{input_data['Actual Displacement.1']}", "Departure Actual Displacement", force=True),
                                      GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT,
                                      self)
            if "Loaded Status.1" in input_data:
                self.click(GlobalLocators.DEPT_VV_LOADED_STATUS, "Departure Loaded Status")
                self.fill(GlobalLocators.DEPT_VV_LOADED_STATUS, input_data["Loaded Status.1"], "Departure Loaded Status")
                self.press(GlobalLocators.DEPT_VV_LOADED_STATUS, "Enter", "Departure Loaded Status")
            ####################################### Arrival ##################################
            # if "Pilot Requested" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY):
                run_action_if_key_present(input_data, "Pilot Requested",
                                          lambda: self.click(GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED, "Arrival Pilot Requested Checkbox", force=True),
                                          GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Pilot Quantity",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY, input_data["Pilot Quantity"], "Arrival Pilot Quantity", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY,
                                      self)
            run_action_if_key_present(input_data, "Pilot Boarding",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_BOARDING, input_data["Pilot Boarding"], "Arrival Pilot Boarding", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_BOARDING,
                                      self)
            run_action_if_key_present(input_data, "Pilot Service Provider",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider"], "Arrival Pilot Service Provider", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER,
                                      self)
            # if "Tug Requested" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                run_action_if_key_present(input_data, "Tug Requested",
                                          lambda: self.click(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED, "Arrival Tug Requested Checkbox", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Tug Quantity",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_QUANTITY, input_data["Tug Quantity"], "Arrival Tug Quantity", force=True),
                                      GlobalLocators.VV_ARRIVAL_TUG_QUANTITY,
                                      self)
            # run_action_if_key_present(input_data, "Tug Service Provider",
            #                           lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider"], "Arrival Tug Service Provider", force=True),
            #                           GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER,
            #                           self)
            if "Tug Service Provider" in input_data and self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                while self.get_inner_value(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider"]:
                    try:
                        self.click(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Arrival Tug Service Provider", force=True)
                        time.sleep(2)
                        self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider']}')]/..",input_data["Tug Service Provider"], timeout=10, force=True)
                        time.sleep(5)
                    except:
                        pass
                # self.press(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Enter", "Arrival Tug Service Provider")
            run_action_if_key_present(input_data, "Tug Activity Type",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type"], "Arrival Tug Activity Type", force=True),
                                      GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE,
                                      self)
            #################################### PEC HAndling NTD ########################################
            if "PEC" in input_data:
                self.click(GlobalLocators.ARRIVAL_PEC_CHECKBOX, "Arrival PEC Checkbox")
                self.click(GlobalLocators.ARRIVAL_PEC_DROPDOWN, "Arrival PEC Dropdown")
            if "PEC Applicant" in input_data:
                self.click(GlobalLocators.ARRIVAL_PEC_APPLICANT_DROPDOWN, "Arrival PEC Applicant Dropdown")
            #################################### Departure ###############################
            # if "Pilot Requested.1" in input_data:
            #     if not self.is_disabled_by_property(self.DEPT_VV_PILOT_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_DEPT_PILOT_QUANTITY):
                run_action_if_key_present(input_data, "Pilot Requested.1",
                                          lambda: self.click(GlobalLocators.DEPT_VV_PILOT_REQUESTED, "Departure Pilot Requested Checkbox"),
                                          GlobalLocators.DEPT_VV_PILOT_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Pilot Quantity.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_QUANTITY, input_data["Pilot Quantity.1"], "Departure Pilot Quantity", force=True),
                                      GlobalLocators.VV_DEPT_PILOT_QUANTITY,
                                      self)
            run_action_if_key_present(input_data, "Pilot Boarding.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_BOARDING, input_data["Pilot Boarding.1"], "Departure Pilot Boarding",force=True),
                                      GlobalLocators.VV_DEPT_PILOT_BOARDING,
                                      self)
            run_action_if_key_present(input_data, "Pilot Service Provider.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider.1"], "Departure Pilot Service Provider",force=True),
                                      GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER,
                                      self)
            # if "Tug Requested.1" in input_data:
            #     if not self.is_disabled_by_property(self.VV_DEPT_TUG_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                run_action_if_key_present(input_data, "Tug Requested.1",
                                          lambda: self.click(GlobalLocators.VV_DEPT_TUG_REQUESTED, "Departure Tug Requested Checkbox"),
                                          GlobalLocators.VV_DEPT_TUG_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Tug Quantity.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_TUG_QUANTITY, input_data["Tug Quantity.1"], "Departure Tug Quantity", force=True),
                                      GlobalLocators.VV_DEPT_TUG_QUANTITY,
                                      self)
            # run_action_if_key_present(input_data, "Tug Service Provider.1",
            #                           lambda: self.fill(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider.1"], "Departure Tug Service Provider", force=True),
            #                           GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER,
            #                           self)
            if "Tug Service Provider.1" in input_data and self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                while self.get_inner_value(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider.1"]:
                    try:
                        self.click(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Departure Tug Service Provider", force=True)
                        time.sleep(2)
                        self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider.1']}')]/..",
                                   input_data["Tug Service Provider.1"], timeout=10, force=True)
                        time.sleep(5)
                    except:
                        pass
                # self.press(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Enter", "Departure Tug Service Provider")
            run_action_if_key_present(input_data, "Tug Activity Type.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type.1"], "Departure Tug Activity Type", force=True),
                                      GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE,
                                      self)
            #################################### PEC HAndling NTD ########################################
            if "PEC.1" in input_data:
                self.click(GlobalLocators.DEPT_PEC_CHECKBOX, "Departure PEC Checkbox")
                self.click(GlobalLocators.DEPT_PEC_DROPDOWN, "Departure PEC Dropdown")
            if "PEC Applicant.1" in input_data:
                self.click(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, "Departure PEC Applicant Dropdown")
            # if "Mooring Linesmens Ordered.1" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX):
            if not self.is_visible(GlobalLocators.DEPT_MOORING_NO_LINESMEN):
                run_action_if_key_present(input_data, "Mooring Linesmens Ordered.1",
                                          lambda: self.click(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX, "Departure Mooring Linesmen Checkbox"),
                                          GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX,
                                          self)
            run_action_if_key_present(input_data, "Mooring Number of Linesmen.1",
                                      lambda: self.fill(GlobalLocators.DEPT_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen.1"], "Departure Mooring Number of Linesmen"),
                                      GlobalLocators.DEPT_MOORING_NO_LINESMEN,
                                      self)
            run_action_if_key_present(input_data, "Mooring Service Provider.1",
                                      lambda: self.fill(GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider.1"], "Departure Mooring Service Provider"),
                                      GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER,
                                      self)
            # if "Gangway Requested.1" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.DEPT_GANGWAY_REQUESTED):
            if not self.is_visible(GlobalLocators.DEPT_GANGWAY_QUANTITY):
                run_action_if_key_present(input_data, "Gangway Requested.1",
                                          lambda: self.click(GlobalLocators.DEPT_GANGWAY_REQUESTED, "Departure Gangway Requested"),
                                          GlobalLocators.DEPT_GANGWAY_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Gangway Quantity.1",
                                      lambda: self.fill(GlobalLocators.DEPT_GANGWAY_QUANTITY, input_data["Gangway Quantity.1"], "Departure Gangway Quantity"),
                                      GlobalLocators.DEPT_GANGWAY_QUANTITY,
                                      self)
            if "Windage" in input_data:
                if not self.is_visible(GlobalLocators.MAX_DEPARTURE_WINDAGE):
                    self.click(GlobalLocators.WINDAGE_CHECKBOX, "Windage Checkbox")
                self.fill(GlobalLocators.MAX_ARRIVAL_WINDAGE, input_data["Maximum Arrival Windage"], "Maximum Arrival Windage")
                self.fill(GlobalLocators.MAX_DEPARTURE_WINDAGE, input_data["Maximum Departure Windage"], "Maximum Departure Windage")
            self.click(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            if self.is_visible(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]"):
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save", timeout=5000, force=True)
            else:
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save", force=True)
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            try:
                if self.is_visible(GlobalLocators.VV_ETAB_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAP_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "ETAB Update Confirm Save")
                    self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            except:
                pass

    def berth_stop(self, page:Page, input_data, data_path):
        with allure.step(f"Fill Details in Stop Tab for {data_path[-1]}"):
            self.runtime_store.set(data_path + ["Marine Agency"], self.get_text(GlobalLocators.VV_MARINE_AGENCY))
            self.runtime_store.set(data_path + ["Port"], self.get_inner_value(GlobalLocators.VV_PORT))
            self.click(GlobalLocators.VV_TERMINAL_LOCATION, "Terminal / Anchorage Area / Area", force=True)
            self.click(GlobalLocators.VV_TERMINAL_LOCATION_PORT, "Tauranga Port")
            self.click(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[1]", "Berth / Anchorage", force=True)
            # berth_number = random.choice(page.locator(self.VV_BERTH_AVL_ASSIGN).all())
            time.sleep(2)
            try:
                berth_options = [
                    berth for berth in page.locator(GlobalLocators.VV_BERTH_AVL_ASSIGN).all()
                    if berth.text_content().strip() != "Berth 5B"
                ]
                berth_number = random.choice(berth_options)
                berth_number_text = berth_number.inner_text()
                self.runtime_store.set(data_path + ["Berth/Anchorage"], berth_number_text)
                berth_number.click()
            except:
                berth_options = [
                    berth for berth in page.locator(GlobalLocators.VV_BERTH_UNAVL_ASSIGN).all()
                    if berth.text_content().strip() != "Berth 5B"
                ]
                berth_number = random.choice(berth_options)
                berth_number_text = berth_number.inner_text()
                self.runtime_store.set(data_path + ["Berth/Anchorage"], berth_number_text)
                berth_number.click()
            if self.is_visible(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[2]"):
                self.click(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[2]", "Secondary Berth / Anchorage", force=True)
                time.sleep(1)
                # multiple_berth = f"{berth_number.inner_text()}, {self.get_text(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]")}"
                multiple_berth = self.get_text(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]")
                self.runtime_store.set(data_path + ["Berth/Anchorage"], f"{berth_number_text},{multiple_berth}")
                self.click(f"({GlobalLocators.VV_SECOND_BERTH_ANC_SELECT})[1]", force=True)
            ################################### Purpose NTD #################################
            time.sleep(2)
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            time.sleep(2)
            self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
            ################################ Date Time Input NTD ############################### need to add update in json file
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", text=input_data["ETA"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", text=input_data["ETA"]["time"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", text=input_data["ETD"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", text=input_data["ETD"]["time"])
            ##############################Draughts and Orientation Input NTD ##################################
            run_action_if_key_present(input_data, "Draught Forward",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward", force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft", force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                      self)
            self.click(GlobalLocators.VV_VESSEL_ORIENTATION, "Vessel Orientation", force=True)
            self.fill(GlobalLocators.VV_VESSEL_ORIENTATION, input_data["Vessel Orientation"], "Vessel Orientation", force=True)
            self.press(GlobalLocators.VV_VESSEL_ORIENTATION, "Enter", "Vessel Orientation")
            run_action_if_key_present(input_data, "Draught Forward.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward", force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft", force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_AFT,
                                      self)
            ####################################### Arrival ##################################
            # if "Pilot Requested" in input_data:
            #     if self.is_visible(self.ARRIVAL_VV_PILOT_REQUESTED) and not self.is_disabled_by_property(self.ARRIVAL_VV_PILOT_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY):
                run_action_if_key_present(input_data, "Pilot Requested",
                                          lambda: self.click(GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED, "Arrival Pilot Requested Checkbox", force=True),
                                          GlobalLocators.ARRIVAL_VV_PILOT_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Pilot Quantity",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY, input_data["Pilot Quantity"], "Arrival Pilot Quantity", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_QUANTITY,
                                      self)
            run_action_if_key_present(input_data, "Pilot Boarding",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_BOARDING, input_data["Pilot Boarding"], "Arrival Pilot Boarding", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_BOARDING,
                                      self)
            run_action_if_key_present(input_data, "Pilot Service Provider",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider"], "Arrival Pilot Service Provider", force=True),
                                      GlobalLocators.VV_ARRIVAL_PILOT_SERVICE_PROVIDER,
                                      self)
            # if "Tug Requested" in input_data:
            #     if self.is_visible(self.VV_ARRIVAL_TUG_REQUESTED) and not self.is_disabled_by_property(self.VV_ARRIVAL_TUG_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                run_action_if_key_present(input_data, "Tug Requested",
                                          lambda: self.click(GlobalLocators.VV_ARRIVAL_TUG_REQUESTED, "Arrival Tug Requested Checkbox", force=True),
                                          GlobalLocators.VV_ARRIVAL_TUG_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Tug Quantity",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_QUANTITY, input_data["Tug Quantity"], "Arrival Tug Quantity", force=True),
                                      GlobalLocators.VV_ARRIVAL_TUG_QUANTITY,
                                      self)
            # run_action_if_key_present(input_data, "Tug Service Provider",
            #                           lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider"], "Arrival Tug Service Provider", force=True),
            #                           GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER,
            #                           self)
            if "Tug Service Provider" in input_data and self.is_visible(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER):
                while self.get_inner_value(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider"]:
                    try:
                        self.click(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Arrival Tug Service Provider", force=True)
                        time.sleep(2)
                        self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider']}')]/..",
                                   input_data["Tug Service Provider"], timeout=10, force=True)
                        time.sleep(5)
                    except:
                        pass
                # self.press(GlobalLocators.VV_ARRIVAL_TUG_SERVICE_PROVIDER, "Enter", "Arrival Tug Service Provider")
            run_action_if_key_present(input_data, "Tug Activity Type",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type"], "Arrival Tug Activity Type", force=True),
                                      GlobalLocators.VV_ARRIVAL_TUG_ACTIVITY_TYPE,
                                      self)
            #################################### PEC HAndling NTD ########################################
            if "PEC" in input_data:
                self.click(GlobalLocators.ARRIVAL_PEC_CHECKBOX, "Arrival PEC Checkbox", force=True)
                self.click(GlobalLocators.ARRIVAL_PEC_DROPDOWN, "Arrival PEC Dropdown", force=True)
            if "PEC Applicant" in input_data:
                self.fill(GlobalLocators.ARRIVAL_PEC_APPLICANT_DROPDOWN, input_data["PEC Applicant"], "Arrival PEC Applicant Dropdown", force=True)
            # if "Mooring Linesmens Ordered" in input_data:
            #     if self.is_visible(GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX) and not self.is_disabled_by_property(GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX):
            if not self.is_visible(GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN):
                run_action_if_key_present(input_data, "Mooring Linesmens Ordered",
                                          lambda: self.click(GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX, "Arrival Mooring Linesmen Checkbox", force=True),
                                          GlobalLocators.ARRIVAL_MOORING_LINESMEN_CHECKBOX,
                                          self)
            run_action_if_key_present(input_data, "Mooring Number of Linesmen",
                                      lambda: self.fill(GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen"], "Arrival Mooring Number of Linesmen", force=True),
                                      GlobalLocators.ARRIVAL_MOORING_NO_LINESMEN,
                                      self)
            run_action_if_key_present(input_data, "Mooring Service Provider",
                                      lambda: self.fill(GlobalLocators.ARRIVAL_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider"], "Arrival Mooring Service Provider", force=True),
                                      GlobalLocators.ARRIVAL_MOORING_SERVICE_PROVIDER,
                                      self)
            # if "Gangway Requested" in input_data:
            #     if self.is_visible(GlobalLocators.ARRIVAL_GANGWAY_REQUESTED) and not self.is_disabled_by_property(GlobalLocators.ARRIVAL_GANGWAY_REQUESTED):
            if not self.is_visible(GlobalLocators.ARRIVAL_GANGWAY_QUANTITY):
                run_action_if_key_present(input_data, "Gangway Requested",
                                          lambda: self.click(GlobalLocators.ARRIVAL_GANGWAY_REQUESTED, "Arrival Gangway Requested", force=True),
                                          GlobalLocators.ARRIVAL_GANGWAY_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Gangway Quantity",
                                      lambda: self.fill(GlobalLocators.ARRIVAL_GANGWAY_QUANTITY, input_data["Gangway Quantity"], "Arrival Gangway Quantity", force=True),
                                      GlobalLocators.ARRIVAL_GANGWAY_QUANTITY,
                                      self)
            #################################### Departure ###############################
            # if "Pilot Requested.1" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.DEPT_VV_PILOT_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_DEPT_PILOT_QUANTITY):
                run_action_if_key_present(input_data, "Pilot Requested.1",
                                          lambda: self.click(GlobalLocators.DEPT_VV_PILOT_REQUESTED, "Departure Pilot Requested Checkbox", force=True),
                                          GlobalLocators.DEPT_VV_PILOT_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Pilot Quantity.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_QUANTITY, input_data["Pilot Quantity.1"], "Departure Pilot Quantity", force=True),
                                      GlobalLocators.VV_DEPT_PILOT_QUANTITY,
                                      self)
            run_action_if_key_present(input_data, "Pilot Boarding.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_BOARDING, input_data["Pilot Boarding.1"], "Departure Pilot Boarding", force=True),
                                      GlobalLocators.VV_DEPT_PILOT_BOARDING,
                                      self)
            run_action_if_key_present(input_data, "Pilot Service Provider.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER, input_data["Pilot Service Provider.1"], "Departure Pilot Service Provider", force=True),
                                      GlobalLocators.VV_DEPT_PILOT_SERVICE_PROVIDER,
                                      self)
            # if "Tug Requested.1" in input_data:
            #     if not self.is_disabled_by_property(GlobalLocators.VV_DEPT_TUG_REQUESTED):
            if not self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                run_action_if_key_present(input_data, "Tug Requested.1",
                                          lambda: self.click(GlobalLocators.VV_DEPT_TUG_REQUESTED, "Departure Tug Requested Checkbox", force=True),
                                          GlobalLocators.VV_DEPT_TUG_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Tug Quantity.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_TUG_QUANTITY, input_data["Tug Quantity.1"], "Departure Tug Quantity", force=True),
                                      GlobalLocators.VV_DEPT_TUG_QUANTITY,
                                      self)
            # run_action_if_key_present(input_data, "Tug Service Provider.1",
            #                           lambda: self.fill(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, input_data["Tug Service Provider.1"], "Departure Tug Service Provider", force=True),
            #                           GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER,
            #                           self)
            if "Tug Service Provider.1" in input_data and self.is_visible(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER):
                while self.get_inner_value(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER) != input_data["Tug Service Provider.1"]:
                    try:
                        self.click(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Departure Tug Service Provider", force=True)
                        time.sleep(2)
                        self.click(f"//li/span[contains(text(),'{input_data['Tug Service Provider.1']}')]/..",
                                   input_data["Tug Service Provider.1"], timeout=10, force=True)
                        time.sleep(5)
                    except:
                        pass
                # self.press(GlobalLocators.VV_DEPT_TUG_SERVICE_PROVIDER, "Enter", "Departure Tug Service Provider")
            run_action_if_key_present(input_data, "Tug Activity Type.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE, input_data["Tug Activity Type.1"], "Departure Tug Activity Type", force=True),
                                      GlobalLocators.VV_DEPT_TUG_ACTIVITY_TYPE,
                                      self)
            #################################### PEC HAndling NTD ########################################
            if "PEC.1" in input_data:
                self.click(GlobalLocators.DEPT_PEC_CHECKBOX, "Departure PEC Checkbox", force=True)
                self.click(GlobalLocators.DEPT_PEC_DROPDOWN, "Departure PEC Dropdown", force=True)
            if "PEC Applicant.1" in input_data:
                self.fill(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, input_data["PEC Applicant.1"], "Departure PEC Applicant Dropdown", force=True)
                self.press(GlobalLocators.DEPT_PEC_APPLICANT_DROPDOWN, "Enter", "Departure PEC Applicant Dropdown")
            # if "Mooring Linesmens Ordered.1" in input_data:
            #     if self.is_visible(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX) and not self.is_disabled_by_property(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX):
            if not self.is_visible(GlobalLocators.DEPT_MOORING_NO_LINESMEN):
                run_action_if_key_present(input_data, "Mooring Linesmens Ordered.1",
                                          lambda: self.click(GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX, "Departure Mooring Linesmen Checkbox", force=True),
                                          GlobalLocators.DEPT_MOORING_LINESMEN_CHECKBOX,
                                          self)
            run_action_if_key_present(input_data, "Mooring Number of Linesmen.1",
                                      lambda: self.fill(GlobalLocators.DEPT_MOORING_NO_LINESMEN, input_data["Mooring Number of Linesmen.1"], "Departure Mooring Number of Linesmen", force=True),
                                      GlobalLocators.DEPT_MOORING_NO_LINESMEN,
                                      self)
            if "Mooring Service Provider.1" in input_data:
                run_action_if_key_present(input_data, "Mooring Service Provider.1",
                                          lambda: self.fill(GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER, input_data["Mooring Service Provider.1"], "Departure Mooring Service Provider", force=True),
                                          GlobalLocators.DEPT_MOORING_SERVICE_PROVIDER,
                                          self)
            # if "Gangway Requested.1" in input_data:
            #     if self.is_visible(GlobalLocators.DEPT_GANGWAY_REQUESTED) and not self.is_disabled_by_property(GlobalLocators.DEPT_GANGWAY_REQUESTED):
            if not self.is_visible(GlobalLocators.DEPT_GANGWAY_QUANTITY):
                run_action_if_key_present(input_data, "Gangway Requested.1",
                                          lambda: self.click(GlobalLocators.DEPT_GANGWAY_REQUESTED, "Departure Gangway Requested Checkbox", force=True),
                                          GlobalLocators.DEPT_GANGWAY_REQUESTED,
                                          self)
            run_action_if_key_present(input_data, "Gangway Quantity.1",
                                      lambda: self.fill(GlobalLocators.DEPT_GANGWAY_QUANTITY, input_data["Gangway Quantity.1"], "Departure Gangway Quantity", force=True),
                                      GlobalLocators.DEPT_GANGWAY_QUANTITY,
                                      self)
            if "Windage" in input_data:
                if not self.is_visible(GlobalLocators.MAX_DEPARTURE_WINDAGE):
                    self.click(GlobalLocators.WINDAGE_CHECKBOX, "Windage Checkbox", force=True)
                self.fill(GlobalLocators.MAX_ARRIVAL_WINDAGE, input_data["Maximum Arrival Windage"], "Maximum Arrival Windage", force=True)
                self.fill(GlobalLocators.MAX_DEPARTURE_WINDAGE, input_data["Maximum Departure Windage"], "Maximum Departure Windage", force=True)
            self.click(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            if self.is_visible(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]"):
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save Button", timeout=5000, force=True)
            else:
                self.click(f"({GlobalLocators.VV_STOPS_SAVE_BTN})[1]", "Save Button", force=True)
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Save Confirmation")
            try:
                if self.is_visible(GlobalLocators.VV_ETAB_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAP_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "ETAB Update Confirmation Save")
                    self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Save Confirmation")
            except:
                pass

    def add_stop(self):
        with allure.step("Adding New Stop"):
            try:
                time.sleep(10)
                if self.is_visible(GlobalLocators.VV_COLLAPSE_STOPS):
                    self.click(GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stops", timeout=5000)
                    time.sleep(10)
            except:
                pass
            self.click(GlobalLocators.ADD_STOP, "Add Stop", force=True)
            time.sleep(10)

    def vessel_visit_data_storage(self):
        with allure.step("Storing Vessel Visit Data in Runtime Store"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(f"({GlobalLocators.VV_GENERAL_TAB})[1]", "General Tab")
            vv_title_bar = self.get_text(GlobalLocators.VV_TITLE)
            vessel_name_ref = (vv_title_bar.replace("Vessel Visit Request: ", "").replace(" (Ref ", ",")
                               .replace(") ", "").replace("directions_boat", "").replace("\n", "")).split(",")
            self.runtime_store.set(["Vessel Visit Details", "Vessel Name"], vessel_name_ref[0])
            self.runtime_store.set(["Vessel Visit Details", "ReferenceID"], vessel_name_ref[1])

    def submit_vessel(self):
        with allure.step("Submitting Vessel Visit"):
            self.click(GlobalLocators.VV_FINAL_SUBMIT, "Submit Vessel Visit")
            start_time = time.time()
            while not self.is_visible(GlobalLocators.VV_CREATION_VALIDATION):
                end_time = time.time()
                if end_time - start_time > 15:
                    self.bot.test_fail("Failed to Create Vessel Visit through PCS")
                    return False
            return True

    def search_vessel_visit(self, input_data):
        with allure.step("Searching Vessel Visit"):
            self.fill(GlobalLocators.VESSEL_VISIT_SEARCH, input_data["ReferenceID"], "Search Vessel Visit")
            time.sleep(5)
            vv_info = self.get_text(GlobalLocators.VESSEL_VISIT_SELECT)
            self.click(GlobalLocators.VESSEL_VISIT_SELECT+f"/td[text()='{input_data['ReferenceID']}']", f"Selecting Vessel: {input_data['Vessel Name']}"
                                                 f" ({input_data['ReferenceID']})")
            if input_data["Vessel Name"].lower() in vv_info.lower():
                return True
            else:
                return False

    def approve_vessel_visit(self):
        with allure.step("Approving Vessel Visit"):
            self.click(f"({GlobalLocators.VV_GENERAL_TAB})[1]", "General Tab")
            self.click(f"({GlobalLocators.VV_EDIT_BUTTONS}[1])", "Edit Button")
            self.click(f"({GlobalLocators.VV_STATUSES})[1]", "Status", force=True)
            time.sleep(2)
            self.click(GlobalLocators.VV_STATUS_APPROVED, "Approved", force=True)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button", force=True)
            self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Save Confirmation", force=True)
            time.sleep(5)
            try:
                if self.is_visible(GlobalLocators.VV_APPROVE_VV_STOP):
                    self.click(GlobalLocators.VV_APPROVE_VV_STOP, "Approve Vessel Visit and Vessel Stop")
            except:
                pass

    def vessel_visit_approval_verification(self, input_data):
        with allure.step("Verifying Vessel Visit Approval"):
            self.fill(GlobalLocators.VESSEL_VISIT_SEARCH, input_data["ReferenceID"], "Search Vessel Visit")
            time.sleep(5)
            row_data = self.get_text(GlobalLocators.VESSEL_VISIT_SELECT)
            if "approved" in row_data.lower():
                self.runtime_store.set(["Vessel Visit Details", "Visit Status"], "Approved")
                return True
            else:
                return False

    def create_vessel_visit_from_data(self, page: Page, vessel_visit_data, vessel=None):
        """Create and submit a Vessel Visit (single 'Stop' or multi 'Stops' variant); returns submit result."""
        with allure.step("Create Vessel Visit from Variant Data"):
            self.runtime_store.update(vessel_visit_data)
            self.create_new_vessel_visit(page, vessel_visit_data["General"], vessel)
            if "Stops" in vessel_visit_data:
                for stop in get_stops_info(vessel_visit_data):
                    data_path = ["Stops", stop]
                    stop_data = vessel_visit_data["Stops"][stop]
                    if stop == "Stop 1":
                        self.first_stop(page, stop_data, data_path)
                    else:
                        self.add_stop()
                        if stop_data["Terminal/Anchorage Area/Area"] == "Tauranga Port":
                            self.berth_stop(page, stop_data, data_path)
                        else:
                            self.anchorage_stops(page, stop_data, data_path)
            else:
                self.first_stop(page, vessel_visit_data["Stop"], ["Stop"])
            self.vessel_visit_data_storage()
            return self.submit_vessel()

    def search_and_approve_vessel_visit(self, vessel_visit_details):
        """Search the visit in PMIS, approve it and validate the search and approval."""
        with allure.step("Search and Approve Vessel Visit"):
            self.navigating_vessel_visit_page()
            self.bot.validate_equals(actual=self.search_vessel_visit(vessel_visit_details),
                                     action="Search Vessel Visit",
                                     expected=True)
            self.approve_vessel_visit()
            self.navigating_vessel_visit_page()
            self.bot.validate_equals(actual=self.vessel_visit_approval_verification(vessel_visit_details),
                                     action="Approved Vessel Visit",
                                     expected=True)

    def vessel_visit_assign_pilot_order(self, page:Page, data_path_namespace):
        with allure.step("Completing Pilot Order"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            vessel_visit_data = self.runtime_store.read(data_path_namespace)
            if self.is_visible(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
            ui_stops = page.locator("//tr" + GlobalLocators.VV_EXPAND_STOPS + "/../..").all()
            stops_count = get_stops_info(vessel_visit_data)
            for i in range(len(ui_stops)):
                with allure.step(f"Completing Pilot Order Stop {i + 1}"):
                    if self.is_visible(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS):
                        self.click(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{i + 1}")
                    time.sleep(2)
                    self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
                    time.sleep(5)
                    self.click(GlobalLocators.VV_ARRIVAL_PILOT_ORDER, "Pilot Order Tab")
                    time.sleep(5)
                    if self.is_visible(GlobalLocators.VV_PILOT_ORDER_CARD):
                        self.click(f"({GlobalLocators.VV_EDIT_PILOT_ORDER})[1]", "Edit Pilot Order")
                        time.sleep(5)
                        self.click(f"({GlobalLocators.VV_PILOT_ASSIGN_FIELD})[1]", "Pilot Assign Field", force=True)
                        pilot_name = random.choice(page.locator(GlobalLocators.VV_PILOT_SELECT).all())
                        pilot_name_text = pilot_name.inner_text()
                        if len(stops_count) == 0:
                            self.runtime_store.set(["Stop", "Arrival Pilot Name"], pilot_name_text)
                        else:
                            self.runtime_store.set(["Stops", stops_count[i], "Arrival Pilot Name"], pilot_name_text)
                        pilot_name.click()
                        self.click(GlobalLocators.VV_PILOT_ORDER_SAVE_BTN, "Save Button", force=True)
                        time.sleep(5)

    def vessel_visit_delete_pilot_order(self, page:Page, data_path_namespace):
        with allure.step("Delete/Withdraw Pilot Order"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            vessel_visit_data = self.runtime_store.read(data_path_namespace)
            if self.is_visible(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
            ui_stops = page.locator("//tr" + GlobalLocators.VV_EXPAND_STOPS + "/../..").all()
            stops_count = get_stops_info(vessel_visit_data)
            for i in range(len(ui_stops)):
                with allure.step(f"Completing Stop {i + 1}"):
                    if self.is_visible(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS):
                        self.click(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{i + 1}")
                    time.sleep(2)
                    self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
                    time.sleep(5)
                    self.click(GlobalLocators.VV_ARRIVAL_PILOT_ORDER, "Pilot Order Tab")
                    time.sleep(5)
                    if self.is_visible(GlobalLocators.VV_PILOT_ORDER_CARD):
                        if self.is_visible(GlobalLocators.VV_DELETE_PILOT_ORDER):
                            self.click(GlobalLocators.VV_DELETE_PILOT_ORDER, "Delete Pilot Order")
                            self.click(GlobalLocators.VV_DELETE_PILOT_ORDER_CONFIRMATION, "Delete Pilot Order Confirmation")
                            time.sleep(10)
                            page.wait_for_load_state("networkidle")
                        elif self.is_visible(f"({GlobalLocators.VV_EDIT_PILOT_ORDER})[1]"):
                            self.click(f"({GlobalLocators.VV_EDIT_PILOT_ORDER})[1]", "Edit Pilot Order")
                            if self.is_visible(GlobalLocators.VV_CLEAR_PILOT_ASSIGN_FIELD):
                                time.sleep(5)
                                self.click(GlobalLocators.VV_CLEAR_PILOT_ASSIGN_FIELD, "Clear Pilot Assign Field")
                            self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", "Actual Start Date",force=True)
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", key="Control+A",description="Actual Start Date")
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", key="Backspace",description="Actual Start Date")
                            self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", "Actual Start Time",force=True)
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", key="Control+A",description="Actual Start Time")
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", key="Backspace",description="Actual Start Time")
                            self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", "Actual End Date",force=True)
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", key="Control+A",description="Actual End Date")
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", key="Backspace",description="Actual End Date")
                            self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", "Actual End Time",force=True)
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", key="Control+A",description="Actual End Time")
                            self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", key="Backspace",description="Actual End Time")
                            self.click(GlobalLocators.VV_PILOT_JOB_STATUS, "Pilot Job Status", force=True)
                            time.sleep(2)
                            self.click(GlobalLocators.VV_PILOT_JOB_STATUS_WITHDRAWN, "Pilot Job Status Withdrawn")
                            self.click(GlobalLocators.VV_PILOT_ORDER_SAVE_BTN, "Save Button", force=True)
                            time.sleep(5)

    def vessel_visit_assign_tug_order(self, page:Page, data_path_namespace):
        with allure.step("Completing Tug Order"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            vessel_visit_data = self.runtime_store.read(data_path_namespace)
            if self.is_visible(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
            ui_stops = page.locator("//tr" + GlobalLocators.VV_EXPAND_STOPS + "/../..").all()
            stops_count = get_stops_info(vessel_visit_data)
            for i in range(len(ui_stops)):
                with allure.step(f"Completing Tug Order Stop {i + 1}"):
                    if self.is_visible(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS):
                        self.click(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{i + 1}")
                    time.sleep(2)
                    self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
                    time.sleep(5)
                    self.click(GlobalLocators.VV_ARRIVAL_TUG_ORDER, "Tug Order Tab")
                    time.sleep(10)
                    previous_tug = ""
                    if self.is_visible(GlobalLocators.VV_EDIT_TUG_ORDER):
                        self.click(GlobalLocators.VV_EDIT_TUG_ORDER, "Edit Tug Order")
                        tug_order_count = page.locator(GlobalLocators.VV_TUG_ORDER_CARD).all()
                        for t in range(len(tug_order_count)):
                            with allure.step(f"Assigning Tug Order for {tug_order_count[t].text_content()}"):
                                self.click(f"({GlobalLocators.VV_TUG_ASSIGN_FIELD})[{t+1}]", "Tug Assign Field", force=True)
                                time.sleep(2)
                                tug_options = [
                                    tug for tug in page.locator(GlobalLocators.VV_TUG_SELECT).all()
                                    if tug.text_content().strip() != previous_tug
                                ]
                                tug_name = random.choice(tug_options)
                                tug_name_text = tug_name.inner_text()
                                if len(stops_count) == 0:
                                    self.runtime_store.set(["Stop", "Arrival Tug Name"], tug_name_text)
                                else:
                                    self.runtime_store.set(["Stops", stops_count[i], "Arrival Tug Name"],
                                                           tug_name_text)
                                tug_name.click()
                                previous_tug = tug_name_text
                        self.click(GlobalLocators.VV_TUG_ORDER_SAVE_BTN, "Save Tug Order", force=True)

    def vessel_visit_delete_tug_order(self, page:Page, data_path_namespace):
            with allure.step("Delete/Cancelled Tug Order"):
                self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
                time.sleep(5)
                vessel_visit_data = self.runtime_store.read(data_path_namespace)
                if self.is_visible(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS):
                    self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
                ui_stops = page.locator("//tr" + GlobalLocators.VV_EXPAND_STOPS + "/../..").all()
                for i in range(len(ui_stops)):
                    with allure.step(f"Deleting Tug Order Stop {i + 1}"):
                        if self.is_visible(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS):
                            self.click(f"//tr[{i + 1}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{i + 1}")
                        time.sleep(2)
                        self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
                        time.sleep(5)
                        self.click(GlobalLocators.VV_ARRIVAL_TUG_ORDER, "Tug Order Tab")
                        time.sleep(10)
                        if self.is_visible(GlobalLocators.VV_EDIT_TUG_ORDER):
                            self.click(GlobalLocators.VV_EDIT_TUG_ORDER, "Edit Tug Order")
                            tug_order_count = page.locator(GlobalLocators.VV_TUG_ORDER_CARD).all()
                            for t in range(len(tug_order_count)):
                                with allure.step(f"Assigning Tug Order for {tug_order_count[t].text_content()}"):
                                    self.click(f"({GlobalLocators.VV_TUG_STATUS})[{t+1}]", "Tug Status Field")
                                    time.sleep(2)
                                    self.click(GlobalLocators.VV_TUG_STATUS_CANCELLED, "Tug Status Cancelled")
                            self.click(GlobalLocators.VV_TUG_ORDER_SAVE_BTN, "Save Tug Order", force=True)

    def navigating_stops_arrival(self, stop_number):
        with allure.step("Navigating to Stops > Arrival"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            if self.is_visible(f"//tr"+ GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
            if self.is_visible(f"//tr[{stop_number}]" + GlobalLocators.VV_EXPAND_STOPS):
                self.click(f"//tr[{stop_number}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{stop_number}")
            time.sleep(2)
            self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")

    def navigating_stops_departure(self, stop_number):
        with allure.step("Navigating to Stops > Departure"):
            # if not self.is_visible(f"//tr[{stop_number}]" + GlobalLocators.VV_EXPAND_STOPS):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            if self.is_visible(f"//tr"+ GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr" + GlobalLocators.VV_COLLAPSE_STOPS, "Collapse Stop")
            if self.is_visible(f"//tr[{stop_number}]" + GlobalLocators.VV_EXPAND_STOPS):
                self.click(f"//tr[{stop_number}]" + GlobalLocators.VV_EXPAND_STOPS, f"Expand Stop{stop_number}")
            time.sleep(2)
            self.click(GlobalLocators.VV_STOPS_DEPARTURE, "Stops > Departure")

    def complete_calling_points(self, movement_type):
        with allure.step("Completing Calling Points"):
            if movement_type == "departure":
                self.click(f"({GlobalLocators.VV_ADD_CALLING_POINTS})[2]", "Calling in Points")
            else:
                self.click(f"({GlobalLocators.VV_ADD_CALLING_POINTS})[1]", "Calling in Points")
            points = [2, 4, 6, 8, 10, 12, 14, 16, 18]
            for point in points:
                if self.is_visible(f"({GlobalLocators.VV_CALLING_POINTS_TIMER})[{point}]"):
                    self.click(f"({GlobalLocators.VV_CALLING_POINTS_TIMER})[{point}]", f"Calling Points in Timer {point}", force=True)
                else:
                    pass
            self.click(GlobalLocators.VV_SAVE_CALLING_POINTS, "Save Calling in Points", force=True)
            time.sleep(5)

    def navigating_vessel_movement(self, page:Page):
        time.sleep(10)
        if self.is_visible(GlobalLocators.VV_BERTH_ARRIVAL, timeout=10):
            with allure.step("Navigating to Berth Arrival"):
                self.click(GlobalLocators.VV_BERTH_ARRIVAL, "Berth Arrival")
        elif self.is_visible(GlobalLocators.VV_INWARD_MOVEMENT, timeout=10):
            with allure.step("Navigating to Inward Movement"):
                self.click(GlobalLocators.VV_INWARD_MOVEMENT, "Inward Movement")
        elif self.is_visible(GlobalLocators.VV_BERTH_MOVEMENT, timeout=10):
            with allure.step("Navigating to Berth Movement"):
                self.click(GlobalLocators.VV_BERTH_MOVEMENT, "Berth Movement")
        elif self.is_visible(GlobalLocators.VV_ANCHORAGE_ARRIVAL, timeout=10):
            with allure.step("Navigating to Anchorage Arrival"):
                self.click(GlobalLocators.VV_ANCHORAGE_ARRIVAL, "Anchorage Arrival")
        elif self.is_visible(GlobalLocators.VV_ANCHORAGE_SAILING, timeout=10):
            with allure.step("Navigating to Anchorage Sailing"):
                self.click(GlobalLocators.VV_ANCHORAGE_SAILING, "Anchorage Sailing")
        elif self.is_visible(GlobalLocators.VV_BERTH_SAILING, timeout=10):
            with allure.step("Navigating to Berth Sailing"):
                self.click(GlobalLocators.VV_BERTH_SAILING, "Berth Sailing")
        elif self.is_visible(GlobalLocators.VV_ANCHORAGE_MOVEMENT, timeout=10):
            with allure.step("Navigating to Anchorage Movement"):
                self.click(GlobalLocators.VV_ANCHORAGE_MOVEMENT, "Anchorage Movement")
        else:
            with allure.step("Navigating to Outward Movement"):
                self.click(GlobalLocators.VV_OUTWARD_MOVEMENT, "Outward Movement")
        time.sleep(2)

    def complete_pilot_order(self, page:Page, movement_type, stop):
        with allure.step(f"Completing Pilot Order for {stop}"):
            if movement_type == "departure":
                self.click(GlobalLocators.VV_DEPARTURE_PILOT_ORDER, "Pilot Order Tab")
                time.sleep(5)
            else:
                self.click(GlobalLocators.VV_ARRIVAL_PILOT_ORDER, "Pilot Order Tab")
                time.sleep(5)
            if self.is_visible(GlobalLocators.VV_PILOT_ORDER_CARD):
                self.click(f"({GlobalLocators.VV_EDIT_PILOT_ORDER})[1]", "Edit Pilot Order")
                start_date = self.get_inner_value(GlobalLocators.VV_PILOT_ORDER_PLANNED_START_DATE).replace("/", "")
                start_time = self.get_inner_value(GlobalLocators.VV_PILOT_ORDER_PLANNED_START_TIME).replace(":", "")
                self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", "Actual Start Date", force=True)
                self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", key="Control+A",description="Actual Start Date")
                self.press_sequentially(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_DATE})[1]", "Actual Start Date",text=start_date)
                self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", "Actual Start Time", force=True)
                self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", key="Control+A",description="Actual Start Time")
                self.press_sequentially(f"({GlobalLocators.VV_PILOT_ORDER_ACT_START_TIME})[1]", "Actual Start Time",text=start_time)
                end_date = self.get_inner_value(GlobalLocators.VV_PILOT_ORDER_PLANNED_END_DATE).replace("/", "")
                end_time = self.get_inner_value(GlobalLocators.VV_PILOT_ORDER_PLANNED_END_TIME).replace(":", "")
                self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", "Actual End Date", force=True)
                self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", key="Control+A",description="Actual End Date")
                self.press_sequentially(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_DATE})[1]", "Actual End Date",text=end_date)
                self.dblclick(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", "Actual End Time", force=True)
                self.press(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", key="Control+A",description="Actual End Time")
                self.press_sequentially(f"({GlobalLocators.VV_PILOT_ORDER_ACT_END_TIME})[1]", "Actual End Time",text=end_time)
                time.sleep(5)
                self.click(f"({GlobalLocators.VV_PILOT_ASSIGN_FIELD})[1]", "Pilot Assign Field", force=True)
                time.sleep(5)
                pilot_name = random.choice(page.locator(GlobalLocators.VV_PILOT_SELECT).all())
                pilot_name_text = pilot_name.inner_text()
                if movement_type == "departure":
                    if stop == "Stop":
                        self.runtime_store.set(["Stop", "Departure Pilot Name"], pilot_name_text)
                    else:
                        self.runtime_store.set(["Stops", stop, "Departure Pilot Name"], pilot_name_text)
                else:
                    if stop == "Stop":
                        self.runtime_store.set(["Stop", "Arrival Pilot Name"], pilot_name_text)
                    else:
                        self.runtime_store.set(["Stops", stop, "Arrival Pilot Name"], pilot_name_text)
                pilot_name.click()
                time.sleep(2)
                self.click(GlobalLocators.VV_PILOT_JOB_STATUS, "Pilot Job Status", force=True)
                time.sleep(2)
                self.click(GlobalLocators.VV_PILOT_JOB_STATUS_COMPLETED, "Pilot Job Status Completed")
                self.click(f"({GlobalLocators.VV_PILOT_ORDER_SAVE_BTN})[1]", "Save Button", force=True)
                time.sleep(10)

    def complete_movement(self, page:Page, stop_number):
        with allure.step(f"Completing Movement for Stop {stop_number}"):
            time.sleep(5)
            page.wait_for_load_state("networkidle")
            self.is_visible(GlobalLocators.VV_COMPLETE_MOVEMENT, timeout=20)
            if self.is_visible(GlobalLocators.VV_COMPLETE_MOVEMENT, timeout=5):
                self.click(GlobalLocators.VV_COMPLETE_MOVEMENT, "Complete Movement", force=True)
            vessel_movement_completion = True
            start_time = time.time()
            while not self.is_visible(GlobalLocators.VV_MOVEMENT_COMPLETE_VALIDATION):
                end_time = time.time()
                if end_time - start_time > 20:
                    vessel_movement_completion = False
                    break
            self.bot.validate_equals(actual=vessel_movement_completion,
                                     action="Validation for Departure Movement Completion",
                                     expected=True)
            if self.is_visible(f"//tr[{stop_number}]" + GlobalLocators.VV_COLLAPSE_STOPS):
                self.click(f"//tr[{stop_number}]" + GlobalLocators.VV_COLLAPSE_STOPS, f"Collapse Stop {stop_number}")

    def vessel_visit_completion_verification(self, input_data):
        with allure.step("Verifying Vessel Visit Completion"):
            self.navigating_vessel_visit_page()
            self.fill(GlobalLocators.VESSEL_VISIT_SEARCH, input_data["ReferenceID"], "Search Vessel Visit")
            row_data = self.get_text(GlobalLocators.VESSEL_VISIT_SELECT)
            if "completed" in row_data.lower():
                self.runtime_store.set(["Vessel Visit Details", "Visit Status"], "Completed")
                return True
            else:
                return False

    def vessel_visit_general_change_requests(self, page:Page, input_data):
        with allure.step("Creating Change Requests for Vessel Visit General Tab"):
            self.click(f"({GlobalLocators.VV_GENERAL_TAB})[1]", "General Tab")
            self.click(f"({GlobalLocators.GENERAL_TAB_CHANGE_REQ_BUTTON})[1]", "General Tab")
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_DATE, "ETAP Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE, key="Control+A", description="ETAP Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_DATE, key="Backspace", description="ETAP Date")
            self.type(GlobalLocators.VESSEL_VISIT_ETAP_DATE, description="ETAP Date", value=input_data["ETAP"]["date"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAP_TIME, "ETAP Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAP_TIME, key="Control+A", description="ETAP Time")
            self.type(GlobalLocators.VESSEL_VISIT_ETAP_TIME, description="ETAP Time", value=input_data["ETAP"]["time"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAD_DATE, "ETDB Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_DATE, key="Control+A", description="ETDB Date")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_DATE, key="Backspace", description="ETDB Date")
            self.type(GlobalLocators.VESSEL_VISIT_ETAD_DATE, description="ETDB Date", value=input_data["ETDB"]["date"])
            self.dblclick(GlobalLocators.VESSEL_VISIT_ETAD_TIME, "ETDB Time")
            self.press(GlobalLocators.VESSEL_VISIT_ETAD_TIME, key="Control+A", description="ETDB Time")
            self.type(GlobalLocators.VESSEL_VISIT_ETAD_TIME, description="ETDB Time", value=input_data["ETDB"]["time"])
            self.fill(GlobalLocators.VV_VESSEL_SEARCH, "CAROLINE", "Vessel Search")
            time.sleep(5)
            vessel_options = [
                vessel for vessel in page.locator(GlobalLocators.VESSEL_SELECT_OPTIONS).all()
                if input_data["Vessel Name"] in vessel.text_content().strip()
            ]
            vessel_name = random.choice(vessel_options)
            vessel_name_text = vessel_name.inner_text()
            self.runtime_store.set(["Change Requests","General", "Vessel Name"], vessel_name_text)
            vessel_name.click()
            self.fill(GlobalLocators.VV_LAST_PORT, fake_values.generate_letter(), "Last Port of Call")
            time.sleep(5)
            last_port = random.choice(page.locator(GlobalLocators.VV_PORT_SELECT).all())
            self.runtime_store.set(["Change Requests","General", "Last Port of Call"], last_port.inner_text())
            last_port.click()
            self.fill(GlobalLocators.VV_NEXT_PORT, fake_values.generate_letter(), "Next Port of Call")
            time.sleep(5)
            next_port = random.choice(page.locator(GlobalLocators.VV_PORT_SELECT).all())
            self.runtime_store.set(["Change Requests","General", "Next Port of Call"], next_port.inner_text())
            next_port.click()
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Acknowledgement Dialog Box")

    def vessel_visit_pob_change_requests(self, page:Page, input_data):
        with allure.step("Creating Change Requests for Vessel Visit Stops > POB Tab"):
            time.sleep(5)
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            self.click(GlobalLocators.VV_POB_TAB, "Stops > POB Tab")
            self.click(GlobalLocators.POB_CHANGE_REQ_BUTTON, "Change Request Button at POB Tab")
            pob_table_headers = page.locator(GlobalLocators.POB_TABLE_HEAD).all_text_contents()
            pob_table_input_fields = page.locator(GlobalLocators.POB_TABLE_INPUT_FIELDS).all()
            for i in range(len(pob_table_headers)):
                if "passengers on arrival" in pob_table_headers[i].lower():
                    with allure.step(f"Passengers on Arrival: {input_data['Passengers on Arrival']}"):
                        pob_table_input_fields[i].fill(input_data["Passengers on Arrival"])
                elif "passengers on departure" in pob_table_headers[i].lower():
                    with allure.step(f"Passengers on Departure: {input_data['Passengers on Departure']}"):
                        pob_table_input_fields[i].fill(input_data["Passengers on Departure"])
                elif "crew on arrival" in pob_table_headers[i].lower():
                    with allure.step(f"Crew on Arrival: {input_data['Crew on Arrival']}"):
                        pob_table_input_fields[i].fill(input_data["Crew on Arrival"])
                elif "crew on departure" in pob_table_headers[i].lower():
                    with allure.step(f"Crew on Departure: {input_data['Crew on Departure']}"):
                        pob_table_input_fields[i].fill(input_data["Crew on Departure"])
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(GlobalLocators.POB_CHANGE_REQ_SAVE_BUTTON, "Save POB Change Request", force=True)
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Acknowledgement Dialog Box")

    def vessel_visit_cargo_change_requests(self, page:Page, input_data):
        with allure.step("Creating Change Requests for Vessel Visit Stops > Cargo Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VV_CARGO_TAB, "Stops > Cargo Tab")
            self.click(GlobalLocators.CARGO_CHANGE_REQ_BUTTON, "Create Change Request on the Cargo Tab")
            self.click(GlobalLocators.ADD_CARGO_BUTTON, "Add Cargo")
            cargo_table_headers = page.locator(GlobalLocators.CARGO_TABLE_HEAD).all_text_contents()
            cargo_table_input_fields = page.locator(GlobalLocators.CARGO_TABLE_INPUT_FIELDS).all()
            for i in range(len(cargo_table_headers)):
                if "cargo" in cargo_table_headers[i].lower():
                    with allure.step("Selecting Cargo"):
                        cargo_table_input_fields[0].click()
                        time.sleep(5)
                        cargo = random.choice(page.locator(GlobalLocators.CARGO_LIST).all())
                        self.runtime_store.set(["Change Requests","Stops", "Cargo", "Cargo"], cargo.inner_text())
                        cargo.click()
                elif "discharge" in cargo_table_headers[i].lower():
                    with allure.step(f"Discharge: {input_data['Discharge']}"):
                        cargo_table_input_fields[2].fill(input_data["Discharge"],force=True)
                elif "load" in cargo_table_headers[i].lower():
                    with allure.step(f"Load: {input_data['Load']}"):
                        cargo_table_input_fields[3].fill(input_data["Load"],force=True)
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(GlobalLocators.CARGO_CHANGE_REQ_SAVE_BUTTON, "Save Cargo Change Request")
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Acknowledgement Dialog Box")

    def vessel_visit_anchorage_stops_general_change_requests(self, page, input_data):
        with allure.step("Creating Change Requests for Vessel Visit Anchorage Stops > General Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_BUTTON, "Create Change Request on the Stops General Tab")
            self.click(GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT, "Berth/Anchorage", force=True)
            anchor_number = [
                anchor for anchor in page.locator(GlobalLocators.VV_SELECT_ANCHOR).all()
                if anchor.text_content().strip() != self.runtime_store.get(["Stop","Berth/Anchorage"],namespace="test_Change_Requests")
            ]
            anchor_select = random.choice(anchor_number)
            self.runtime_store.set(["Change Requests","Stops","Anchorage Stop","Berth/Anchorage"], anchor_select.inner_text())
            anchor_select.click()
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            self.press(GlobalLocators.VV_PURPOSE, "Backspace", "Purpose")
            time.sleep(2)
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            time.sleep(2)
            self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", text=input_data["ETA"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", text=input_data["ETA"]["time"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", text=input_data["ETD"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", text=input_data["ETD"]["time"])
            run_action_if_key_present(input_data, "Draught Forward",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Mid",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_MID, f"{input_data['Draught Mid']}", "Arrival Draught Mid",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_MID,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                      self)
            run_action_if_key_present(input_data, "Air Draught",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_AIR_DRAFT, f"{input_data['Air Draught']}", "Arrival Air Draught",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_AIR_DRAFT,
                                      self)
            run_action_if_key_present(input_data, "Actual Displacement",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT,
                                                        f"{input_data['Actual Displacement']}", "Arrival Actual Displacement", force=True),
                                      GlobalLocators.VV_ARRIVAL_ACTUAL_DISPLACEMENT,
                                      self)
            if "Loaded Status" in input_data:
                if self.is_visible(GlobalLocators.ARRIVAL_VV_LOADED_STATUS):
                    self.click(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Arrival Loaded Status")
                    self.fill(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, input_data["Loaded Status"], "Arrival Loaded Status")
                    self.press(GlobalLocators.ARRIVAL_VV_LOADED_STATUS, "Enter", "Arrival Loaded Status")
            run_action_if_key_present(input_data, "Draught Forward.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Mid.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_MID, f"{input_data['Draught Mid.1']}", "Departure Draught Mid",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_MID,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_AFT,
                                      self)
            run_action_if_key_present(input_data, "Air Draught.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_AIR_DRAFT, f"{input_data['Air Draught.1']}", "Departure Air Draught",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_AIR_DRAFT,
                                      self)
            run_action_if_key_present(input_data, "Actual Displacement.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT,
                                                        f"{input_data['Actual Displacement.1']}", "Departure Actual Displacement", force=True),
                                      GlobalLocators.VV_DEPT_ACTUAL_DISPLACEMENT,
                                      self)
            if "Loaded Status.1" in input_data:
                if self.is_visible(GlobalLocators.DEPT_VV_LOADED_STATUS):
                    self.click(GlobalLocators.DEPT_VV_LOADED_STATUS, "Departure Loaded Status")
                    self.fill(GlobalLocators.DEPT_VV_LOADED_STATUS, input_data["Loaded Status.1"], "Departure Loaded Status")
                    self.press(GlobalLocators.DEPT_VV_LOADED_STATUS, "Enter", "Departure Loaded Status")
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_SAVE_BUTTON, "Save Cargo Change Request")
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Reason Dialog Box")

    def vessel_visit_berth_stops_general_change_requests(self, page:Page, input_data):
        with allure.step("Creating Change Requests for Vessel Visit Berth Stops > General Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_BUTTON, "Create Change Request on the Stops General Tab")
            self.click(GlobalLocators.VV_TERMINAL_LOCATION, "Terminal / Anchorage Area / Area", force=True)
            self.click(GlobalLocators.VV_TERMINAL_LOCATION_PORT, "Tauranga Port")
            time.sleep(5)
            self.click(f"({GlobalLocators.VV_PRIMARY_BERTH_ANC_SELECT})[1]", "Berth/Anchorage", force=True)
            time.sleep(2)
            try:
                berth_options = [
                    berth for berth in page.locator(GlobalLocators.VV_BERTH_AVL_ASSIGN).all()
                    if berth.text_content().strip() != "Berth 5B"
                ]
                berth_number = random.choice(berth_options)
                berth_number_text = berth_number.inner_text()
                self.runtime_store.set(["Change Requests", "Stops", "Berth Stop", "Berth/Anchorage"], berth_number_text)
                berth_number.click()
            except:
                berth_options = [
                    berth for berth in page.locator(GlobalLocators.VV_BERTH_UNAVL_ASSIGN).all()
                    if berth.text_content().strip() != "Berth 5B"
                ]
                berth_number = random.choice(berth_options)
                berth_number_text = berth_number.inner_text()
                self.runtime_store.set(["Change Requests", "Stops", "Berth Stop", "Berth/Anchorage"], berth_number_text)
                berth_number.click()
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            self.press(GlobalLocators.VV_PURPOSE, "Backspace", "Purpose")
            time.sleep(2)
            self.click(GlobalLocators.VV_PURPOSE, "Purpose", force=True)
            time.sleep(2)
            self.click(f"//li/span[contains(text(), '{input_data['Purpose']}')]", input_data["Purpose"], force=True)
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", "ETA Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Control+A", description="ETA Date")
            self.press(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", key="Backspace", description="ETA Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_DATE})[1]", text=input_data["ETA"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", "ETA Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", key="Control+A", description="ETA Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETA_TIME})[1]", text=input_data["ETA"]["time"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", "ETD Date", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Control+A", description="ETD Date")
            self.press(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", key="Backspace", description="ETD Date")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_DATE})[1]", text=input_data["ETD"]["date"])
            self.dblclick(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", "ETD Time", force=True)
            self.press(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", key="Control+A", description="ETD Time")
            self.press_sequentially(f"({GlobalLocators.VV_STOP_ETD_TIME})[1]", text=input_data["ETD"]["time"])
            run_action_if_key_present(input_data, "Draught Forward",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, f"{input_data['Draught Forward']}", "Arrival Draught Forward",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft",
                                      lambda: self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, f"{input_data['Draught Aft']}", "Arrival Draught Aft",
                                                        force=True),
                                      GlobalLocators.VV_ARRIVAL_DRAFT_AFT,
                                      self)
            self.click(GlobalLocators.VV_VESSEL_ORIENTATION, "Vessel Orientation", force=True)
            self.fill(GlobalLocators.VV_VESSEL_ORIENTATION, input_data["Vessel Orientation"], "Vessel Orientation", force=True)
            self.press(GlobalLocators.VV_VESSEL_ORIENTATION, "Enter", "Vessel Orientation")
            run_action_if_key_present(input_data, "Draught Forward.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, f"{input_data['Draught Forward.1']}", "Departure Draught Forward",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_FWD,
                                      self)
            run_action_if_key_present(input_data, "Draught Aft.1",
                                      lambda: self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, f"{input_data['Draught Aft.1']}", "Departure Draught Aft",
                                                        force=True),
                                      GlobalLocators.VV_DEPT_DRAFT_AFT,
                                      self)
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_SAVE_BUTTON, "Save Stops General Change Request")
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Reason Dialog Box")

    def admin_vessel_visit_general_change_request_accept(self, page:Page, input_data):
        with allure.step("Accepting Change Requests for Vessel Visit General Tab"):
            self.click(f"({GlobalLocators.VV_GENERAL_TAB})[1]", "General Tab")
            self.click(GlobalLocators.VIEW_REQUESTED_CHANGES, "View Requested Changes")
            time.sleep(5)
            change_request_table = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_DATA).all_text_contents()
            change_request_table_new_values = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_NEW_VALUES).all()
            for i in range(len(change_request_table)):
                if "vessel id" in change_request_table[i].lower():
                    self.bot.validate_is_in(member=change_request_table_new_values[i].input_value().lower(),
                                            container=input_data["Vessel Name"].lower(),
                                            action="Validation Change Request for Vessel Name")
                    # validation_flag = False
                    # if change_request_table_new_values[i].input_value().lower() in input_data["Vessel Name"].lower():
                    #     validation_flag = True
                    # self.bot.validate_equals(actual=validation_flag,
                    #                          action="Validation Change Request for Vessel Name",
                    #                          expected=True)
                elif "last port of call" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Last Port of Call",
                                             expected=input_data["Last Port of Call"].lower())
                elif "next port of call" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Next Port of Call",
                                             expected=input_data["Next Port of Call"].lower())
                elif "planned arrival" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Planned Arrival",
                                             expected=format_date_time_display(input_data["ETAP"]))
                elif "planned departure" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Planned Departure",
                                             expected=format_date_time_display(input_data["ETDB"]))
            self.click(GlobalLocators.CHANGE_REQUEST_TABLE_HEAD_CHECKBOX, "Select all Change Requests Checkbox", force=True)
            self.click(GlobalLocators.CHANGE_REQUEST_ACCEPT_BUTTON, "Accept Change Requests")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            try:
                if self.is_visible(GlobalLocators.VV_ETAP_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAB_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "Save ETAB Update Confirmation")
                    self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            except:
                pass

    def admin_vessel_visit_pob_change_request_accept(self, page:Page, input_data):
        with allure.step("Accepting Change Requests for Vessel Visit Stops > POB Tab"):
            time.sleep(5)
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            time.sleep(5)
            self.click(GlobalLocators.VV_POB_TAB, "Stops > POB Tab")
            self.click(GlobalLocators.VIEW_REQUESTED_CHANGES, "View Requested Changes")
            time.sleep(5)
            change_request_table = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_DATA).all_text_contents()
            change_request_table_new_values = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_NEW_VALUES).all()
            for i in range(len(change_request_table)):
                if "passengers on arrival" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Passengers on Arrival",
                                             expected=input_data["Passengers on Arrival"])
                elif "passengers on departure" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Passengers on Departure",
                                             expected=input_data["Passengers on Departure"])
                elif "crew on arrival" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Crew on Arrival",
                                             expected=input_data["Crew on Arrival"])
                elif "crew on departure" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Crew on Departure",
                                             expected=input_data["Crew on Departure"])
            self.click(GlobalLocators.CHANGE_REQUEST_TABLE_HEAD_CHECKBOX, "Select all Change Requests", force=True)
            self.click(GlobalLocators.CHANGE_REQUEST_ACCEPT_BUTTON, "Accept Change Requests")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")

    def admin_vessel_visit_cargo_change_request_accept(self, page:Page, input_data):
        with allure.step("Accepting Change Requests for Vessel Visit Stops > Cargo Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VV_CARGO_TAB, "Stops > Cargo Tab")
            self.click(GlobalLocators.VIEW_REQUESTED_CHANGES, "View Requested Changes")
            time.sleep(5)
            cargo_change_req_data = page.locator(GlobalLocators.CARGO_CHANGE_REQUEST_DATA).all()
            cargo_change_req_head_values = page.locator(GlobalLocators.CARGO_CHANGE_REQUEST_HEAD_VALUES).all_text_contents()
            for i in range(len(cargo_change_req_head_values)-1):
                if "cargo" in cargo_change_req_head_values[i].lower():
                    self.bot.validate_equals(actual=cargo_change_req_data[i].text_content(),
                                             action="Validation Change Request for Cargo",
                                             expected=input_data["Cargo"])
                elif "discharge" in cargo_change_req_head_values[i].lower():
                    self.bot.validate_equals(actual=cargo_change_req_data[i].text_content(),
                                             action="Validation Change Request for Cargo Discharge",
                                             expected=input_data["Discharge"])
                elif "load" in cargo_change_req_head_values[i].lower():
                    self.bot.validate_equals(actual=cargo_change_req_data[i].text_content(),
                                             action="Validation Change Request for Cargo Load",
                                             expected=input_data["Load"])
            self.click(GlobalLocators.CHANGE_REQUEST_ACCEPT_BUTTON, "Accept Change Requests")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")

    def admin_vessel_visit_anchorage_stops_general_change_requests(self, page:Page, input_data):
        with allure.step("Accepting Change Requests for Vessel Visit Anchorage Stops > General Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VIEW_REQUESTED_CHANGES, "View Requested Changes")
            time.sleep(5)
            change_request_table = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_DATA).all_text_contents()
            change_request_table_new_values = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_NEW_VALUES).all()
            for i in range(len(change_request_table)):
                if "planned departure" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Passengers on Arrival",
                                             expected=format_date_time_display(input_data["ETD"]))
                elif "planned arrival" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Passengers on Arrival",
                                             expected=format_date_time_display(input_data["ETA"]))
                elif "berth id" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Berth ID",
                                             expected=input_data["Berth/Anchorage"].lower())
                elif "purpose" in change_request_table[i].lower():
                    candidates = " ".join([
                        change_request_table[i].lower(),
                        change_request_table_new_values[i].input_value().lower(),
                    ])
                    self.bot.validate_is_in(
                        member=input_data["Purpose"].lower(),
                        container=candidates,
                        action="Validation Change Request for Purpose",
                    )
                    # validation_flag = False
                    # if (input_data["Purpose"].lower() in change_request_table[i].lower() or
                    #         input_data["Purpose"].lower() in change_request_table_new_values[i].input_value().lower()):
                    #     validation_flag = True
                    # self.bot.validate_equals(actual=validation_flag,
                    #                          action="Validation Change Request for Purpose",
                    #                          expected=True)
                elif "arrival draught forward" in change_request_table[i].lower():
                    json_data = input_data["Draught Forward"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Forward",
                                             expected=str(json_data))
                elif "arrival draught mid" in change_request_table[i].lower():
                    json_data = input_data["Draught Mid"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Mid",
                                             expected=str(json_data))
                elif "arrival draught aft" in change_request_table[i].lower():
                    json_data = input_data["Draught Aft"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Aft",
                                             expected=str(json_data))
                elif "arrival air draught" in change_request_table[i].lower():
                    json_data = input_data["Air Draught"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Air Draught",
                                             expected=str(json_data))
                elif "arrival max. displacement" in change_request_table[i].lower():
                    json_data = input_data["Actual Displacement"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Actual Displacement",
                                             expected=str(json_data))
                elif "arrival loaded status" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Loaded Status",
                                             expected=input_data["Loaded Status"])
                elif "departure draught forward" in change_request_table[i].lower():
                    json_data = input_data["Draught Forward.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Forward",
                                             expected=str(json_data))
                elif "departure draught mid" in change_request_table[i].lower():
                    json_data = input_data["Draught Mid.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Mid",
                                             expected=str(json_data))
                elif "departure draught aft" in change_request_table[i].lower():
                    json_data = input_data["Draught Aft.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Aft",
                                             expected=str(json_data))
                elif "departure air draught" in change_request_table[i].lower():
                    json_data = input_data["Air Draught.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Air Draught",
                                             expected=str(json_data))
                elif "departure max. displacement" in change_request_table[i].lower():
                    json_data = input_data["Actual Displacement.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Actual Displacement",
                                             expected=str(json_data))
                elif "departure loaded status" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Loaded Status",
                                             expected=input_data["Loaded Status.1"])
            self.click(GlobalLocators.CHANGE_REQUEST_TABLE_HEAD_CHECKBOX, "Select all Change Requests", force=True)
            self.click(GlobalLocators.CHANGE_REQUEST_ACCEPT_BUTTON, "Accept Change Requests")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            try:
                if self.is_visible(GlobalLocators.VV_ETAP_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAB_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "Save ETAB Update Confirmation")
                    self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
                if self.is_visible(GlobalLocators.VV_ETAB_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAP_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "Save ETAB Update Confirmation")
                    time.sleep(2)
                    if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                        self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            except:
                pass

    def admin_vessel_visit_berth_stops_general_change_requests(self, page:Page, input_data):
        with allure.step("Accepting Change Requests for Vessel Visit Berth Stops > General Tab"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VIEW_REQUESTED_CHANGES, "View Requested Changes")
            time.sleep(5)
            change_request_table = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_DATA).all_text_contents()
            change_request_table_new_values = page.locator(GlobalLocators.CHANGE_REQUEST_TABLE_NEW_VALUES).all()
            for i in range(len(change_request_table)):
                if "planned departure" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Planned Departure",
                                             expected=format_date_time_display(input_data["ETD"]))
                elif "planned arrival" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Planned Arrival",
                                             expected=format_date_time_display(input_data["ETA"]))
                elif "berth id" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Berth ID",
                                             expected=input_data["Berth/Anchorage"].lower())
                elif "terminal id" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Terminal ID",
                                             expected=input_data["Terminal/Anchorage Area/Area"].lower())
                elif "vessel orientation" in change_request_table[i].lower():
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value().lower(),
                                             action="Validation Change Request for Vessel Orientation",
                                             expected=input_data["Vessel Orientation"].lower())
                elif "purpose" in change_request_table[i].lower():
                    candidates = " ".join([
                        change_request_table[i].lower(),
                        change_request_table_new_values[i].input_value().lower(),
                    ])
                    self.bot.validate_is_in(
                        member=input_data["Purpose"].lower(),
                        container=candidates,
                        action="Validation Change Request for Purpose",
                    )
                    # validation_flag = False
                    # if (input_data["Purpose"].lower() in change_request_table[i].lower() or
                    #         input_data["Purpose"].lower() in change_request_table_new_values[i].input_value().lower()):
                    #     validation_flag = True
                    # self.bot.validate_equals(actual=validation_flag,
                    #                          action="Validation Change Request for Purpose",
                    #                          expected=True)
                elif "arrival draught forward" in change_request_table[i].lower():
                    json_data = input_data["Draught Forward"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Forward",
                                             expected=str(json_data))
                elif "arrival draught mid" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Draught Mid"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Mid",
                                             expected=value)
                elif "arrival draught aft" in change_request_table[i].lower():
                    json_data = input_data["Draught Aft"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Draught Aft",
                                             expected=str(json_data))
                elif "arrival air draught" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Air Draught"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Air Draught",
                                             expected=value)
                elif "arrival max. displacement" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Actual Displacement"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Actual Displacement",
                                             expected=value)
                elif "arrival loaded status" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Loaded Status"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Arrival Loaded Status",
                                             expected=value)
                elif "departure draught forward" in change_request_table[i].lower():
                    json_data = input_data["Draught Forward.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Forward",
                                             expected=str(json_data))
                elif "departure draught mid" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Draught Mid.1"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Mid",
                                             expected=value)
                elif "departure draught aft" in change_request_table[i].lower():
                    json_data = input_data["Draught Aft.1"]
                    json_data = int(json_data) if json_data == int(json_data) else json_data
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Draught Aft",
                                             expected=str(json_data))
                elif "departure air draught" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Air Draught.1"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Air Draught",
                                             expected=value)
                elif "departure max. displacement" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Actual Displacement.1"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Actual Displacement",
                                             expected=value)
                elif "departure loaded status" in change_request_table[i].lower():
                    try:
                        value = str(input_data["Loaded Status.1"])
                    except:
                        value = ""
                    self.bot.validate_equals(actual=change_request_table_new_values[i].input_value(),
                                             action="Validation Change Request for Departure Loaded Status",
                                             expected=value)
            self.click(GlobalLocators.CHANGE_REQUEST_TABLE_HEAD_CHECKBOX, "Select all Change Requests", force=True)
            self.click(GlobalLocators.CHANGE_REQUEST_ACCEPT_BUTTON, "Accept Change Requests")
            self.click(f"({GlobalLocators.VV_SAVE_BTN})[1]", "Save Button")
            time.sleep(2)
            if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            try:
                if self.is_visible(GlobalLocators.VV_ETAP_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAB_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "Save ETAB Update Confirmation")
                    self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
                if self.is_visible(GlobalLocators.VV_ETAB_UPDATE_CNF):
                    self.click(GlobalLocators.SELECT_ETAP_UPDATE, "Select ETAP Update")
                    self.click(GlobalLocators.VV_ETAB_UPDATE_CNF_SAVE, "Save ETAB Update Confirmation")
                    time.sleep(2)
                    if self.is_visible(GlobalLocators.VV_SAVE_CONFIRMATION):
                        self.click(GlobalLocators.VV_SAVE_CONFIRMATION, "Confirm Save")
            except:
                pass

    def admin_arrival_pilot_check_checklist(self, page:Page, option):
        with allure.step("Arrival Pilot Check Checklist"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
            self.click(GlobalLocators.VV_ARRIVAL_CHECKLIST, "Arrival Checklist")
            if not self.is_disabled_by_property(GlobalLocators.VV_PILOT_CHECK_CHECKLIST_RESET):
                self.click(GlobalLocators.VV_PILOT_CHECK_CHECKLIST_RESET, "Reset Pilot Check Checklist")
            self.click(GlobalLocators.VV_PILOT_CHECK_CHECKLIST_EDIT, "Edit Pilot Check Checklist")
            pilot_checklist = page.locator(GlobalLocators.VV_PILOT_CHECK_CHECKLIST).all_text_contents()
            for checks in pilot_checklist:
                with allure.step(f"{checks}"):
                    if type(option) is list:
                        random.shuffle(option)
                        selected_opt = option[0]
                    else:
                        selected_opt = option
                    if selected_opt == "yes":
                        self.click(f"({GlobalLocators.VV_PILOT_CHECK_CHECKLIST_YES})[{pilot_checklist.index(checks)+1}]", f"{checks} - Yes")
                    else:
                        self.click(f"({GlobalLocators.VV_PILOT_CHECK_CHECKLIST_NO})[{pilot_checklist.index(checks)+1}]", f"{checks} - No")
            self.click(GlobalLocators.VV_PILOT_CHECK_CHECKLIST_COMPLETE, "Complete Pilot Check Checklist")

    def admin_arrival_pco_checklist(self, page:Page, option):
        with allure.step("Arrival PCO Checklist"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VV_STOPS_ARRIVAL, "Stops > Arrival")
            self.click(GlobalLocators.VV_ARRIVAL_CHECKLIST, "Arrival Checklist")
            if not self.is_disabled_by_property(GlobalLocators.VV_PCO_CHECK_CHECKLIST_RESET):
                self.click(GlobalLocators.VV_PCO_CHECK_CHECKLIST_RESET, "Reset PCO Checklist")
            self.click(GlobalLocators.VV_PCO_CHECK_CHECKLIST_EDIT, "Edit PCO Checklist")
            pilot_checklist = page.locator(GlobalLocators.VV_PCO_CHECK_CHECKLIST).all_text_contents()
            for checks in pilot_checklist:
                with allure.step(f"{checks}"):
                    if type(option) is list:
                        random.shuffle(option)
                        selected_opt = option[0]
                    else:
                        selected_opt = option
                    if selected_opt == "yes":
                        self.click(f"({GlobalLocators.VV_PCO_CHECK_CHECKLIST_YES})[{pilot_checklist.index(checks)+1}]", f"{checks} - Yes")
                    else:
                        self.click(f"({GlobalLocators.VV_PCO_CHECK_CHECKLIST_NO})[{pilot_checklist.index(checks)+1}]", f"{checks} - No")
            self.click(GlobalLocators.VV_PCO_CHECK_CHECKLIST_COMPLETE, "Complete PCO Checklist")

    def admin_deficient_equipment_document_upload(self, page:Page, document_path):
        with allure.step("Deficient Equipment Document Upload"):
            self.click(GlobalLocators.VV_DOCUMENTS, "Documents Tab")
            time.sleep(5)
            if self.is_visible(GlobalLocators.VV_DELETE_VIAS_B_DOCUMENT):
                self.click(GlobalLocators.VV_DELETE_VIAS_B_DOCUMENT, "Delete Existing VIAS B Document")
                self.click(GlobalLocators.VV_DOCUMENT_DELETE_CONFIRMATION, "Confirm Delete Existing VIAS B Document")
            self.click(GlobalLocators.VV_DOCUMENT_DROPDOWN, "Document Dropdown")
            self.click(GlobalLocators.VV_DOCUMENT_TYPE_VIAS_B, "Select Document Type: VAIS B")
            page.locator(GlobalLocators.VV_DOCUMENT_SELECT).set_input_files(document_path)
            self.click(GlobalLocators.VV_DOCUMENT_UPLOAD_SAVE_BTN, "Upload Document")

    def admin_deficient_equipment_document_delete(self):
        with allure.step("Deficient Equipment Document Delete"):
            self.click(GlobalLocators.VV_DOCUMENTS, "Documents Tab")
            time.sleep(5)
            if self.is_visible(GlobalLocators.VV_DELETE_VIAS_B_DOCUMENT):
                self.click(GlobalLocators.VV_DELETE_VIAS_B_DOCUMENT, "Delete Existing VIAS B Document")
                self.click(GlobalLocators.VV_DOCUMENT_DELETE_CONFIRMATION, "Confirm Delete Existing VIAS B Document")
                start_time = time.time()
                while not self.is_visible(GlobalLocators.VV_DOCUMENT_DELETE_POP_UP):
                    end_time = time.time()
                    if end_time - start_time > 15:
                        break

    def admin_deficient_equipment_checklist(self, page:Page, option):
        with allure.step("Deficient Equipment Checklist"):
            self.click(GlobalLocators.VV_CHECKLIST, "Checklist Tab")
            if not self.is_disabled_by_property(GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_RESET):
                self.click(GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_RESET, "Reset Deficient Equipment Checklist")
            self.click(GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_EDIT, "Edit Deficient Equipment Checklist")
            pilot_checklist = page.locator(GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST).all_text_contents()
            for checks in pilot_checklist:
                with allure.step(f"{checks}"):
                    if type(option) is list:
                        random.shuffle(option)
                        selected_opt = option[0]
                    else:
                        selected_opt = option
                    if selected_opt == "yes":
                        self.click(f"({GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_YES})[{pilot_checklist.index(checks)+1}]", f"{checks} - Yes")
                    else:
                        self.click(f"({GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_NO})[{pilot_checklist.index(checks)+1}]", f"{checks} - No")
            self.click(GlobalLocators.VV_DEFICIENT_EQUIPMENT_CHECKLIST_COMPLETE, "Complete Deficient Equipment Checklist")

    def admin_free_pratique_document_upload(self, page:Page, document_path):
        with allure.step("Free Pratique Document Upload"):
            self.click(GlobalLocators.VV_DOCUMENTS, "Documents Tab")
            time.sleep(5)
            if self.is_visible(GlobalLocators.VV_DELETE_FREE_PRATIQUE_DOCUMENT):
                self.click(GlobalLocators.VV_DELETE_FREE_PRATIQUE_DOCUMENT, "Delete Existing Free Pratique Document")
                self.click(GlobalLocators.VV_DOCUMENT_DELETE_CONFIRMATION, "Confirm Delete Existing Free Pratique Document")
            self.click(GlobalLocators.VV_DOCUMENT_DROPDOWN, "Document Dropdown")
            self.click(GlobalLocators.VV_DOCUMENT_TYPE_FREE_PRATIQUE, "Select Document Type: Free Pratique")
            page.locator(GlobalLocators.VV_DOCUMENT_SELECT).set_input_files(document_path)
            self.click(GlobalLocators.VV_DOCUMENT_UPLOAD_SAVE_BTN, "Upload Document")

    def admin_free_pratique_document_delete(self):
        with allure.step("Free Pratique Document Delete"):
            self.click(GlobalLocators.VV_DOCUMENTS, "Documents Tab")
            time.sleep(5)
            if self.is_visible(GlobalLocators.VV_DELETE_FREE_PRATIQUE_DOCUMENT):
                self.click(GlobalLocators.VV_DELETE_FREE_PRATIQUE_DOCUMENT, "Delete Existing Free Pratique Document")
                self.click(GlobalLocators.VV_DOCUMENT_DELETE_CONFIRMATION, "Confirm Delete Existing Free Pratique Document")

    def admin_free_pratique_checklist(self, page:Page, option):
        with allure.step("Free Pratique Checklist"):
            self.click(GlobalLocators.VV_CHECKLIST, "Checklist Tab")
            if not self.is_disabled_by_property(GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_RESET):
                self.click(GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_RESET, "Reset Free Pratique Checklist")
            self.click(GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_EDIT, "Edit Free Pratique Checklist")
            pilot_checklist = page.locator(GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST).all_text_contents()
            for checks in pilot_checklist:
                with allure.step(f"{checks}"):
                    if type(option) is list:
                        random.shuffle(option)
                        selected_opt = option[0]
                    else:
                        selected_opt = option
                    if selected_opt == "yes":
                        self.click(f"({GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_YES})[{pilot_checklist.index(checks)+1}]", f"{checks} - Yes")
                    else:
                        self.click(f"({GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_NO})[{pilot_checklist.index(checks)+1}]", f"{checks} - No")
            self.click(GlobalLocators.VV_FREE_PRATIQUE_CHECKLIST_COMPLETE, "Complete Free Pratique Checklist")

    def change_request_traffic_light_scenario(self):
        with allure.step("Change Request Traffic Light Scenario"):
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_BUTTON, "Create Change Request on the Stops General Tab")
            self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_FWD, str(fake_values.generate_float(min_val=1, max_val=2.5)),"Arrival Draught Forward",force=True)
            self.fill(GlobalLocators.VV_ARRIVAL_DRAFT_AFT, str(fake_values.generate_float(min_val=1, max_val=2.5)),"Arrival Draught Aft",force=True)
            self.fill(GlobalLocators.VV_DEPT_DRAFT_FWD, str(fake_values.generate_float(min_val=1, max_val=2.5)),"Departure Draught Forward",force=True)
            self.fill(GlobalLocators.VV_DEPT_DRAFT_AFT, str(fake_values.generate_float(min_val=1, max_val=2.5)),"Departure Draught Aft",force=True)
            time.sleep(2)
            self.hover(GlobalLocators.VV_TITLE, "Vessel Visit Title")
            self.click(GlobalLocators.STOPS_GENERAL_CHANGE_REQ_SAVE_BUTTON, "Save Stops General Change Request")
            self.click(GlobalLocators.CHANGE_REQ_REASON, "Change Request Reason")
            self.click(GlobalLocators.CHANGE_REQ_REASON_INFO_CHANGE, "Information Change")
            self.click(GlobalLocators.CHANGE_REQ_REASON_CONFIRM, "Confirm Change Request Reason")
            time.sleep(5)
            if self.is_visible(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE):
                self.click(GlobalLocators.CHANGE_REQ_REASON_DIALOG_BOX_CLOSE, "Close Change Request Reason Dialog Box")

    def navigating_service_application_vessel_visit_page(self):
        with allure.step("Navigating to Service Application Vessel Visit Page"):
            time.sleep(10)
            self.click(GlobalLocators.VV_STOPS_TAB, "Stops Tab")
            self.click(GlobalLocators.VV_SERVICE_APPLICATION_TAB, "Service Application Tab")