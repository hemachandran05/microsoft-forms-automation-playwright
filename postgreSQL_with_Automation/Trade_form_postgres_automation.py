import psycopg2
import time
from playwright.sync_api import sync_playwright

FORM_URL = "https://forms.office.com/Pages/ResponsePage.aspx?id=Kdz0lh2IJ0OnjAaxp0r2HS0GWumAv-NIk1fI5psmRr5UMzVTR0FaRkdFM0lIN01CRk5QVFdKRUpVVi4u"

conn = psycopg2.connect(
    host="localhost",
    database="trade_inquiry",     
    user="postgres",
    password="Hems@123",
    port="5432"
)

cursor = conn.cursor()

cursor.execute("""
SELECT
    trade_description,
    products_description,
    trade_scope,
    product_type,
    currency,
    quality_rating,
    price_rating,
    trade_value_rank_1,
    trade_value_rank_2,
    trade_value_rank_3,
    high_value_service,
    medium_value_service,
    low_value_service,
    business_start_date
FROM trade_inquiry_v2
WHERE submitted = FALSE;
""")

rows = cursor.fetchall()


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
   

    for row in rows:
        (
            trade_desc,
            product_desc,
            trade_scope,
            product_type,
            currency,
            quality_rating,
            price_rating,
            trade_value_rank_1,
            trade_value_rank_2,
            trade_value_rank_3,
            high_value_service,
            medium_value_service,
            low_value_service,
            business_start_date
        ) = row
        page = browser.new_page()
      
        page.goto(FORM_URL)
        page.wait_for_load_state("domcontentloaded")
        time.sleep(1)

        page.get_by_text("Explain about your Trade?") \
            .locator("xpath=following::input[1]") \
            .fill(trade_desc)

        page.get_by_text("Briefly explain about the Products") \
            .locator("xpath=following::textarea[1]") \
            .fill(product_desc)

  
        page.locator("text=How you are willing to Trade?").scroll_into_view_if_needed()
        time.sleep(0.5)

        page.evaluate("""
        (value) => {
            [...document.querySelectorAll("label")].forEach(l => {
                if (l.innerText.trim() === value) {
                    l.querySelector("input")?.click();
                }
            });
        }
        """, trade_scope)

        page.get_by_role("checkbox", name=product_type).check()

        page.locator("text=Which currency you are Trading?").scroll_into_view_if_needed()
        page.get_by_text("Select your answer").click()
        time.sleep(0.3)

        page.get_by_role("option", name=currency).click()


        page.evaluate("""
        (rating) => {
            document.querySelector(`input[value='${rating}']`)?.click();
        }
        """, quality_rating)

        stars_map = {
            "Low Value": 2,
            "Medium Value": 3,
            "High Value": 4
        }
        stars = stars_map.get(price_rating, 3)
        page.locator("span[role='radio']").nth(stars - 1).click()


        page.get_by_text("Trade value range").scroll_into_view_if_needed()
        time.sleep(1)

        db_order = [
            trade_value_rank_1,  
            trade_value_rank_2,   
            trade_value_rank_3    
        ]

        def drag_to_position(source, target):
            src = source.bounding_box()
            tgt = target.bounding_box()

            page.mouse.move(src["x"] + src["width"]/2, src["y"] + src["height"]/2)
            page.mouse.down()
            time.sleep(0.2)

            page.mouse.move(tgt["x"] + tgt["width"]/2, tgt["y"] + tgt["height"]/2, steps=20)
            time.sleep(0.2)
            page.mouse.up()
            time.sleep(0.8)

        def get_current_order():
            return page.evaluate("""
                () => {
                    return [...document.querySelectorAll("div[role='option']")]
                        .map(el => el.innerText.replace(/\\d+/g,'').replace(/↑|↓/g,'').trim())
                        .filter(t => t.length);
                }
            """)

        for target_index, required_value in enumerate(db_order):

            current_order = get_current_order()

            if current_order[target_index] == required_value:
                continue  # already correct

            source_index = current_order.index(required_value)

            options = page.locator("div[role='option']")

            drag_to_position(
                options.nth(source_index),
                options.nth(target_index)
            )

        page.get_by_text("Classify the service to Customers").scroll_into_view_if_needed()
        time.sleep(0.5)

        matrix = [
            ("High Value", high_value_service),
            ("Medium Value", medium_value_service),
            ("Low Value", low_value_service),
        ]

        for level, service in matrix:
            aria = f"{level} {service}"
            page.locator(f"input[aria-label='{aria}']").click()
            time.sleep(0.3)

        page.get_by_text("When Business is Started?") \
            .locator("xpath=following::input[1]") \
            .fill(business_start_date.strftime("%m/%d/%Y"))

        page.get_by_role("button", name="Submit").click()
        page.wait_for_load_state("networkidle")

        cursor.execute("""
            UPDATE trade_inquirydbs
            SET submitted = TRUE
            WHERE trade_description = %s
              AND business_start_date = %s
        """, (trade_desc, business_start_date))

        conn.commit()

    browser.close()

cursor.close()
conn.close()

print("Automation completed successfully")
