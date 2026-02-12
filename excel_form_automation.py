import pandas as pd
from playwright.sync_api import sync_playwright

FORM_URL = "https://forms.cloud.microsoft/r/xqUdEyAv5P"

columns = ["Name", "Email", "Phone Number", "Course", "Dept"]

df = pd.read_excel(r"D:\Microsoft Forms Automation\sample data.xlsx")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for index, row in df.iterrows():
        print(f"Submitting row {index + 1}")

        page.goto(FORM_URL)
        page.wait_for_timeout(2000)

        start_button = page.get_by_role("button", name="Start now")
        if start_button.count() > 0:
            start_button.click()

        page.wait_for_selector('input')
        inputs = page.locator('input')

        for i in range(len(columns)):
            inputs.nth(i).fill(str(row[columns[i]]))

        page.locator('button:has-text("Submit")').click()
        page.wait_for_timeout(3000)

    browser.close()
