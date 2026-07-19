from src.constant import BookingData
from models.booking import *

def test_create_booking(created_booking):
    try:
        resp = CreateBookingResponse(**created_booking)
    except Exception as e:
        raise AssertionError(f"Неправильный формат {e}")
    # assert resp.booking.totalprice == 1100
    assert resp.booking.bookingdates.checkin == "2027-01-01"

    assert created_booking['booking']['firstname'] == BookingData.FIRSTNAME.value,("Вернулось некорректное имя\n"
    f"Вернулом некорректное имя"                                                                         )
    assert created_booking['booking']['lastname'] == BookingData.LASTNAME.value, ("Вернулось некорректная фамилия"
    f"Вернулом некорректное имя"    )
    print(created_booking)


def test_update_booking(created_booking, booking_client, auth_token, headers, valid_booking_payload):
    booking_id = created_booking['bookingid']
    headers.update({"Cookie": f"token={auth_token}"})
    payload = valid_booking_payload.build()
    payload.update({"firstname": BookingData.UPDATEFIRSTNAME.value})
    update_response = booking_client.update_booking(booking_id, headers, payload)
    assert update_response.json()['firstname'] == BookingData.UPDATEFIRSTNAME.value
    print()
    # print(update_response.json())
