from playwright.sync_api import sync_playwright

FORM_URL = "https://forms.cloud.microsoft/r/xqUdEyAv5P" #https://forms.cloud.microsoft/r/xqUdEyAv5P

questions = [
    "Enter Name: ",
    "Enter Email: ",
    "Enter Phone Number: ",
    "Enter Course: "
]

answers = []
for q in questions:
    answers.append(input(q))

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(FORM_URL)

    page.wait_for_timeout(2000)

    start_button = page.get_by_role("button", name="Start now")

    page.wait_for_timeout(2000)


    if start_button.count() > 0:
        start_button.click()
        print("Start button found and clicked")
    else:
        print("No Start button found, continuing")


    page.wait_for_selector('input')
    inputs = page.locator('input')

    for i in range(len(answers)):
        inputs.nth(i).fill(answers[i])

 
    page.locator('button:has-text("Submit")').click()
    page.wait_for_timeout(5000)

    browser.close()
