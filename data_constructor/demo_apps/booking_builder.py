from datetime import date, timedelta

from services.utils.fake_value_generator import fake_values


class BookingBuilder:
    """Request body for the Restful-Booker API /booking endpoint (keys are the API's own field names)."""

    def __init__(self):
        self.booking = {
            "firstname": "",
            "lastname": "",
            "totalprice": 0,
            "depositpaid": False,
            "bookingdates": {"checkin": "", "checkout": ""},
            "additionalneeds": "",
        }

    def with_firstname(self, value: str = ""):
        self.booking["firstname"] = value or fake_values.generate_first_name()
        return self

    def with_lastname(self, value: str = ""):
        self.booking["lastname"] = value or fake_values.generate_last_name()
        return self

    def with_totalprice(self, value: int | None = None):
        self.booking["totalprice"] = value if value is not None else fake_values.generate_integer(100, 900)
        return self

    def with_depositpaid(self, value: bool):
        self.booking["depositpaid"] = value
        return self

    def with_bookingdates(self, checkin_in_days: int = 30, nights: int = 3):
        checkin = date.today() + timedelta(days=checkin_in_days)
        self.booking["bookingdates"] = {
            "checkin": checkin.isoformat(),
            "checkout": (checkin + timedelta(days=nights)).isoformat(),
        }
        return self

    def with_additionalneeds(self, value: str):
        self.booking["additionalneeds"] = value
        return self

    def build(self) -> dict:
        return {**self.booking, "bookingdates": dict(self.booking["bookingdates"])}
