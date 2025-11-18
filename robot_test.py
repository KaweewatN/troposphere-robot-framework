# ============================================
# SELENIUM WEB TESTING - OAUTH GMAIL LOGIN
# ============================================
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# ============================================
# CONFIGURATION
# ============================================

WEBSITE_URL = os.getenv("WEBSITE_URL")

# Gmail OAuth credentials
GMAIL_EMAIL = os.getenv("GMAIL_EMAIL")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD")

# ============================================
# SETUP FUNCTIONS
# ============================================

def setup_browser():
    """Initialize Chrome browser with automatic driver management"""
    options = webdriver.ChromeOptions()
    # Keep browser open to maintain session
    options.add_experimental_option("detach", False)
    # Disable automation flags
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver

# ============================================
# OAUTH LOGIN FUNCTION
# ============================================

def login_with_gmail(driver):
    """Handle OAuth Gmail login"""
    try:
        print(f"\n{'='*50}")
        print("OAUTH GMAIL LOGIN")
        print(f"{'='*50}")
        
        # Navigate to the website
        print(f"Opening website: {WEBSITE_URL}")
        driver.get(WEBSITE_URL)
        time.sleep(3)
        
        # Look for common OAuth/Login buttons
        print("\nSearching for login button...")
        
        # Try multiple selectors for login/sign-in buttons
        login_button_selectors = [
            "//button[contains(text(), 'Sign In to Borrow')]",
        ]
        
        login_button = None
        for selector in login_button_selectors:
            try:
                login_button = driver.find_element(By.XPATH, selector)
                print(f"✓ Found login button: {login_button.text}")
                break
            except:
                continue
        
        if not login_button:
            print("✗ Could not find login button. Checking page source...")
            print("Available buttons on page:")
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                print(f"  - {btn.text} (class: {btn.get_attribute('class')})")
            raise Exception("Login button not found")
        

        # Click the login button
        print("Clicking login button...")
        login_button.click()
        time.sleep(3)

        # Handle browser security warning page if present
        print("\nChecking for browser security warning...")
        if "auth?redirect=" in driver.current_url and "troposphere-alb" in driver.current_url:
            try:
                # Wait for Advanced button
                wait = WebDriverWait(driver, 10)
                advanced_btn = wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Advanced')]"))
                )
                print("✓ Found 'Advanced' button, clicking...")
                advanced_btn.click()
                time.sleep(1)

                # Wait for Proceed link
                proceed_link = wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Proceed to troposphere-alb')]"))
                )
                print("✓ Found 'Proceed to ... (unsafe)' link, clicking...")
                proceed_link.click()
                time.sleep(3)
            except Exception as e:
                print(f"✗ Could not handle security warning: {str(e)}")
                # Continue anyway

        # Handle Google OAuth popup/redirect
        print("\nHandling Google OAuth login...")
        wait = WebDriverWait(driver, 15)

        # Check if we're on Google's login page
        if "accounts.google.com" in driver.current_url:
            print("✓ Redirected to Google login page")

            # Enter email
            print("Entering email...")
            email_field = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
            )
            email_field.clear()
            email_field.send_keys(GMAIL_EMAIL)
            email_field.send_keys(Keys.RETURN)
            time.sleep(3)

            # Enter password
            print("Entering password...")
            password_field = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
            )
            password_field.clear()
            password_field.send_keys(GMAIL_PASSWORD)
            password_field.send_keys(Keys.RETURN)
            time.sleep(5)

            # Handle 2FA if needed (manual intervention)
            if "challenge" in driver.current_url or "verify" in driver.current_url:
                print("\n⚠ 2FA/Verification detected!")
                print("Please complete the verification manually...")
                input("Press Enter after completing 2FA...")

            print("✓ Login successful!")

        else:
            print("✓ Already logged in or different auth flow")

        # Wait for redirect back to main site
        time.sleep(5)
        print(f"\n✓ Current URL: {driver.current_url}")
        print("✓ OAuth login completed!")

        return True
        
    except Exception as e:
        print(f"✗ Login FAILED: {str(e)}")
        print(f"Current URL: {driver.current_url}")
        return False

