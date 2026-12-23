from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    email_address = "iamsuccesskc@gmail.com"


    try:

            page.goto("https://authorized-partner.vercel.app/register?step=setup&edit=truer")
            page.get_by_label("First Name").fill("Success")
            page.get_by_label("Last Name").fill("KC")
            page.get_by_label("Email Address").fill(email_address)
            page.get_by_label("Phone Number").fill("9749720453")
            page.locator("input[name='password']").fill("Ram123asd.")
            page.locator("input[name='confirmPassword']").fill("Ram123asd.")

            #page.get_by_label("Confirm Password").fill("Ram123asd.")
            page.get_by_role("button", name="Next").click()
        
        
            #for OTP

            print("Waiting for email OTP...")

            otp = input("Enter the 6-digit OTP: ")

            otp_inputs = page.locator('input[maxlength="1"]')

            for i, digit in enumerate(otp):
                otp_inputs.nth(i).fill(digit)

            page.get_by_role("button", name="Verify Code").click()
        
        
        
            #Agency Deatils
            page.get_by_label("Name").fill("Naya Agency")
            page.get_by_label("Role in Agency").fill("Dev")
            page.get_by_label("Email Address").fill("thiismyagencymail@gmail.com")
            page.get_by_label("Website").fill("NayaAgency.com.np")
            page.get_by_label("Address").fill("Kupandole")
            page.get_by_label("Region of Operation").select_option("Test")
            page.get_by_label("Region of Operation").select_option(index=8)
            page.get_by_role("button", name="Next").click()
                
        
        
        #Professinal Experience
            page.get_by_label("Years of Experience").select_option("2 years")
            page.get_by_label("Years of Experience").select_option(index=1)
            page.get_by_label("Number of Students Recruited Annually").fill("600")
            page.get_by_label("Focus Area").fill("Undergraduate")
            page.get_by_label("Success Metrics").fill("80")
            page.get_by_label("Career Counseling").check()
            page.get_by_label("Test Prepration").check()
            page.get_by_role("button", name="Next").click()
        
        
        
        #Verification and Preferences
            page.get_by_label("Business Registration Number").fill("123456789")
            page.get_by_label("Preferred Countries").select_option("Test")
            page.get_by_label("Preferred Countries").select_option(index=8)
            page.get_by_label("Universities").check()
            page.get_by_label("Other").check()
            page.get_by_label("Upload").set_input_files(r"C:\Users\Success\Pictures\indu.jpg")
            page.get_by_role("button", name="Submit").click()
        
    
    finally:
        input("Press Enter to close...")
        browser.close()
    