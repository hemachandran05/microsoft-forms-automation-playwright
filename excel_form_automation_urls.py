import pandas as pd
from playwright.sync_api import sync_playwright

FORM_COLUMNS = ["Name", "Email", "Phone Number", "Course", "Dept"]

VALID_FORMS = [
    "https://forms.cloud.microsoft/r/HH6AaqiT0r",
    "https://forms.cloud.microsoft/r/K9jt9p8yYK",
    "https://forms.cloud.microsoft/r/xqUdEyAv5P"
]

df = pd.read_excel(r"D:\Microsoft Forms Automation\sample forms urls.xlsx")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for index, row in df.iterrows():
        form_url = row["Form_URL"]

        if pd.isna(form_url):
            continue
 
        form_url = str(form_url).strip()
        if form_url not in VALID_FORMS:
            continue

        page.goto(form_url)
        page.wait_for_timeout(4000)

        start = page.get_by_role("button", name="Start now")
        if start.count() > 0:
            start.click()
            page.wait_for_timeout(2000)

        fields = page.locator("input")

        for i, col in enumerate(FORM_COLUMNS):
            if fields.count() <= i:
                break

            if pd.isna(row[col]):
                value = ""   
            else:
                value = str(row[col])

                field = fields.nth(i)
                field.click()
                page.keyboard.type(value) 
        page.get_by_role("button", name="Submit").click()
        page.wait_for_timeout(4000)

    browser.close()
