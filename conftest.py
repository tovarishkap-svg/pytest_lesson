import pytest


from clients.booking_client import *
from constant import BookingData
from models.booking import *
from settings import settings


# Клиент
@pytest.fixture
def booking_client():
    return BookingClient(base_url=settings.base_url)


# Структура данных
@pytest.fixture
def valid_booking_payload():
    return Booking (
        firstname=BookingData.FIRSTNAME.value,
        lastname=BookingData.LASTNAME.value,
        totalprice=1100,
        depositpaid=True,
        bookingdates=BookingDates(
            checkin="2027-01-01",
            checkout="2027-01-01"
    ),
        additionalneeds="Breakfast"
    )


@pytest.fixture
def headers():
    return {"Content-Type": "application/json"}


# Созданная запись
@pytest.fixture
def created_booking(booking_client, valid_booking_payload, headers):
    response = booking_client.create_booking(valid_booking_payload.build(), headers)
    data = response.json()
    yield data
    booking_client.delete_booking(data['bookingid'], headers)
    print(f"Запись удалена: {data['bookingid']}")


@pytest.fixture
def auth_token(booking_client):
    response = booking_client.get_token()
    data = response.json()
    return data['token']

def test_token(auth_token):
    print(auth_token)