from playwright.sync_api import sync_playwright
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="DemoDB",   
    user="postgres",
    password="Hems@123",
    port="5432"
)
cursor = conn.cursor()
cursor.execute("SELECT name, email, phone_number,course,dept FROM students")
rows = cursor.fetchall()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for row in rows:
        name, email, phone_number, course, dept = row

        page.goto("https://forms.cloud.microsoft/r/K9jt9p8yYK")
        page.wait_for_timeout(3000)

        inputs = page.locator("input")

        inputs.nth(0).fill(name)
        inputs.nth(1).fill(email)
        inputs.nth(2).fill(phone_number)
        inputs.nth(3).fill(course)
        inputs.nth(4).fill(dept)

        page.get_by_role("button", name="Submit").click()
        page.wait_for_timeout(2000)

    browser.close()

cursor.close()
conn.close()
