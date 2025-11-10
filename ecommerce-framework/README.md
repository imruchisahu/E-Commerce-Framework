README - How to run locally

1.Create virtual env and install requirements:
python -m venv venv
# mac/linux
source venv/bin/activate
# windows
# venv\Scripts\activate
pip install -r requirements.txt

2.Update testdata.json with real credentials and base_url.

3.Run tests:
# run all tests
pytest -q --html=report.html
pytest -v --html=report.html

# run single test
pytest tests/test_login.py -q

# ru
# For allure report run test report
pytest --alluredir=allure-results
allure serve allure-results
