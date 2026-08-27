import pytest
from pages.payments_page import PaymentPage


# Use already logged-in browser to add a new unique card
def test_add_card_ui(driver, base_url, unique_card):
    payment = PaymentPage(driver)

    payment.open_payment_options()

    card = unique_card

    payment.add_new_card(
        name=card["card_name"],
        number=card["card_number"],
        month=card["month"],
        year=card["year"]
    )

    last4 = card["card_number"][-4:]

    payment.wait_for_card_added(last4)

    assert payment.is_card_present_in_list(last4)