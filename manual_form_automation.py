from playwright.sync_api import sync_playwright
FORM_URL = "https://forms.office.com/r/HH6AaqiT0r"
questions = [
    "Enter Name: ",
    "Enter Email: ",
    "Enter Phone Number: ",
    "Enter course: ",
    "Enter Department: "
]
answers = []
for q in questions:
    answers.append(input(q))
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)                       
    page = browser.new_page()
    page.goto(FORM_URL)

    page.wait_for_timeout(3000)
    inputs = page.locator('input')

    for i in range(len(answers)):
        inputs.nth(i).fill(answers[i])

    page.locator('button:has-text("Submit")').click()

    page.wait_for_timeout(3000)
    browser.close()
