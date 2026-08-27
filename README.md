Juice Shop Automation Framework:

A complete end-to-end automation suite built using Python + Selenium + Pytest, designed to automate UI & API flows for the OWASP Juice Shop application.

This framework demonstrates Page Object Model (POM) implementation, session-based login, UI automation, API testing, unique test data generation, and clean reusable architecture suitable for real-world QA engineering.

Project Overview:

This automation suite covers the mandatory tasks:

Task 1 — Login Automation (BeforeEach Hook)

1.A new user is created manually and stored in new_user.json.
2.A global Pytest fixture (login_once) logs in once per test session.(If we run the whole test at once using pytest)
3.All tests run as an authenticated user without repeating login.


Task 2 — UI Automation: Add New Payment Card

1.Uses Page Object Model (payments_page.py)
2.Navigates: Account → Orders & Payment → My Payment Options → Add New Card
3.Adds a newly generated card with:
   Cardholder name
   Card number
   Expiry month
   Expiry year
4.Confirms the card is listed in saved cards.


Task 3 — API Automation: Add Card via REST API

1.Attempts token login using multiple endpoints.
2.If token login fails, extracts cookies from Selenium session and uses them in requests.Session().
3.Posts a unique card payload to the /api/Cards endpoint.



Folder Structure:

juice_shop_automation/ 
│
├── config/
│   ├── __init__.py
│   ├── config_loader.py
│   └── new_user.json
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   └── payments_page.py
│
├── tests/
│   |── __init__.py
│   ├── conftest.py
│   ├── test_add_card_api.py
│   ├── test_add_card_ui.py
│   └── test_login.py
│
├── utils/
│   ├── __init__.py
│   └── card_generator.py
│
├── .env
├── README.md
└── requirements.txt


Framework Features:

1.Page Object Model (POM)

2.All UI actions (login, payments, navigation) live in dedicated classes:
    LoginPage
    PaymentPage
This keeps tests clean & readable.

3.Single Login Per Test Session

4.Prevents multiple logins and speeds up execution.

5.Dynamic Test Data

6.Every run generates:
   Unique card numbers
   Random expiry months/years

7.Stable Locator Strategy

8.Locators use:
   IDs where available
   Accessible aria-labels
   XPath with semantic text
   Scroll + wait wrappers
   JS fallbacks for stubborn UI elements

9.UI + API Combined Testing



How to Run Tests
1️.Install dependencies
pip install -r requirements.txt

2️.Create .env
BASE_URL=http://localhost:3000

3️.Start Juice Shop via Docker
docker run --rm -p 3000:3000 bkimminich/juice-shop

4️.Run full test suite
pytest -s

5️.Run specific tests
pytest tests/test_login.py -s
pytest tests/test_add_card_ui.py -s
pytest tests/test_add_card_api.py -s



Key Scripts:

conftest.py
  1.Creates a single Chrome driver for entire suite.
  2.Logs in once automatically before all tests.
  3.Provides reusable fixtures:
     driver
     login_once
     unique_card
     base_url


login_page.py
  1.Handles:
     Popup dismissal
     Navigation to login
     Email/password typing
     Remember-me + login button click


payments_page.py
  1.Handles:
     Navigating to payment menu
     Opening “Add New Card”
     Typing/scrolling/selecting all fields
     Validating saved card in the list


test_add_card_api.py
  1.Attempts token login → POST
  2.If token fail → use Selenium cookies via session
  3.Verifies 200/201 response


test_add_card_ui.py
  1.Navigates to My Payment Options
  2.Adds a unique card
  3.Verifies UI displays last four digits