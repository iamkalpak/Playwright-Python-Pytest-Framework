from data_constructor.demo_apps.booking_builder import BookingBuilder


class BookingStrategy:
    def build(self, builder: BookingBuilder) -> dict:
        raise NotImplementedError("Booking strategy not implemented")


class DemoBooker_Api_Booking_Create(BookingStrategy):
    def build(self, builder: BookingBuilder) -> dict:
        return (
            builder
            .with_firstname()
            .with_lastname()
            .with_totalprice()
            .with_depositpaid(True)
            .with_bookingdates(checkin_in_days=30, nights=3)
            .with_additionalneeds("Breakfast")
            .build()
        )


class DemoBooker_Api_Booking_Update(BookingStrategy):
    """Full replacement body for PUT: new guest, dates, price and needs."""

    def build(self, builder: BookingBuilder) -> dict:
        return (
            builder
            .with_firstname()
            .with_lastname()
            .with_totalprice()
            .with_depositpaid(False)
            .with_bookingdates(checkin_in_days=60, nights=5)
            .with_additionalneeds("Late checkout")
            .build()
        )