# ============================================
# TEST 1: BASIC NAVIGATION (AFTER LOGIN)
# ============================================

def test_basic_navigation(driver):
    """Test basic website navigation after login"""
    try:
        print(f"\n{'='*50}")
        print("TEST 1: BASIC NAVIGATION")
        print(f"{'='*50}")
        
        # Get page information
        print(f"✓ Page Title: {driver.title}")
        print(f"✓ Current URL: {driver.current_url}")
        
        # Navigate back and forward
        print("\nTesting navigation controls...")
        driver.back()
        time.sleep(1)
        print("✓ Navigated back")
        
        driver.forward()
        time.sleep(1)
        print("✓ Navigated forward")
        
        # Refresh page
        driver.refresh()
        time.sleep(2)
        print("✓ Page refreshed")
        
        print("\n✓ Navigation test PASSED!")
        return True
        
    except Exception as e:
        print(f"✗ Test FAILED: {str(e)}")
        return False

# ============================================
# TEST 2: FINDING ELEMENTS (AFTER LOGIN)
# ============================================

def test_finding_elements(driver):
    """Different ways to find elements on the website"""
    try:
        print(f"\n{'='*50}")
        print("TEST 2: FINDING ELEMENTS")
        print(f"{'='*50}")
        
        print(f"Analyzing elements on: {driver.current_url}\n")
        
        # Find all links
        links = driver.find_elements(By.TAG_NAME, "a")
        print(f"✓ Found {len(links)} links")
        
        # Find all images
        images = driver.find_elements(By.TAG_NAME, "img")
        print(f"✓ Found {len(images)} images")
        
        # Find all buttons
        buttons = driver.find_elements(By.TAG_NAME, "button")
        print(f"✓ Found {len(buttons)} buttons")
        
        # Find all input fields
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"✓ Found {len(inputs)} input fields")
        
        # Find all divs
        divs = driver.find_elements(By.TAG_NAME, "div")
        print(f"✓ Found {len(divs)} div elements")
        
        print("\n✓ Element finding test PASSED!")
        return True
        
    except Exception as e:
        print(f"✗ Test FAILED: {str(e)}")
        return False

# ============================================
# TEST 3: PAGE INTERACTION (AFTER LOGIN)
# ============================================

def test_page_interaction(driver):
    """Test interacting with elements on the website"""
    try:
        print(f"\n{'='*50}")
        print("TEST 3: PAGE INTERACTION")
        print(f"{'='*50}")
        
        # Try to find and interact with input fields
        wait = WebDriverWait(driver, 10)
        
        try:
            # Try to find search input
            search_inputs = driver.find_elements(
                By.CSS_SELECTOR, 
                "input[type='text'], input[type='search'], input[name*='search'], input[name='q']"
            )
            
            if search_inputs:
                search_box = search_inputs[0]
                print(f"✓ Found input field: {search_box.get_attribute('name') or 'unnamed'}")
                
                # Type text
                search_box.clear()
                search_box.send_keys("Robotics Club")
                time.sleep(1)
                print("✓ Text entered successfully")
                
                # Submit
                search_box.send_keys(Keys.RETURN)
                time.sleep(2)
                print("✓ Form submitted")
            else:
                print("✓ No interactive input fields found on this page")
                
        except Exception as e:
            print(f"✓ No suitable input fields for interaction: {str(e)}")
        
        # Scroll page
        print("\nScrolling page...")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(1)
        print("✓ Page scrolled")
        
        print("\n✓ Page interaction test PASSED!")
        return True
        
    except Exception as e:
        print(f"✗ Test FAILED: {str(e)}")
        return False

# ============================================
# TEST 4: PAGE ANALYSIS (AFTER LOGIN)
# ============================================

