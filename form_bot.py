import random
import re
import time
import pandas as pd

from playwright.sync_api import sync_playwright

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSeVoOXd_VmTa-2vTx0n1Gz3p68O470Bu5LPD4IG-GBDtKr-Tg/viewform"

CSV_FILE = "Sample_Data_3000.csv"

# Read CSV
df = pd.read_csv(CSV_FILE)

# Only rows 2801-2900
df = df.iloc[1700:1750]

print(f"Rows to submit : {len(df)}")

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")

    context = browser.contexts[0]

    page = None

    for pg in context.pages:
        if "viewform" in pg.url:
            page = pg
            break

    if page is None:
        page = context.new_page()
        page.goto(FORM_URL)

    print("Connected Successfully")

    for index, row in df.iterrows():

        print("CSV DATA")
        print("Name      :", row["Name"])
        print("Age       :", row["Age Group"])
        print("State     :", row["State"])
        print("PIN       :", row["PIN Code"])
        print("-" * 50)

        print("=" * 50)
        print("Submitting Row :", index + 1)

        print("Opening form...")

        page.goto(FORM_URL)

        print("Waiting...")

        page.wait_for_load_state("domcontentloaded")

        time.sleep(2)


        print("Form loaded")

        email_checkbox = page.get_by_role(
            "checkbox",
            name=re.compile(r"Record sharmapranathi15@gmail")
        )

        email_checkbox.check()

        print("Checked:", email_checkbox.is_checked())

        

        

        # -----------------------
        # Premium Payment
        # -----------------------
        try:
            page.get_by_role("checkbox", name="UPI").check()
            print("UPI selected")
        except Exception as e:
            print("UPI error:", e)

        # -----------------------
        # Name
        # -----------------------

        print("Filling name...")

        page.get_by_role("textbox").first.fill(str(row["Name"]))

        print("Name filled")

        print("Selecting age...")
        age = str(row["Age Group"]).strip().lower()

        if "18" in age:
            page.get_by_role("radio", name="(a) 18–25").click()

        elif "26" in age:
            page.get_by_role("radio", name="(b) 26–35").click()

        elif "36" in age:
            page.get_by_role("radio", name="(c) 36–45").click()

        elif "45" in age or "46" in age:
            page.get_by_role("radio", name="(d) 46–55").click()

        else:
            page.get_by_role("radio", name="(e) 56+").click()
        print("Age selected")

        

        page.locator("div").filter(
            has_text=re.compile(r"^\(a\) <10,000$")
        ).nth(1).click()

        

        page.locator("div").filter(
            has_text=re.compile(r"^\(a\) Urban$")
        ).first.click()

        state = str(row["State"]).strip().lower()

        if "telangana" in state:
            page.get_by_role("radio", name="(a) Telangana").click()
        else:
            page.get_by_role("radio", name="(b) Andhra Pradesh").click()

        page.get_by_role(
            "textbox",
            name="Your location pin Code ("
        ).fill(str(row["PIN Code"]))

        print("Selecting gender...")

        page.get_by_role("radio", name="(b) Female").click()

        print("Gender selected")


        print("Selecting education...")

        page.get_by_role("radio", name="(c) Graduate").click()

        print("Education selected")


        print("Selecting income...")

        page.locator("div").filter(
            has_text=re.compile(r"^\(a\) <10,000$")
        ).nth(1).click()

        print("Income selected")


        print("Selecting occupation...")

        page.get_by_role("radio", name="(f) Student").click()

        print("Occupation selected")


        print("Selecting area...")

        page.locator("div").filter(
            has_text=re.compile(r"^\(a\) Urban$")
        ).first.click()

        print("Area selected")


        print("Selecting state...")

        state = str(row["State"]).strip().lower()

        if "telangana" in state:
            page.get_by_role("radio", name="(a) Telangana").click()
        else:
            page.get_by_role("radio", name="(b) Andhra Pradesh").click()

        print("State selected")


        print("Entering PIN Code...")

        page.get_by_role("textbox").nth(1).fill(str(row["PIN Code"]))

        print("PIN Code entered")

        print("Selecting Policy Type...")

        print("Selecting Policy Type...")

        page.get_by_label("(b) Endowment", exact=False).click()

        print("Policy Type selected")

        print("Policy Type selected")


        print("Selecting Existing Policy...")

        page.get_by_role("radio", name="(a) Yes", exact=True).click()

        print("Existing Policy selected")


        print("Selecting Government Scheme...")

        page.get_by_role("radio", name="(c) PMSBY only").click()

        print("Government Scheme selected")


        print("Selecting Claim Settlement...")

        page.get_by_role("radio", name="(a) Yes-settled").click()

        print("Claim Settlement selected")


        print("Selecting Purchase Channel...")

        page.get_by_role("checkbox", name="(e) Aggregator").check()

        print("Purchase Channel selected")


        print("Selecting Digital Literacy...")

        page.get_by_role("radio", name="(a) High").click()

        print("Digital Literacy selected")


        print("Selecting App Usage...")

        page.get_by_role("radio", name="(b) Yes-inactive").click()

        print("App Usage selected")


        print("Agreeing to Consent...")

        consent = page.get_by_role("checkbox", name="I agree")

        consent.scroll_into_view_if_needed()
        consent.check()

        print("Consent checked:", consent.is_checked())


        print("Consent checkbox selected")


        print("Selecting Final Agreement...")

        page.locator("div").filter(
            has_text=re.compile(r"^Agree$")
        ).nth(1).click()

        print("Final Agreement selected")

        print("Question 1...")
        page.get_by_role(
            "radiogroup",
            name="I find it easy to navigate my"
        ).get_by_label("Strongly disagree").click()
        print("Question 1 done")


        print("Question 2...")
        page.get_by_role(
            "radiogroup",
            name="I intend to conduct all"
        ).get_by_label("Disagree", exact=True).click()
        print("Question 2 done")


        print("Question 3...")
        page.get_by_role(
            "radiogroup",
            name="I am confident in my ability"
        ).get_by_label("Agree", exact=True).click()
        print("Question 3 done")


        print("Question 4...")
        page.get_by_role(
            "radio",
            name="strongly disagree",
            exact=True
        ).click()
        print("Question 4 done")


        print("Question 5...")
        page.get_by_role(
            "radiogroup",
            name="I have completed Aadhaar/"
        ).get_by_label("Neutral").click()
        print("Question 5 done")


        print("Question 6...")
        page.locator("#i425").click()
        print("Question 6 done")


        print("Question 7...")
        page.locator("#i439").click()
        print("Question 7 done")


        print("Question 8...")
        page.locator("#i462").click()
        print("Question 8 done")


        print("Question 9...")
        page.locator("#i488").click()
        print("Question 9 done")


        print("Question 10...")
        page.get_by_role(
            "radiogroup",
            name="I filed my most recent"
        ).get_by_label("Strongly Disagree", exact=True).click()
        print("Question 10 done")

        print("Question 11...")
        page.locator("#i525").click()
        print("Question 11 done")


        print("Question 12...")
        page.locator("#i542").click()
        print("Question 12 done")


        print("Question 13...")
        page.get_by_role(
            "radiogroup",
            name="Digital platforms have improved the transparency of the insurance claim"
        ).get_by_label("Strongly agree", exact=True).click()
        print("Question 13 done")


        print("Question 14...")
        page.get_by_role(
            "radiogroup",
            name="I believe digital claims"
        ).get_by_label("Strongly disagree", exact=True).click()
        print("Question 14 done")


        print("Question 15...")
        page.locator("#i608").click()
        print("Question 15 done")

        # ----------------------------------------------------
        # Remaining Likert Questions
        # ----------------------------------------------------

        ratings = [
            "Strongly Disagree",
            "Disagree",
            "Neutral",
            "Agree",
            "Strongly Agree"
        ]

        groups = page.get_by_role("radiogroup")

        count = groups.count()

        print(f"Remaining Rating Questions : {count}")

        for i in range(15, count):

            group = groups.nth(i)

            radios = group.get_by_role("radio")

            option_count = radios.count()

            random_index = random.randint(0, option_count - 1)

            print(f"Question {i+1} -> Option {random_index+1}")

            radios.nth(random_index).click()

            time.sleep(0.2)

        required_checks = [
            page.get_by_role("checkbox", name=re.compile(r"Record sharmapranathi15@gmail")),
            page.get_by_role("checkbox", name="UPI"),
            page.get_by_role("checkbox", name="I agree")
        ]

        for chk in required_checks:
            if not chk.is_checked():
                chk.check()

        print("Submitting Form...")

        page.get_by_role(
            "button",
            name="Submit"
        ).click()

        page.wait_for_timeout(3000)

        body = page.locator("body").inner_text()

        if "Submit another response" in body:
            print("Form submitted successfully!")

            try:
                page.get_by_role(
                    "link",
                    name=re.compile("Submit another response", re.I)
                ).click()
            except:
                page.goto(FORM_URL)

        else:
            print("Form NOT submitted!")
            page.pause()