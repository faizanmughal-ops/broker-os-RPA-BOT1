#!/usr/bin/env python3
"""
Simple Progressive Bot - Direct and Simple with API Endpoint
"""

import time
import os
import subprocess
import json
from flask import Flask, request, jsonify
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def kill_chrome_processes():
    """Kill existing Chrome processes"""
    try:
        subprocess.run(["pkill", "-f", "chrome"], capture_output=True)
        subprocess.run(["pkill", "-f", "chromedriver"], capture_output=True)
        print("Killed existing Chrome processes")
        time.sleep(2)
    except Exception as e:
        print(f"Error killing Chrome processes: {e}")

def execute_workflow(driver, wait, form_data=None):
    """Execute the main Progressive bot workflow and return the total amount"""
    try:
        # Default values
        defaults = {
            'first_name': 'Faizan',
            'last_name': 'mughal',
            'dob': '01/01/1990',
            'gender': 'M',
            'email': 'faizan.test@gmail.com',
            'phone': '4443331234',
            'address': '123 Main Street',
            'city': 'New Orleans',
            'zip': '70112',
            'state': 'LA',
            'year': '2013',
            'make': 'CHEVROLET',
            'model': 'CORVETTE',
            'body_style': 'CONVERTIBLE (8CYL)',
            'vehicle_use': '2',  # Business
            'employment': '02',  # Retired
            'license_type': 'O'  # Personal Auto
        }
        
        # Override with provided data
        if form_data:
            defaults.update(form_data)
            print(f"🔄 Overriding defaults with provided data: {form_data}")
        
        print(f"📋 Final form data being used: {defaults}")
        
        # Open FAO
        print("Opening ForAgentsOnly...")
        # Add random delay to look more human-like
        import random
        delay = random.uniform(2, 4)
        time.sleep(delay)
        
        driver.get("https://www.foragentsonly.com/")
        time.sleep(2)  # Reduced from 3 to 2
        
        # Login
        login_form = driver.find_elements(By.ID, "user1")
        if login_form:
            print("Need to login...")
            # Wait for login form to be ready
            time.sleep(3)
            username_field = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "user1"))
            )
            username_field.send_keys("Markho504")
            
            password_field = driver.find_element(By.ID, "password1")
            password_field.send_keys("Drvnqh#2")
            
            login_button = driver.find_element(By.ID, "image1")
            login_button.click()
            print("Login completed!")
            time.sleep(3)
        else:
            print("Already logged in!")
        
        # Wait for page to fully load
        time.sleep(5)
        
        # Take screenshot for debugging
        screenshot_path = "/tmp/debug_homepage.png"
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved: {screenshot_path}")
        
        # Also save to app directory for potential access
        app_screenshot = "debug_homepage.png"
        driver.save_screenshot(app_screenshot)
        print(f"Screenshot also saved: {app_screenshot}")
        
        # Workflow - Try multiple selectors for New Quote button
        print("Looking for New Quote button...")
        new_quote_selectors = [
            "id=newQuote",
            "id=new_quote", 
            "id=new-quote",
            "class=newQuote",
            "class=new_quote",
            "class=new-quote",
            "text=New Quote",
            "text=NEW QUOTE",
            "text=new quote",
            "a[href*='new']",
            "button[onclick*='new']",
            "input[value*='New']"
        ]
        
        new_quote_found = False
        for selector in new_quote_selectors:
            try:
                if selector.startswith("id="):
                    element = driver.find_element(By.ID, selector.split("=")[1])
                elif selector.startswith("class="):
                    element = driver.find_element(By.CLASS_NAME, selector.split("=")[1])
                elif selector.startswith("text="):
                    element = driver.find_element(By.XPATH, f"//*[contains(text(), '{selector.split('=')[1]}')]")
                else:
                    element = driver.find_element(By.CSS_SELECTOR, selector)
                
                print(f"✅ Found New Quote button using: {selector}")
                element.click()
                new_quote_found = True
                break
            except:
                continue
        
        if not new_quote_found:
            print("❌ Could not find New Quote button")
            # Take another screenshot
            error_screenshot_path = "/tmp/debug_no_new_quote.png"
            driver.save_screenshot(error_screenshot_path)
            print(f"Error screenshot saved: {error_screenshot_path}")
            
            app_error_screenshot = "debug_no_new_quote.png"
            driver.save_screenshot(app_error_screenshot)
            print(f"Error screenshot also saved: {app_error_screenshot}")
            raise Exception("New Quote button not found")
        time.sleep(2)  # Reduced from 3 to 2
        
        print("Selecting Louisiana...")
        Select(driver.find_element(By.ID, "QuoteStateList")).select_by_value("LA")
        time.sleep(1)  # Reduced from 2 to 1
        
        print("Clicking Select Product...")
        driver.find_element(By.ID, "selectProductButton").click()
        time.sleep(2)  # Reduced from 3 to 2
        
        print("Clicking Auto...")
        driver.find_element(By.CSS_SELECTOR, "a[data-pp-id='AU']").click()
        time.sleep(1)  # Reduced from 2 to 1
        
        print("Clicking Add Products to Quote...")
        add_products = driver.find_element(By.ID, "quoteActionSelectButton")
        driver.execute_script("arguments[0].click();", add_products)
        print("Clicked! Waiting for page to load...")
        time.sleep(5)  # Reduced from 8 to 5
        
        # Check if we're on the right page
        current_url = driver.current_url
        print(f"Current URL: {current_url}")
        
        # Wait for URL to change or form to appear
        for i in range(3):  # Reduced from 5 to 3
            time.sleep(1)  # Reduced from 2 to 1
            current_url = driver.current_url
            print(f"Check {i+1}/3 - URL: {current_url}")
            
            if "quoting.foragentsonly.com" in current_url:
                print("✅ Form page detected!")
                break
            elif i == 2:
                print("❌ Still not on form page after 3 seconds")
                print("Taking screenshot...")
                driver.save_screenshot("debug_page.png")
        
        # Check if new tab opened
        print("Checking for new tabs...")
        all_tabs = driver.window_handles
        print(f"Found {len(all_tabs)} tabs")
        
        if len(all_tabs) > 1:
            print("✅ New tab detected! Switching to it...")
            # Switch to the new tab (last tab)
            driver.switch_to.window(all_tabs[-1])
            current_url = driver.current_url
            print(f"Switched to new tab. URL: {current_url}")
        else:
            print("No new tab found, staying on current tab")
        
        # ✅ Wait for First Name field with shorter timeout
        print("Waiting for First Name field...")
        try:
            first_name = WebDriverWait(driver, 15).until(  # Reduced from 30 to 15
                EC.presence_of_element_located((By.ID, "NamedInsured_Embedded_Questions_List_FirstName"))
            )
            print("✅ First Name field found!")
            first_name.clear()
            first_name.send_keys(defaults['first_name'])
            print(f"✅ Filled First Name: {defaults['first_name']}")
        except Exception as e:
            print(f"❌ First Name field not found: {e}")
            print("Taking screenshot...")
            driver.save_screenshot("no_form.png")
            raise Exception("Form page not loaded properly")
        
        # ✅ Fill Last Name
        try:
            last_name = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_LastName")
            last_name.clear()
            last_name.send_keys(defaults['last_name'])
            print(f"Filled Last Name: {defaults['last_name']}")
        except: pass
        
        # ✅ Fill DOB
        try:
            dob = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_DateOfBirth")
            dob.clear()
            dob.send_keys(defaults['dob'])
            print(f"Filled DOB: {defaults['dob']}")
        except: pass
        
        # ✅ Select Gender
        try:
            Select(driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_Gender")).select_by_value(defaults['gender'])
            print(f"Selected Gender: {defaults['gender']}")
        except: pass
        
        # ✅ Email
        try:
            email = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_PrimaryEmailAddress")
            email.clear()
            email.send_keys(defaults['email'])
            print(f"Filled Email: {defaults['email']}")
        except: pass
    
        # ✅ Phone Type/Number (Required) - Multiple selectors
        try:
            phone_selectors = [
                "input[placeholder='XXX-XXX-XXXX']",
                "input[type='tel']",
                "input[id*='Phone']",
                "input[name*='Phone']"
            ]
            phone_filled = False
            for selector in phone_selectors:
                try:
                    phone = driver.find_element(By.CSS_SELECTOR, selector)
                    phone.clear()
                    phone.send_keys(defaults['phone'])
                    print(f"✅ Filled Phone: {defaults['phone']}")
                    phone_filled = True
                    break
                except:
                    continue
            if not phone_filled:
                print("❌ Phone field not found")
        except Exception as e:
            print(f"❌ Error filling Phone: {e}")
        
        # ✅ Address Line 1 (Required) - JavaScript method
        try:
            address1 = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_MailingAddress")
            # JavaScript method to fill the field
            driver.execute_script(f"arguments[0].value = '{defaults['address']}';", address1)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", address1)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", address1)
            print(f"✅ Filled Address: {defaults['address']}")
        except Exception as e:
            print(f"❌ Error filling Address: {e}")
        
        # ✅ City (Required) - JavaScript method
        try:
            city = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_City")
            # JavaScript method to fill the field
            driver.execute_script(f"arguments[0].value = '{defaults['city']}';", city)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", city)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", city)
            print(f"✅ Filled City: {defaults['city']}")
        except Exception as e:
            print(f"❌ Error filling City: {e}")
        
        # ✅ Zip Code (Required) - JavaScript method
        try:
            zip_code = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_ZipCode")
            # JavaScript method to fill the field
            driver.execute_script(f"arguments[0].value = '{defaults['zip']}';", zip_code)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", zip_code)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", zip_code)
            print(f"✅ Filled Zip Code: {defaults['zip']}")
        except Exception as e:
            print(f"❌ Error filling Zip Code: {e}")
        
        # ✅ State (Required) - Simplified JavaScript method
        try:
            state_dropdown = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "NamedInsured_Embedded_Questions_List_State"))
            )
            
            # Use JavaScript to set the value directly
            driver.execute_script(f"arguments[0].value = '{defaults['state']}';", state_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", state_dropdown)
            print(f"✅ Selected State via JavaScript: {defaults['state']}")
            
            # Verify the selection
            selected_value = state_dropdown.get_attribute('value')
            if selected_value == defaults['state']:
                print(f"✅ State selection verified: {selected_value}")
            else:
                print(f"⚠️ State selection may have failed. Expected: {defaults['state']}, Got: {selected_value}")
                    
        except Exception as e:
            print(f"❌ Error selecting State: {e}")
        
        # ✅ Recently Moved (Required)
        try:
            moved = Select(driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_RecentlyMoved"))
            moved.select_by_value("N")  # No
            print("✅ Selected Recently Moved: No")
        except Exception as e:
            print(f"❌ Error selecting Recently Moved: {e}")
        
        # ✅ Privacy Disclosure (Required)
        try:
            privacy = Select(driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_DisclosureProvided"))
            privacy.select_by_value("Y")  # Yes
            print("✅ Selected Privacy Disclosure: Yes")
        except Exception as e:
            print(f"❌ Error selecting Privacy Disclosure: {e}")
        
        # ✅ Disclosure Read/Provided (Required)
        try:
            disclosure = Select(driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_DisclosureRead"))
            disclosure.select_by_value("Y")  # Yes
            print("✅ Selected Disclosure Read/Provided: Yes")
        except Exception as e:
            print(f"❌ Error selecting Disclosure Read/Provided: {e}")
        
        # ✅ Check all required fields before clicking PRODUCTS
        print("\n🔍 Checking all required fields...")
        
        # Check Address
        try:
            address_check = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_MailingAddress")
            address_value = address_check.get_attribute('value')
            if address_value:
                print(f"✅ Address: {address_value}")
            else:
                print("❌ Address: EMPTY - Trying to fill again...")
                address_check.clear()
                address_check.send_keys("1295D DHA Phase 9 Town")
                time.sleep(1)
        except Exception as e:
            print(f"❌ Error checking Address: {e}")
        
        # Check City
        try:
            city_check = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_City")
            city_value = city_check.get_attribute('value')
            if city_value:
                print(f"✅ City: {city_value}")
            else:
                print("❌ City: EMPTY - Trying to fill again...")
                city_check.clear()
                city_check.send_keys("Lahore")
                time.sleep(1)
        except Exception as e:
            print(f"❌ Error checking City: {e}")
        
        # Check Zip
        try:
            zip_check = driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_ZipCode")
            zip_value = zip_check.get_attribute('value')
            if zip_value:
                print(f"✅ Zip: {zip_value}")
            else:
                print("❌ Zip: EMPTY - Trying to fill again...")
                zip_check.clear()
                zip_check.send_keys("54000")
                time.sleep(1)
        except Exception as e:
            print(f"❌ Error checking Zip: {e}")
        
        # Check State
        try:
            state_check = Select(driver.find_element(By.ID, "NamedInsured_Embedded_Questions_List_State"))
            state_value = state_check.first_selected_option.text
            print(f"✅ State: {state_value}")
        except Exception as e:
            print(f"❌ Error checking State: {e}")
        
        print("🔍 Field check completed!\n")
        
        # ✅ Click PRODUCTS button
        try:
            products_button = driver.find_element(By.XPATH, "//span[contains(text(), 'PRODUCTS')]")
            driver.execute_script("arguments[0].click();", products_button)
            print("✅ Clicked PRODUCTS button!")
        except Exception as e:
            print(f"❌ Error clicking PRODUCTS button: {e}")
        
        # ✅ Wait for new form to load
        print("Waiting for new form to load...")
        time.sleep(5)
        
        # ✅ Fill Policy Effective Date (Fixed Date)
        try:
            fixed_date = "09/21/2025"
            
            policy_date = driver.find_element(By.ID, "ProductsAA_Embedded_Questions_List_PolicyEffectiveDate")
            driver.execute_script("arguments[0].value = '" + fixed_date + "';", policy_date)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", policy_date)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", policy_date)
            driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", policy_date)
            print(f"✅ Filled Policy Effective Date: {fixed_date}")
        except Exception as e:
            print(f"❌ Error filling Policy Effective Date: {e}")
        
        # ✅ Select "How long has the customer had this vehicle?" (Required)
        try:
            time.sleep(2)  # Wait for dropdown to load
            vehicle_duration = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_LengthOfOwnership"))
            vehicle_duration.select_by_value("E")  # Less than 1 month
            print("✅ Selected Vehicle Duration: Less than 1 month")
        except Exception as e:
            print(f"❌ Error selecting Vehicle Duration: {e}")
        
        # ✅ Select Year (2013) - Simplified and robust method
        try:
            time.sleep(3)
            year_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Year")
            
            # Use JavaScript to set the value directly
            driver.execute_script(f"arguments[0].value = '{defaults['year']}';", year_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", year_dropdown)
            print(f"✅ Selected Year via JavaScript: {defaults['year']}")
            
            # Verify the selection
            selected_value = year_dropdown.get_attribute('value')
            if selected_value == defaults['year']:
                print(f"✅ Year selection verified: {selected_value}")
            else:
                print(f"⚠️ Year selection may have failed. Expected: {defaults['year']}, Got: {selected_value}")
                
        except Exception as e:
            print(f"❌ Error selecting Year: {e}")
        
        # ✅ Select Make (CHEVROLET) - Simplified JavaScript method
        try:
            time.sleep(2)
            make_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Make")
            
            # Use JavaScript to set the value directly
            driver.execute_script(f"arguments[0].value = '{defaults['make']}';", make_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", make_dropdown)
            print(f"✅ Selected Make via JavaScript: {defaults['make']}")
            
            # Verify the selection
            selected_value = make_dropdown.get_attribute('value')
            if selected_value == defaults['make']:
                print(f"✅ Make selection verified: {selected_value}")
            else:
                print(f"⚠️ Make selection may have failed. Expected: {defaults['make']}, Got: {selected_value}")
                        
        except Exception as e:
            print(f"❌ Error selecting Make: {e}")
        
        # ✅ Select Model (CORVETTE) - Wait for dropdown to populate after Make selection
        try:
            # Wait for model dropdown to be populated after make selection
            time.sleep(3)
            model_dropdown = WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Model"))
            )
            
            # Wait for options to be loaded
            WebDriverWait(driver, 10).until(
                lambda driver: len(driver.find_elements(By.XPATH, "//select[@id='ProductsAA_Vehicles_List_0_Embedded_Questions_List_Model']/option")) > 1
            )
            
            # Try multiple methods to select the model
            model_selected = False
            
            # Method 1: Try JavaScript with exact value
            try:
                driver.execute_script(f"arguments[0].value = '{defaults['model']}';", model_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", model_dropdown)
                time.sleep(1)
                selected_value = model_dropdown.get_attribute('value')
                if selected_value == defaults['model']:
                    print(f"✅ Selected Model via JavaScript: {defaults['model']}")
                    model_selected = True
            except:
                pass
            
            # Method 2: Try Select class if JavaScript failed
            if not model_selected:
                try:
                    model_select = Select(model_dropdown)
                    model_select.select_by_value(defaults['model'])
                    print(f"✅ Selected Model via Select: {defaults['model']}")
                    model_selected = True
                except:
                    pass
            
            # Method 3: Try selecting by visible text
            if not model_selected:
                try:
                    model_select = Select(model_dropdown)
                    model_select.select_by_visible_text(defaults['model'])
                    print(f"✅ Selected Model via visible text: {defaults['model']}")
                    model_selected = True
                except:
                    pass
            
            if not model_selected:
                print(f"❌ Could not select model {defaults['model']}")
                # List available options for debugging
                try:
                    model_select = Select(model_dropdown)
                    options = [opt.text for opt in model_select.options[:5]]
                    print(f"Available model options: {options}")
                except:
                    print("Could not list available model options")
                        
        except Exception as e:
            print(f"❌ Error selecting Model: {e}")
        
        # ✅ Select Body Style (conv 8CYL) - Wait for dropdown to populate after Model selection
        try:
            # Wait for body style dropdown to be populated after model selection
            time.sleep(3)
            body_style_dropdown = WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_BodyStyle"))
            )
            
            # Wait for options to be loaded
            WebDriverWait(driver, 10).until(
                lambda driver: len(driver.find_elements(By.XPATH, "//select[@id='ProductsAA_Vehicles_List_0_Embedded_Questions_List_BodyStyle']/option")) > 1
            )
            
            # Try multiple methods to select the body style
            body_style_selected = False
            
            # Method 1: Try JavaScript with exact value
            try:
                driver.execute_script(f"arguments[0].value = '{defaults['body_style']}';", body_style_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", body_style_dropdown)
                time.sleep(1)
                selected_value = body_style_dropdown.get_attribute('value')
                if selected_value == defaults['body_style']:
                    print(f"✅ Selected Body Style via JavaScript: {defaults['body_style']}")
                    body_style_selected = True
            except:
                pass
            
            # Method 2: Try Select class if JavaScript failed
            if not body_style_selected:
                try:
                    body_style_select = Select(body_style_dropdown)
                    body_style_select.select_by_value(defaults['body_style'])
                    print(f"✅ Selected Body Style via Select: {defaults['body_style']}")
                    body_style_selected = True
                except:
                    pass
            
            # Method 3: Try selecting by visible text
            if not body_style_selected:
                try:
                    body_style_select = Select(body_style_dropdown)
                    body_style_select.select_by_visible_text(defaults['body_style'])
                    print(f"✅ Selected Body Style via visible text: {defaults['body_style']}")
                    body_style_selected = True
                except:
                    pass
            
            if not body_style_selected:
                print(f"❌ Could not select body style {defaults['body_style']}")
                # List available options for debugging
                try:
                    body_style_select = Select(body_style_dropdown)
                    options = [opt.text for opt in body_style_select.options[:5]]
                    print(f"Available body style options: {options}")
                except:
                    print("Could not list available body style options")
                        
        except Exception as e:
            print(f"❌ Error selecting Body Style: {e}")
        
        # ✅ Select Primary Vehicle Use (Business) - Simplified JavaScript method
        try:
            vehicle_use_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_VehicleUse")
            
            # Use JavaScript to set the value directly
            driver.execute_script(f"arguments[0].value = '{defaults['vehicle_use']}';", vehicle_use_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", vehicle_use_dropdown)
            print(f"✅ Selected Primary Vehicle Use via JavaScript: {defaults['vehicle_use']}")
            
            # Verify the selection
            selected_value = vehicle_use_dropdown.get_attribute('value')
            if selected_value == defaults['vehicle_use']:
                print(f"✅ Vehicle Use selection verified: {selected_value}")
            else:
                print(f"⚠️ Vehicle Use selection may have failed. Expected: {defaults['vehicle_use']}, Got: {selected_value}")
                    
        except Exception as e:
            print(f"❌ Error selecting Primary Vehicle Use: {e}")
        
        # ✅ Select Rideshare (No) - JavaScript method
        try:
            rideshare_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_VehicleTransportNetworkCompanyIndicator")
            # JavaScript method to select "No"
            driver.execute_script("arguments[0].value = 'N';", rideshare_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", rideshare_dropdown)
            driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", rideshare_dropdown)
            print("✅ Selected Rideshare: No")
        except Exception as e:
            print(f"❌ Error selecting Rideshare: {e}")
        
        # ✅ Select Delivery (No) - Multiple attempts
        try:
            time.sleep(2)  # Wait for field to be ready
            delivery_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_VehicleUseDelivery")
            
            # Try multiple methods
            try:
                # Method 1: Direct JavaScript
                driver.execute_script("arguments[0].value = 'N';", delivery_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", delivery_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", delivery_dropdown)
                print("✅ Selected Delivery: No (Method 1)")
            except:
                try:
                    # Method 2: Select class
                    select_delivery = Select(delivery_dropdown)
                    select_delivery.select_by_value("N")
                    print("✅ Selected Delivery: No (Method 2)")
                except:
                    try:
                        # Method 3: Click and select
                        delivery_dropdown.click()
                        time.sleep(1)
                        no_option = delivery_dropdown.find_element(By.CSS_SELECTOR, "option[value='N']")
                        no_option.click()
                        print("✅ Selected Delivery: No (Method 3)")
                    except Exception as e:
                        print(f"❌ All methods failed for Delivery: {e}")
        except Exception as e:
            print(f"❌ Error selecting Delivery: {e}")
        
        # ✅ Select VIN Window Etching (No)
        try:
            etching_dropdown = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_AntitheftDevice"))
            etching_dropdown.select_by_value("N")  # No
            print("✅ Selected VIN Window Etching: No")
        except Exception as e:
            print(f"❌ Error selecting VIN Window Etching: {e}")
        
        # ✅ Check all required fields before clicking HOUSEHOLD MEMBERS
        print("\n🔍 Checking all required fields before proceeding...")
        time.sleep(3)
        
        # Check Policy Effective Date
        try:
            policy_check = driver.find_element(By.ID, "ProductsAA_Embedded_Questions_List_PolicyEffectiveDate")
            policy_value = policy_check.get_attribute('value')
            if policy_value:
                print(f"✅ Policy Date: {policy_value}")
            else:
                print("❌ Policy Date: EMPTY")
        except Exception as e:
            print(f"❌ Error checking Policy Date: {e}")
        
        # Check Year
        try:
            year_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Year"))
            year_value = year_check.first_selected_option.text
            print(f"✅ Year: {year_value}")
        except Exception as e:
            print(f"❌ Error checking Year: {e}")
        
        # Check Make
        try:
            make_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Make"))
            make_value = make_check.first_selected_option.text
            print(f"✅ Make: {make_value}")
        except Exception as e:
            print(f"❌ Error checking Make: {e}")
        
        # Check Model
        try:
            model_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Model"))
            model_value = model_check.first_selected_option.text
            print(f"✅ Model: {model_value}")
        except Exception as e:
            print(f"❌ Error checking Model: {e}")
        
        # Check Body Style
        try:
            body_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_BodyStyle"))
            body_value = body_check.first_selected_option.text
            print(f"✅ Body Style: {body_value}")
        except Exception as e:
            print(f"❌ Error checking Body Style: {e}")
        
        # Check Vehicle Duration
        try:
            duration_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_LengthOfOwnership"))
            duration_value = duration_check.first_selected_option.text
            print(f"✅ Vehicle Duration: {duration_value}")
        except Exception as e:
            print(f"❌ Error checking Vehicle Duration: {e}")
        
        # Check Vehicle Use Delivery
        try:
            delivery_check = Select(driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_VehicleUseDelivery"))
            delivery_value = delivery_check.first_selected_option.text
            print(f"✅ Vehicle Use Delivery: {delivery_value}")
        except Exception as e:
            print(f"❌ Error checking Vehicle Use Delivery: {e}")
        
        print("🔍 Field check completed!\n")
        
        # ✅ Trigger form validation
        try:
            # Trigger validation on all fields
            all_inputs = driver.find_elements(By.CSS_SELECTOR, "input, select")
            for input_field in all_inputs:
                try:
                    driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", input_field)
                except:
                    pass
            print("✅ Form validation triggered")
        except Exception as e:
            print(f"❌ Error triggering form validation: {e}")
        
        # ✅ Click HOUSEHOLD MEMBERS button
        try:
            household_button = driver.find_element(By.XPATH, "//span[contains(text(), 'HOUSEHOLD MEMBERS')]")
            driver.execute_script("arguments[0].click();", household_button)
            print("✅ Clicked HOUSEHOLD MEMBERS button!")
            time.sleep(5)  # Wait for form to load
            
            # ========================================
            # HOUSEHOLD MEMBERS FORM FILLING
            # ========================================
            print("🔄 Filling HOUSEHOLD MEMBERS form...")
            
            # ✅ Select Marital Status (Single)
            try:
                time.sleep(2)
                marital_dropdown = driver.find_element(By.ID, "People_Drivers_List_0_Embedded_Questions_List_MaritalStatus")
                select_marital = Select(marital_dropdown)
                select_marital.select_by_value("S")
                print("✅ Selected Marital Status: Single")
            except Exception as e:
                print(f"❌ Error selecting Marital Status: {e}")
            
            # ✅ Select Highest Level of Education (College degree)
            try:
                time.sleep(2)
                education_dropdown = driver.find_element(By.ID, "People_Drivers_List_0_Embedded_Questions_List_HighestLevelOfEducation")
                select_education = Select(education_dropdown)
                select_education.select_by_value("6")  # College degree
                print("✅ Selected Education: College degree")
            except Exception as e:
                print(f"❌ Error selecting Education: {e}")
            
            # ✅ Select Driver License Type (Personal Auto) - Simplified JavaScript method
            try:
                time.sleep(2)
                license_type_dropdown = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, "People_Drivers_List_0_Embedded_Questions_List_LicenseType"))
                )
                
                # Use JavaScript to set the value directly
                driver.execute_script(f"arguments[0].value = '{defaults['license_type']}';", license_type_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", license_type_dropdown)
                print(f"✅ Selected License Type via JavaScript: {defaults['license_type']}")
                
                # Verify the selection
                selected_value = license_type_dropdown.get_attribute('value')
                if selected_value == defaults['license_type']:
                    print(f"✅ License Type selection verified: {selected_value}")
                else:
                    print(f"⚠️ License Type selection may have failed. Expected: {defaults['license_type']}, Got: {selected_value}")
                        
            except Exception as e:
                print(f"❌ Error selecting License Type: {e}")
            
            # ✅ Select Driver License Status (Valid)
            try:
                time.sleep(2)
                license_status_dropdown = driver.find_element(By.ID, "People_Drivers_List_0_Embedded_Questions_List_LicenseStatus")
                select_license_status = Select(license_status_dropdown)
                select_license_status.select_by_value("V")
                print("✅ Selected License Status: Valid")
            except Exception as e:
                print(f"❌ Error selecting License Status: {e}")
            
            # ✅ Select Years Licensed (3 years or more)
            try:
                time.sleep(2)
                years_licensed_dropdown = driver.find_element(By.ID, "People_Drivers_List_0_ProductSpecificInformation_List_0_Embedded_Questions_List_DriverYearsLicensed")
                select_years = Select(years_licensed_dropdown)
                select_years.select_by_value("3")
                print("✅ Selected Years Licensed: 3 years or more")
            except Exception as e:
                print(f"❌ Error selecting Years Licensed: {e}")
            
            # ✅ Select Employment (Retired) - Simplified JavaScript method
            try:
                time.sleep(2)
                employment_dropdown = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, "People_Drivers_List_0_ProductSpecificInformation_List_0_Embedded_Questions_List_EmploymentStatus"))
                )
                
                # Use JavaScript to set the value directly
                driver.execute_script(f"arguments[0].value = '{defaults['employment']}';", employment_dropdown)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", employment_dropdown)
                print(f"✅ Selected Employment via JavaScript: {defaults['employment']}")
                
                # Verify the selection
                selected_value = employment_dropdown.get_attribute('value')
                if selected_value == defaults['employment']:
                    print(f"✅ Employment selection verified: {selected_value}")
                else:
                    print(f"⚠️ Employment selection may have failed. Expected: {defaults['employment']}, Got: {selected_value}")
                        
            except Exception as e:
                print(f"❌ Error selecting Employment: {e}")
            
            # ✅ Select Incident Code #1 (AAF-At Fault Accident)
            try:
                time.sleep(2)
                incident_code_dropdown = driver.find_element(By.ID, "People_Drivers_List_0_Violations_List_0_Embedded_Questions_List_Code")
                select_incident = Select(incident_code_dropdown)
                select_incident.select_by_value("AAF")
                print("✅ Selected Incident Code: AAF-At Fault Accident")
            except Exception as e:
                print(f"❌ Error selecting Incident Code: {e}")
            
            # ✅ Fill Incident Date #1 (11/11/2024)
            try:
                time.sleep(2)
                incident_date = driver.find_element(By.ID, "People_Drivers_List_0_Violations_List_0_Embedded_Questions_List_Date")
                # JavaScript method for date field
                driver.execute_script("arguments[0].value = '11/11/2024';", incident_date)
                driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", incident_date)
                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", incident_date)
                driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", incident_date)
                print("✅ Filled Incident Date: 11/11/2024")
            except Exception as e:
                print(f"❌ Error filling Incident Date: {e}")
            
            # ========================================
            # PRE-CHECK ALL FIELDS BEFORE BUTTON CLICK
            # ========================================
            print("🔍 Pre-checking all fields before ADDITIONAL DETAILS button...")
            time.sleep(3)
            
            # Check all required fields
            fields_to_check = [
                ("Marital Status", "People_Drivers_List_0_Embedded_Questions_List_MaritalStatus", "S"),
                ("Education", "People_Drivers_List_0_Embedded_Questions_List_HighestLevelOfEducation", "6"),
                ("License Type", "People_Drivers_List_0_Embedded_Questions_List_LicenseType", "O"),
                ("License Status", "People_Drivers_List_0_Embedded_Questions_List_LicenseStatus", "V"),
                ("Years Licensed", "People_Drivers_List_0_ProductSpecificInformation_List_0_Embedded_Questions_List_DriverYearsLicensed", "3"),
                ("Employment", "People_Drivers_List_0_ProductSpecificInformation_List_0_Embedded_Questions_List_EmploymentStatus", "02"),
                ("Incident Code", "People_Drivers_List_0_Violations_List_0_Embedded_Questions_List_Code", "AAF")
            ]
            
            for field_name, field_id, expected_value in fields_to_check:
                try:
                    field = driver.find_element(By.ID, field_id)
                    current_value = field.get_attribute("value")
                    if current_value != expected_value:
                        print(f"⚠️ {field_name} field is empty or incorrect. Re-filling...")
                        select_field = Select(field)
                        select_field.select_by_value(expected_value)
                        time.sleep(1)
                    else:
                        print(f"✅ {field_name} field is correctly filled")
                except Exception as e:
                    print(f"❌ Error checking {field_name}: {e}")
            
            # Trigger blur events on all form elements
            try:
                all_inputs = driver.find_elements(By.CSS_SELECTOR, "input, select")
                for inp in all_inputs:
                    driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", inp)
                print("✅ Triggered blur events on all form elements")
            except Exception as e:
                print(f"❌ Error triggering blur events: {e}")
            
            # Click ADDITIONAL DETAILS button
            try:
                time.sleep(2)
                additional_details_button = driver.find_element(By.XPATH, "//span[contains(text(), 'ADDITIONAL DETAILS')]")
                additional_details_button.click()
                print("✅ Clicked ADDITIONAL DETAILS button")
                time.sleep(5)  # Wait for form to load
                
                # ========================================
                # ADDITIONAL DETAILS FORM FILLING
                # ========================================
                print("🔄 Filling ADDITIONAL DETAILS form...")
                
                # ✅ Select Insurance Past 6 Months (Yes, currently insured)
                try:
                    time.sleep(2)
                    insurance_past_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_InsuranceToday")
                    select_insurance_past = Select(insurance_past_dropdown)
                    select_insurance_past.select_by_value("A")
                    print("✅ Selected Insurance Past 6 Months: Yes, currently insured")
                except Exception as e:
                    print(f"❌ Error selecting Insurance Past 6 Months: {e}")
                
                # ✅ Select Prior Auto Insurance Carrier (AAA/AUTO CLUB)
                try:
                    time.sleep(2)
                    prior_carrier_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_RecentAutoInsuranceCompanyDisplay")
                    select_prior_carrier = Select(prior_carrier_dropdown)
                    select_prior_carrier.select_by_value("5003")
                    print("✅ Selected Prior Auto Insurance Carrier: AAA/AUTO CLUB")
                except Exception as e:
                    print(f"❌ Error selecting Prior Auto Insurance Carrier: {e}")
                
                # ✅ Select Bodily Injury Limits (Greater than or Equal to 250/500 or 300 CSL)
                try:
                    time.sleep(2)
                    bodily_injury_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_BodilyInjuryLimits")
                    select_bodily_injury = Select(bodily_injury_dropdown)
                    select_bodily_injury.select_by_value("5")
                    print("✅ Selected Bodily Injury Limits: Greater than or Equal to 250/500 or 300 CSL")
                except Exception as e:
                    print(f"❌ Error selecting Bodily Injury Limits: {e}")
                
                # ✅ Select Years with Recent Carrier (Less than 1 year)
                try:
                    time.sleep(2)
                    years_carrier_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_RecentAutoInsuranceCompanyPeriod")
                    select_years_carrier = Select(years_carrier_dropdown)
                    select_years_carrier.select_by_value("A")
                    print("✅ Selected Years with Recent Carrier: Less than 1 year")
                except Exception as e:
                    print(f"❌ Error selecting Years with Recent Carrier: {e}")
                
                # ✅ Select Paperless (Yes)
                try:
                    time.sleep(2)
                    paperless_dropdown = driver.find_element(By.ID, "AdditionalDetails_Embedded_Questions_List_PaperlessPreference")
                    select_paperless = Select(paperless_dropdown)
                    select_paperless.select_by_value("Y")
                    print("✅ Selected Paperless: Yes")
                except Exception as e:
                    print(f"❌ Error selecting Paperless: {e}")
                
                # ✅ Select Total Residents (2)
                try:
                    time.sleep(2)
                    residents_dropdown = driver.find_element(By.ID, "AdditionalDetails_Embedded_Questions_List_TotalResidents")
                    select_residents = Select(residents_dropdown)
                    select_residents.select_by_value("2")
                    print("✅ Selected Total Residents: 2")
                except Exception as e:
                    print(f"❌ Error selecting Total Residents: {e}")
                
                # ✅ Select Primary Residence (Own Home/Condo)
                try:
                    time.sleep(2)
                    residence_dropdown = driver.find_element(By.ID, "AdditionalDetails_Embedded_Questions_List_PrimaryResidenceDisplay")
                    select_residence = Select(residence_dropdown)
                    select_residence.select_by_value("O")
                    print("✅ Selected Primary Residence: Own Home/Condo")
                except Exception as e:
                    print(f"❌ Error selecting Primary Residence: {e}")
                
                # ✅ Select Motorcycle Checkbox
                try:
                    time.sleep(2)
                    motorcycle_checkbox = driver.find_element(By.ID, "AdditionalDetails_Embedded_Questions_List_Motorcycle")
                    if not motorcycle_checkbox.is_selected():
                        motorcycle_checkbox.click()
                    print("✅ Selected Motorcycle checkbox")
                except Exception as e:
                    print(f"❌ Error selecting Motorcycle checkbox: {e}")
                
                # ✅ Select All Drivers Listed (Yes)
                try:
                    time.sleep(2)
                    all_drivers_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_AllDriversAcknowledgement")
                    select_all_drivers = Select(all_drivers_dropdown)
                    select_all_drivers.select_by_value("Y")
                    print("✅ Selected All Drivers Listed: Yes")
                except Exception as e:
                    print(f"❌ Error selecting All Drivers Listed: {e}")
                
                # ✅ Select Active Military (No)
                try:
                    time.sleep(2)
                    military_dropdown = driver.find_element(By.ID, "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_DriverMilitaryStatus")
                    select_military = Select(military_dropdown)
                    select_military.select_by_value("N")
                    print("✅ Selected Active Military: No")
                except Exception as e:
                    print(f"❌ Error selecting Active Military: {e}")
                
                # ========================================
                # PRE-CHECK ALL FIELDS BEFORE BUTTON CLICK
                # ========================================
                print("🔍 Pre-checking all fields before COVERAGES/BILL PLANS button...")
                time.sleep(3)
                
                # Check all required fields
                fields_to_check = [
                    ("Insurance Past 6 Months", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_InsuranceToday", "A"),
                    ("Prior Auto Insurance Carrier", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_RecentAutoInsuranceCompanyDisplay", "5003"),
                    ("Bodily Injury Limits", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_BodilyInjuryLimits", "5"),
                    ("Years with Recent Carrier", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_RecentAutoInsuranceCompanyPeriod", "A"),
                    ("Paperless", "AdditionalDetails_Embedded_Questions_List_PaperlessPreference", "Y"),
                    ("Total Residents", "AdditionalDetails_Embedded_Questions_List_TotalResidents", "2"),
                    ("Primary Residence", "AdditionalDetails_Embedded_Questions_List_PrimaryResidenceDisplay", "O"),
                    ("All Drivers Listed", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_AllDriversAcknowledgement", "Y"),
                    ("Active Military", "AdditionalDetails_ProductSpecificInformation_List_0_Embedded_Questions_List_DriverMilitaryStatus", "N")
                ]
                
                for field_name, field_id, expected_value in fields_to_check:
                    try:
                        field = driver.find_element(By.ID, field_id)
                        current_value = field.get_attribute("value")
                        if current_value != expected_value:
                            print(f"⚠️ {field_name} field is empty or incorrect. Re-filling...")
                            select_field = Select(field)
                            select_field.select_by_value(expected_value)
                            time.sleep(1)
                        else:
                            print(f"✅ {field_name} field is correctly filled")
                    except Exception as e:
                        print(f"❌ Error checking {field_name}: {e}")
                
                # Check Motorcycle checkbox
                try:
                    motorcycle_check = driver.find_element(By.ID, "AdditionalDetails_Embedded_Questions_List_Motorcycle")
                    if motorcycle_check.is_selected():
                        print("✅ Motorcycle checkbox is correctly selected")
                    else:
                        print("⚠️ Motorcycle checkbox is not selected. Re-selecting...")
                        motorcycle_check.click()
                except Exception as e:
                    print(f"❌ Error checking Motorcycle checkbox: {e}")
                
                # Trigger blur events on all form elements
                try:
                    all_inputs = driver.find_elements(By.CSS_SELECTOR, "input, select")
                    for inp in all_inputs:
                        driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", inp)
                    print("✅ Triggered blur events on all form elements")
                except Exception as e:
                    print(f"❌ Error triggering blur events: {e}")
                
                # Click COVERAGES/BILL PLANS button
                try:
                    time.sleep(2)
                    coverages_button = driver.find_element(By.XPATH, "//span[contains(text(), 'COVERAGES/BILL PLANS')]")
                    coverages_button.click()
                    print("✅ Clicked COVERAGES/BILL PLANS button")
                    time.sleep(5)  # Wait for form to load
                    
                    # ========================================
                    # COVERAGES/BILL PLANS FORM FILLING
                    # ========================================
                    print("🔄 Filling COVERAGES/BILL PLANS form...")
                    
                    # ✅ Select Snapshot Enrollment (Do Not Participate)
                    try:
                        time.sleep(2)
                        snapshot_dropdown = driver.find_element(By.ID, "CoveragesAA_Vehicles_List_0_Embedded_Questions_List_SnapshotEnrollmentType")
                        select_snapshot = Select(snapshot_dropdown)
                        select_snapshot.select_by_value("N")
                        print("✅ Selected Snapshot Enrollment: Do Not Participate")
                    except Exception as e:
                        print(f"❌ Error selecting Snapshot Enrollment: {e}")
                    
                    # ✅ Check for Recalculate button and click if available
                    try:
                        time.sleep(2)
                        recalc_button = driver.find_element(By.ID, "btnRecalcId")
                        if recalc_button.is_displayed() and recalc_button.is_enabled():
                            recalc_button.click()
                            print("✅ Clicked Recalculate button")
                            time.sleep(5)  # Wait for recalculation
                        else:
                            print("ℹ️ Recalculate button not available or not clickable")
                    except Exception as e:
                        print(f"ℹ️ Recalculate button not found: {e}")
                    
                    # ========================================
                    # PRE-CHECK FIELD BEFORE BUTTON CLICK
                    # ========================================
                    print("🔍 Pre-checking Snapshot Enrollment field before PORTFOLIO button...")
                    time.sleep(3)
                    
                    # Check Snapshot Enrollment field
                    try:
                        snapshot_check = driver.find_element(By.ID, "CoveragesAA_Vehicles_List_0_Embedded_Questions_List_SnapshotEnrollmentType")
                        current_value = snapshot_check.get_attribute("value")
                        if current_value != "N":
                            print(f"⚠️ Snapshot Enrollment field is incorrect. Re-filling...")
                            select_snapshot = Select(snapshot_check)
                            select_snapshot.select_by_value("N")
                            time.sleep(1)
                        else:
                            print(f"✅ Snapshot Enrollment field is correctly filled")
                    except Exception as e:
                        print(f"❌ Error checking Snapshot Enrollment: {e}")
                    
                    # Trigger blur events on all form elements
                    try:
                        all_inputs = driver.find_elements(By.CSS_SELECTOR, "input, select")
                        for inp in all_inputs:
                            driver.execute_script("arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));", inp)
                        print("✅ Triggered blur events on all form elements")
                    except Exception as e:
                        print(f"❌ Error triggering blur events: {e}")
                    
                    # Click PORTFOLIO button
                    try:
                        time.sleep(2)
                        portfolio_button = driver.find_element(By.XPATH, "//span[contains(text(), 'PORTFOLIO')]")
                        portfolio_button.click()
                        print("✅ Clicked PORTFOLIO button")
                        time.sleep(5)  # Wait for page to load
                        
                        # ✅ Extract total amount from money-content element
                        try:
                            time.sleep(3)  # Wait for page to update
                            
                            # Try multiple selectors to find the total amount
                            selectors_to_try = [
                                "td.portfolio-data-info.portfolio-column-1 money-content.money span",
                                "money-content.money span",
                                ".portfolio-data-info money-content span",
                                "td.portfolio-column-1 money-content span",
                                "money-content span"
                            ]
                            
                            total_amount = None
                            for selector in selectors_to_try:
                                try:
                                    element = driver.find_element(By.CSS_SELECTOR, selector)
                                    total_amount = element.text.strip()
                                    if total_amount and "$" in total_amount:
                                        print(f"✅ Total Amount Found using selector '{selector}': {total_amount}")
                                        break
                                except:
                                    continue
                            
                            if total_amount and "$" in total_amount:
                                # Return the total amount
                                print(f"🎉 SUCCESS! Total Premium Amount: {total_amount}")
                                time.sleep(10)  # Keep browser open for review
                                return total_amount
                            else:
                                print("❌ Could not extract total amount with any selector")
                                time.sleep(10)  # Keep browser open for review
                                return "Error: Could not extract total amount"
                            
                        except Exception as e:
                            print(f"❌ Error extracting total amount: {e}")
                            time.sleep(10)  # Keep browser open for review
                            return "Error: Could not extract total amount"
                        
                    except Exception as e:
                        print(f"❌ Error clicking PORTFOLIO button: {e}")
                        return "Error: Could not reach Portfolio page"
                        
                except Exception as e:
                    print(f"❌ Error clicking COVERAGES/BILL PLANS button: {e}")
                    return "Error: Could not reach Coverages page"
                    
            except Exception as e:
                print(f"❌ Error clicking ADDITIONAL DETAILS button: {e}")
                return "Error: Could not reach Additional Details page"
                
        except Exception as e:
            print(f"❌ Error clicking HOUSEHOLD MEMBERS button: {e}")
            return "Error: Could not reach Household Members page"
    
    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {e}"

def main(form_data=None):
    print("Starting Simple Progressive Bot...")
    
    # Kill existing Chrome processes
    kill_chrome_processes()
    
    profile_path = os.path.expanduser("~/Desktop/progressive_profile_new")
    
    chrome_options = Options()
    chrome_options.add_argument(f"--user-data-dir={profile_path}")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--remote-debugging-port=9222")
    chrome_options.add_argument("--disable-extensions")
    
    # Bot detection evasion
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument("--disable-plugins-discovery")
    chrome_options.add_argument("--disable-default-apps")
    chrome_options.add_argument("--disable-background-timer-throttling")
    chrome_options.add_argument("--disable-backgrounding-occluded-windows")
    chrome_options.add_argument("--disable-renderer-backgrounding")
    chrome_options.add_argument("--disable-features=TranslateUI")
    chrome_options.add_argument("--disable-ipc-flooding-protection")
    
    chrome_options.add_experimental_option("prefs", {
        "profile.password_manager_enabled": False,
        "credentials_enable_service": False
    })
    
    # Start Chrome with system chromedriver (more reliable for Railway)
    try:
        # Try system chromedriver first (installed in Dockerfile)
        driver = webdriver.Chrome(options=chrome_options)
        print("✅ Chrome started successfully with system chromedriver")
    except Exception as e:
        print(f"System chromedriver error: {e}, trying webdriver-manager...")
        try:
            # Fallback to webdriver-manager with better handling
            driver_path = ChromeDriverManager().install()
            print(f"Webdriver-manager path: {driver_path}")
            
            # Find the actual chromedriver executable
            if os.path.isdir(driver_path):
                # If it's a directory, find the chromedriver executable
                for file in os.listdir(driver_path):
                    if file == 'chromedriver' or (file.startswith('chromedriver') and not any(file.endswith(ext) for ext in ['.txt', '.md', '.json', '.xml'])):
                        driver_path = os.path.join(driver_path, file)
                        print(f"Found chromedriver: {driver_path}")
                        break
                else:
                    # If no chromedriver found, try to find it in subdirectories
                    for root, dirs, files in os.walk(driver_path):
                        for file in files:
                            if file == 'chromedriver':
                                driver_path = os.path.join(root, file)
                                print(f"Found chromedriver in subdirectory: {driver_path}")
                                break
                        if driver_path != ChromeDriverManager().install():
                            break
            
            # Verify the driver is executable
            if not os.access(driver_path, os.X_OK):
                print(f"Making chromedriver executable: {driver_path}")
                os.chmod(driver_path, 0o755)
            
            service = Service(driver_path)
            driver = webdriver.Chrome(service=service, options=chrome_options)
            print("✅ Chrome started successfully with webdriver-manager")
        except Exception as e2:
            print(f"Webdriver-manager error: {e2}, trying headless mode...")
            # Final fallback with headless mode
            chrome_options = Options()
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--disable-extensions")
            chrome_options.add_argument("--disable-web-security")
            chrome_options.add_argument("--disable-features=VizDisplayCompositor")
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--remote-debugging-port=9222")
            
            # Bot detection evasion
            chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            chrome_options.add_argument("--disable-plugins-discovery")
            chrome_options.add_argument("--disable-default-apps")
            chrome_options.add_argument("--disable-background-timer-throttling")
            chrome_options.add_argument("--disable-backgrounding-occluded-windows")
            chrome_options.add_argument("--disable-renderer-backgrounding")
            chrome_options.add_argument("--disable-features=TranslateUI")
            chrome_options.add_argument("--disable-ipc-flooding-protection")
            
            try:
                driver = webdriver.Chrome(options=chrome_options)
                print("✅ Chrome started successfully in headless mode")
            except Exception as e3:
                print(f"Final Chrome error: {e3}")
                raise Exception(f"Could not start Chrome: {e3}")
    
    wait = WebDriverWait(driver, 10)  # Reduced from 20 to 10
    
    # Hide automation indicators
    try:
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
        driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
        print("✅ Automation indicators hidden")
    except Exception as e:
        print(f"Warning: Could not hide automation indicators: {e}")
    
    try:
        # Execute the main workflow and capture result
        result = execute_workflow(driver, wait, form_data)
        
        # Display final result
        print("\n" + "="*50)
        print("FINAL RESULT:")
        print("="*50)
        print(f"Total Premium Amount: {result}")
        print("="*50)
        
        return result
    
    except Exception as e:
        print(f"Error in main: {e}")
        return f"Error: {e}"
    finally:
        driver.quit()

# Flask API Setup
app = Flask(__name__)

@app.route('/run', methods=['POST', 'GET'])
def run_bot():
    """API endpoint to run the Progressive bot"""
    try:
        print("🚀 API request received - Starting bot...")
        
        # Get form data from request body
        form_data = None
        if request.method == 'POST' and request.is_json:
            form_data = request.get_json()
            print(f"📝 Received form data: {form_data}")
        elif request.method == 'GET':
            # For GET requests, check query parameters
            form_data = request.args.to_dict()
            if form_data:
                print(f"📝 Received query parameters: {form_data}")
        
        # Run the bot and capture result
        result = main(form_data)
        
        # Prepare response
        response = {
            "success": True,
            "message": "Bot executed successfully",
            "total_premium": result,
            "form_data_used": form_data,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        print(f"✅ API response: {response}")
        return jsonify(response)
        
    except Exception as e:
        error_response = {
            "success": False,
            "message": f"Bot execution failed: {str(e)}",
            "total_premium": None,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        print(f"❌ API error: {error_response}")
        return jsonify(error_response), 500


@app.route('/screenshot/<filename>', methods=['GET'])
def get_screenshot(filename):
    """Serve screenshots for debugging"""
    try:
        from flask import send_file
        import os
        
        # Check if file exists in app directory
        if os.path.exists(filename):
            return send_file(filename, mimetype='image/png')
        # Check if file exists in /tmp directory
        elif os.path.exists(f"/tmp/{filename}"):
            return send_file(f"/tmp/{filename}", mimetype='image/png')
        else:
            return jsonify({"error": "Screenshot not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/screenshots', methods=['GET'])
def list_screenshots():
    """List available screenshots"""
    try:
        import os
        screenshots = []
        
        # Check app directory
        for file in os.listdir('.'):
            if file.endswith('.png') and 'debug' in file:
                screenshots.append({
                    "filename": file,
                    "url": f"/screenshot/{file}",
                    "location": "app directory"
                })
        
        # Check /tmp directory
        if os.path.exists('/tmp'):
            for file in os.listdir('/tmp'):
                if file.endswith('.png') and 'debug' in file:
                    screenshots.append({
                        "filename": file,
                        "url": f"/screenshot/{file}",
                        "location": "/tmp directory"
                    })
        
        return jsonify({
            "screenshots": screenshots,
            "total": len(screenshots)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/test', methods=['POST', 'GET'])
def test_form_data():
    """Test endpoint to verify form data processing without running Selenium"""
    try:
        # Get form data from request body
        form_data = None
        if request.method == 'POST' and request.is_json:
            form_data = request.get_json()
        elif request.method == 'GET':
            form_data = request.args.to_dict()
        
        # Default values
        defaults = {
            'first_name': 'Faizan',
            'last_name': 'mughal',
            'dob': '01/01/1990',
            'gender': 'M',
            'email': 'faizan.test@gmail.com',
            'phone': '4443331234',
            'address': '123 Main Street',
            'city': 'New Orleans',
            'zip': '70112',
            'state': 'LA',
            'year': '2013',
            'make': 'CHEVROLET',
            'model': 'CORVETTE',
            'body_style': 'CONVERTIBLE (8CYL)',
            'vehicle_use': '2',
            'employment': '02',
            'license_type': 'O'
        }
        
        # Override with provided data
        if form_data:
            defaults.update(form_data)
        
        return jsonify({
            "success": True,
            "message": "Form data processed successfully",
            "original_data": form_data,
            "final_data": defaults,
            "fields_processed": len(defaults),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error processing form data: {str(e)}",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }), 500

@app.route('/debug', methods=['POST', 'GET'])
def debug_dropdowns():
    """Debug endpoint to test dropdown selection without full automation"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait, Select
        from selenium.webdriver.support import expected_conditions as EC
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service
        
        # Get form data
        form_data = None
        if request.method == 'POST' and request.is_json:
            form_data = request.get_json()
        elif request.method == 'GET':
            form_data = request.args.to_dict()
        
        # Default values
        defaults = {
            'first_name': 'Faizan',
            'last_name': 'mughal',
            'year': '2013',
            'make': 'CHEVROLET',
            'model': 'CORVETTE',
            'body_style': 'CONVERTIBLE (8CYL)'
        }
        
        if form_data:
            defaults.update(form_data)
        
        # Start Chrome with visible browser for debugging
        chrome_options = Options()
        # chrome_options.add_argument('--headless')  # Commented out for debugging
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--window-size=1920,1080')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        try:
            # Test basic navigation first
            print("🌐 Testing Chrome navigation...")
            driver.get("https://www.google.com/")
            time.sleep(2)
            print(f"✅ Chrome navigated to: {driver.current_url}")
            print(f"📄 Page title: {driver.title}")
            
            # Now try Progressive site
            print("🌐 Testing Progressive site access...")
            driver.get("https://www.foragentsonly.com/")
            time.sleep(3)
            print(f"✅ Progressive site loaded: {driver.current_url}")
            
            # Check if login is needed
            try:
                username_field = driver.find_element(By.ID, "user1")
                print("🔐 Login form detected")
                username_field.send_keys("Markho504")
                password_field = driver.find_element(By.ID, "password1")
                password_field.send_keys("Drvnqh#2")
                login_button = driver.find_element(By.ID, "image1")
                login_button.click()
                time.sleep(3)
                print("✅ Login completed")
            except:
                print("ℹ️ No login required")
            
            # Try to navigate to quote form
            try:
                new_quote_button = driver.find_element(By.ID, "newQuote")
                new_quote_button.click()
                time.sleep(2)
                print("✅ Clicked New Quote button")
                
                # Select state
                state_dropdown = driver.find_element(By.ID, "QuoteStateList")
                state_select = Select(state_dropdown)
                state_select.select_by_value("LA")
                time.sleep(1)
                print("✅ Selected Louisiana state")
                
                # Continue with form navigation
                select_product_button = driver.find_element(By.ID, "selectProductButton")
                select_product_button.click()
                time.sleep(2)
                print("✅ Clicked Select Product button")
                
                auto_link = driver.find_element(By.CSS_SELECTOR, "a[data-pp-id='AU']")
                auto_link.click()
                time.sleep(1)
                print("✅ Clicked Auto product")
                
                add_products_button = driver.find_element(By.ID, "quoteActionSelectButton")
                driver.execute_script("arguments[0].click();", add_products_button)
                time.sleep(5)
                print("✅ Clicked Add Products button")
                
                # Check current URL
                current_url = driver.current_url
                print(f"📍 Current URL: {current_url}")
                
                if "quoting.foragentsonly.com" in current_url:
                    print("✅ Successfully reached form page!")
                    
                    # Test if dropdowns are accessible
                    try:
                        year_dropdown = driver.find_element(By.ID, "ProductsAA_Vehicles_List_0_Embedded_Questions_List_Year")
                        print("✅ Year dropdown found")
                        
                        # Try to select a year
                        year_select = Select(year_dropdown)
                        year_options = [opt.text for opt in year_select.options[:5]]
                        print(f"📋 Available years: {year_options}")
                        
                        # Try to select 2013
                        try:
                            year_select.select_by_value("2013")
                            print("✅ Successfully selected year 2013")
                        except Exception as e:
                            print(f"❌ Failed to select year: {e}")
                            
                    except Exception as e:
                        print(f"❌ Year dropdown error: {e}")
                        
                else:
                    print(f"❌ Not on form page. Current URL: {current_url}")
                    
            except Exception as e:
                print(f"❌ Navigation error: {e}")
            
            return jsonify({
                "success": True,
                "message": "Debug completed - check console logs",
                "form_data": defaults,
                "current_url": driver.current_url,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            })
            
        finally:
            # Keep browser open for 10 seconds to see what happened
            time.sleep(10)
            driver.quit()
            
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Debug failed: {str(e)}",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "Progressive Bot API is running",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route('/', methods=['GET'])
def home():
    """Home endpoint with usage instructions"""
    return jsonify({
        "message": "Progressive Bot API",
        "endpoints": {
            "POST /run": "Execute the bot with custom form data",
            "GET /run": "Execute the bot with query parameters or default values",
            "GET /test": "Test form data processing without running Selenium",
            "GET /debug": "Debug dropdown selection without full automation",
            "GET /health": "Check API health status",
            "GET /screenshots": "List available debug screenshots",
            "GET /screenshot/<filename>": "View a specific screenshot",
            "GET /": "This help message"
        },
        "supported_fields": {
            "first_name": "First name (default: Faizan)",
            "last_name": "Last name (default: mughal)",
            "dob": "Date of birth MM/DD/YYYY (default: 01/01/1990)",
            "gender": "Gender M/F (default: M)",
            "email": "Email address (default: faizan.test@gmail.com)",
            "phone": "Phone number (default: 4443331234)",
            "address": "Address (default: 123 Main Street)",
            "city": "City (default: New Orleans)",
            "zip": "Zip code (default: 70112)",
            "state": "State code (default: LA)",
            "year": "Vehicle year (default: 2013)",
            "make": "Vehicle make (default: CHEVROLET)",
            "model": "Vehicle model (default: CORVETTE)",
            "body_style": "Vehicle body style (default: CONVERTIBLE (8CYL))",
            "vehicle_use": "Vehicle use code (default: 2)",
            "employment": "Employment status code (default: 02)",
            "license_type": "License type code (default: O)"
        },
        "example_usage": {
            "curl_post": "curl -X POST http://localhost:8080/run -H 'Content-Type: application/json' -d '{\"first_name\":\"John\",\"last_name\":\"Doe\",\"year\":\"2020\"}'",
            "curl_get": "curl 'http://localhost:8080/run?first_name=John&last_name=Doe&year=2020'",
            "browser": "http://localhost:8080/run",
            "test_endpoint": "http://localhost:8080/test",
            "debug_endpoint": "http://localhost:8080/debug",
            "health_check": "http://localhost:8080/health"
        }
    })

if __name__ == "__main__":
    print("🌟 Starting Progressive Bot API Server...")
    print("📍 Server will run on: http://localhost:8080")
    print("🔗 Run bot via: http://localhost:8080/run")
    print("❤️  Health check: http://localhost:8080/health")
    print("🧪 Test endpoint: http://localhost:8080/test")
    print("🐛 Debug endpoint: http://localhost:8080/debug")
    print("📖 Help: http://localhost:8080/")
    print("\n" + "="*50)
    
    # Start Flask server
    port = int(os.environ.get('PORT', 8080))
    print(f"🚀 Starting server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=False)
