from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    email_address = "nanabe8386@beykoo.com"


    try:

            page.goto("https://authorized-partner.vercel.app/register?step=setup&edit=truer")
            page.get_by_label("First Name").fill("Meo")
            page.get_by_label("Last Name").fill("Shresth")
            page.get_by_label("Email Address", exact=True).fill(email_address)
            page.get_by_label("Phone Number").fill("9237578889")
            page.locator("input[name='password']").fill("Ram123asd.")
            page.locator("input[name='confirmPassword']").fill("Ram123asd.")
            page.get_by_role("button", name="Next").click()
        
        
            #for OTP

            print("Waiting for email OTP...")

            otp = input("Enter the 6-digit OTP: ")

            otp_inputs = page.locator("input[autocomplete='one-time-code']")
            print(otp_inputs.count())
            otp_inputs.fill(otp)

            page.get_by_role("button", name="Verify Code").click()
        
        
        
            #Agency Deatils
            page.get_by_label("Name").fill("Naya Agency")
            page.get_by_label("Role in Agency").fill("Dev")
            page.get_by_label("Email Address", exact=True).fill("thiismyagencymail@gmail.com")
            page.get_by_label("Website").fill("NayaAgency.com.np")
            page.get_by_label("Address", exact=True).fill("Kupandole")
            # CHANGED: Open the custom dropdown
            page.get_by_label("Region of Operation").click()

# CHANGED: Wait for the Test option to appear
            test_option = page.get_by_text("Test", exact=True)
            test_option.wait_for(state="visible", timeout=10000)

# CHANGED: Select Test
            test_option.click()

            page.wait_for_timeout(1000)

            print("Region selected:", page.get_by_label("Region of Operation").inner_text())
            page.get_by_role("button", name="Next").click()
            page.wait_for_timeout(3000)
                
        
        
        #Professinal Experience
            page.get_by_label("Years of Experience").select_option(index=1)
            page.get_by_label("Number of Students Recruited Annually").fill("600")
            page.get_by_label("Focus Area").fill("Undergraduate")
            page.get_by_label("Success Metrics").fill("80")
            page.get_by_label("Career Counseling").check()
            page.get_by_label("Test Prepration").check()
            page.get_by_role("button", name="Next").click()
        
        
        
        #Verification and Preferences
            page.get_by_label("Business Registration Number").fill("123456789")
            page.get_by_label("Preferred Countries").select_option(index=8)
            page.get_by_label("Universities").check()
            page.get_by_label("Other").check()
            page.get_by_label("Upload").set_input_files(r"C:\Users\Success\Pictures\indu.jpg")
            page.get_by_role("button", name="Submit").click()
        
    
    except Exception as e:
        print("ERROR:", repr(e))
        page.screenshot(path="error_screenshot.png", full_page=True)

    finally:
        input("Press Enter to close...")
        browser.close()
    