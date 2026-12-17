"""
Demo: API test covering POST, GET, PUT and DELETE, with a GET after each change
to confirm the server really stored it.

Target: Restful-Booker API (https://restful-booker.herokuapp.com), a public practice API.
  POST   /auth            -> token (sent as a `Cookie: token=<token>` header on PUT/DELETE)
  POST   /booking         -> create
  GET    /booking/{id}    -> read
  PUT    /booking/{id}    -> full update (needs token)
  DELETE /booking/{id}    -> delete (needs token). This API returns 201, not 200/204.

Every request/response is attached to Allure by bot.call_api, with credentials,
tokens and cookies masked.

Run:  pytest test/test_000_Framework_Demo/test_003_API_CRUD.py --env=test
"""
import allure
import pytest

from data_constructor.data_factory import get_variant

# Static labels (not set in a fixture) so skipped tests still get them; the
# `layer` label feeds the Testing pyramid chart configured in allurerc.mjs.
pytestmark = [
    pytest.mark.demo, pytest.mark.api,
    allure.label("layer", "api"),
    allure.parent_suite("Framework Demo"),
    allure.suite("API CRUD"),
]

JSON_HEADERS = {"Content-Type": "application/json", "Accept": "application/json"}

CREATE_BOOKING_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["bookingid", "booking"],
    "properties": {
        "bookingid": {"type": "integer"},
        "booking": {
            "type": "object",
            "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
            "properties": {
                "firstname": {"type": "string"},
                "lastname": {"type": "string"},
                "totalprice": {"type": "integer"},
                "depositpaid": {"type": "boolean"},
                "bookingdates": {
                    "type": "object",
                    "required": ["checkin", "checkout"],
                    "properties": {"checkin": {"type": "string"}, "checkout": {"type": "string"}},
                },
                "additionalneeds": {"type": "string"},
            },
        },
    },
}



@allure.epic("Framework Demo")
@allure.feature("API")
@allure.story("Booking CRUD")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Demo 03 | Test 01 | Booking API: POST, GET, PUT, DELETE with verification")
@allure.tag("demo", "api")
@pytest.mark.dependency(name="test_booking_api_crud")
def test_booking_api_crud(bot, runtime_data_store, settings):
    api = settings.BOOKER_API
    auth_url = api["endpoints"]["auth"]
    booking_url = api["endpoints"]["booking"]
    bot.set_api_base_url(api["api_base_url"])
    bot.set_default_api_headers(JSON_HEADERS)
    new_booking = get_variant("DemoBookingCreate")["Demo Booking"]
    updated_booking = get_variant("DemoBookingUpdate")["Demo Booking"]

    with allure.step("API | Authenticate and get a token"):
        auth = bot.call_api("POST", auth_url, expected_status=200, json=api["credentials"])
        token = bot.get_json_path(auth, "token")
        if not token:
            # This API answers 200 with {"reason": "Bad credentials"} on a failed login.
            bot.test_fail("No token returned by /auth - check DEMO_BOOKER_API_USER / DEMO_BOOKER_API_PASS in .env.test")
        bot.set_default_api_headers({**JSON_HEADERS, "Cookie": f"token={token}"})

    with allure.step("API | POST /booking - create"):
        created = bot.call_api("POST", booking_url, expected_status=200, json=new_booking,
                               runtime_data_store=runtime_data_store, artifact_key="create_booking")
        bot.validate_json_schema(created, CREATE_BOOKING_RESPONSE_SCHEMA, action="Create response matches schema")
        booking_id = bot.get_json_path(created, "bookingid")
        if booking_id is None:
            bot.test_fail("POST /booking returned no bookingid - cannot continue")
        bot.validate_equals(actual=bot.get_json_path(created, "booking"), expected=new_booking,
                            action="Create response echoes the submitted booking", capture_on_pass=False)
        bot.assert_response_time(created, max_ms=5_000, action="Create booking response time")
        runtime_data_store.set(["Booking ID"], booking_id)

    with allure.step(f"API | GET /booking/{booking_id} - verify the create"):
        fetched = bot.call_api("GET", f"{booking_url}/{booking_id}", expected_status=200)
        bot.validate_equals(actual=fetched.json(), expected=new_booking,
                            action="Stored booking equals what was created", capture_on_pass=False)

    with allure.step(f"API | PUT /booking/{booking_id} - full update"):
        updated = bot.call_api("PUT", f"{booking_url}/{booking_id}", expected_status=200, json=updated_booking,
                               runtime_data_store=runtime_data_store, artifact_key="update_booking")
        bot.validate_equals(actual=updated.json(), expected=updated_booking,
                            action="Update response echoes the new booking", capture_on_pass=False)

    with allure.step(f"API | GET /booking/{booking_id} - verify the update"):
        fetched = bot.call_api("GET", f"{booking_url}/{booking_id}", expected_status=200)
        bot.validate_equals(actual=fetched.json(), expected=updated_booking,
                            action="Stored booking now equals the update", capture_on_pass=False)
        bot.validate_not_equals(actual=fetched.json()["bookingdates"], expected=new_booking["bookingdates"],
                                action="Booking dates changed from the original", capture_on_pass=False)

    with allure.step(f"API | DELETE /booking/{booking_id} - delete"):
        # Restful-Booker answers a successful DELETE with 201 Created (documented API behaviour).
        bot.call_api("DELETE", f"{booking_url}/{booking_id}", expected_status=201,
                     runtime_data_store=runtime_data_store, artifact_key="delete_booking")

    with allure.step(f"API | GET /booking/{booking_id} - verify the delete"):
        bot.call_api("GET", f"{booking_url}/{booking_id}", expected_status=404)