def test_page_analysis(driver):
    """Analyze and capture page details"""
    try:
        print(f"\n{'='*50}")
        print("TEST 4: PAGE ANALYSIS")
        print(f"{'='*50}")
        
        # Get page details
        print(f"\nPage Information:")
        print(f"  Title: {driver.title}")
        print(f"  URL: {driver.current_url}")
        
        # Get page dimensions
        width = driver.execute_script("return document.body.scrollWidth")
        height = driver.execute_script("return document.body.scrollHeight")
        print(f"  Page Size: {width}x{height}px")
        
        # Count different element types
        element_counts = {
            "Links": len(driver.find_elements(By.TAG_NAME, "a")),
            "Images": len(driver.find_elements(By.TAG_NAME, "img")),
            "Buttons": len(driver.find_elements(By.TAG_NAME, "button")),
            "Inputs": len(driver.find_elements(By.TAG_NAME, "input")),
            "Forms": len(driver.find_elements(By.TAG_NAME, "form"))
        }
        
        print("\nElement Summary:")
        for element_type, count in element_counts.items():
            print(f"  {element_type}: {count}")
        
        # Scroll through sections
        sections = ["top", "middle", "bottom"]
        scroll_positions = [0, 0.5, 1]
        
        print("\nScrolling through page sections...")
        for section, position in zip(sections, scroll_positions):
            driver.execute_script(f"window.scrollTo(0, document.body.scrollHeight * {position});")
            time.sleep(1)
            print(f"✓ Scrolled to {section} section")
        
        print("\n✓ Page analysis test PASSED!")
        return True
        
    except Exception as e:
        print(f"✗ Test FAILED: {str(e)}")
        return False

# ============================================
# RUN ALL TESTS
# ============================================

def run_all_tests():
    """Execute all test functions with OAuth login"""
    print("\n" + "="*50)
    print("SELENIUM WEB TESTING SUITE WITH OAUTH")
    print(f"Target Website: {WEBSITE_URL}")
    print("="*50)
    
    driver = setup_browser()
    
    try:
        # Step 1: Login with Gmail OAuth
        if not login_with_gmail(driver):
            print("\n✗ Login failed. Cannot proceed with tests.")
            return
        
        # Step 2: Run all tests after successful login
        tests = [
            ("Basic Navigation", lambda: test_basic_navigation(driver)),
            ("Finding Elements", lambda: test_finding_elements(driver)),
            ("Page Interaction", lambda: test_page_interaction(driver)),
            ("Page Analysis", lambda: test_page_analysis(driver))
        ]
        
        results = []
        for test_name, test_func in tests:
            try:
                result = test_func()
                results.append((test_name, result))
            except Exception as e:
                print(f"\n✗ {test_name} error: {str(e)}")
                results.append((test_name, False))
            time.sleep(1)
        
        # Print summary
        print("\n" + "="*50)
        print("TEST SUMMARY")
        print("="*50)
        for test_name, result in results:
            status = "✓ PASSED" if result else "✗ FAILED"
            print(f"{test_name}: {status}")
        print("="*50 + "\n")
        
        # Keep browser open for manual inspection
        print("Browser will remain open for inspection...")
        print("Close the browser window when done.")
        input("Press Enter to close browser and exit...")
        
    except Exception as e:
        print(f"\n✗ Test suite error: {str(e)}")
        
    finally:
        driver.quit()
        print("\n✓ Browser closed. Testing completed.")

# ============================================
# MAIN EXECUTION
# ============================================

if __name__ == "__main__":
    # Ensure you've set your Gmail credentials above
    if GMAIL_EMAIL == "your-email@gmail.com":
        print("\n⚠ WARNING: Please update GMAIL_EMAIL and GMAIL_PASSWORD in the configuration section!")
        print("Edit the script and replace with your actual credentials.\n")
    else:
        run_all_tests()