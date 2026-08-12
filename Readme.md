# Automation Testing of HR Management Web Application

## 📌 Project Overview

This project is an automated testing framework developed to test the **OrangeHRM web application** using **Python, Selenium WebDriver, and Behave BDD**.

The framework automates key HR management functionalities such as login, menu navigation, user management, leave management, claims, My Info, and password recovery.

The project follows the **Page Object Model (POM)** design pattern to improve code reusability, maintainability, and readability.

**Application Under Test:**
https://opensource-demo.orangehrmlive.com/

---

## 🎯 Project Objective

The objective of this project is to automate functional testing of the OrangeHRM web application by simulating real-world user interactions and validating expected results.

The automation suite covers:

* Positive and negative login scenarios
* Home page accessibility
* Login field validation
* Main menu validation
* User creation and login validation
* User search in Admin
* Forgot Password functionality
* My Info menu validation
* Leave assignment and verification
* Claim request creation and verification

The framework also uses explicit waits to provide reliable synchronization with web elements.

---

## 🛠️ Technologies and Tools Used

| Technology / Tool     | Purpose                                     |
| --------------------- | ------------------------------------------- |
| Python                | Programming language                        |
| Selenium WebDriver    | Browser automation                          |
| Behave                | BDD test framework                          |
| Gherkin               | Writing feature files                       |
| Page Object Model     | Framework design pattern                    |
|EXCEL                  | Read login data
| JSON                  | Test data storage and read/write operations |
| Chrome WebDriver      | Browser automation                          |
| VS Code               | Development environment                     |
| Git                   | Version control                             |
| GitHub                | Source code repository                      |
| Allure / HTML Reports | Test reporting                              |

---

## 🏗️ Framework Architecture

The project follows a layered Page Object Model architecture.

```text
OrangeHRM_Automation/
│
├── features/
│   ├── assign_leave.feature
│   ├── claim.feature
│   ├── forgot_password.feature
│   ├── login.feature
│   ├── menu.feature
│   ├── user_management.feature
│   │
│   ├── steps/
│   │   ├── assign_leave_steps.py
│   │   ├── claim_steps.py
│   │   ├── forgot_password_steps.py
│   │   ├── login_steps.py
│   │   ├── menu_steps.py
│   │   └── user_management_steps.py
│   │
│   └── environment.py
│
├── pages/
│   ├── base_page.py
│   ├── claim_page.py
│   ├── forgot_password_page.py
│   ├── home_page.py
│   ├── leave_page.py
│   ├── login_page.py
│   ├── menu_page.py
│   ├── user_management_page.py
│   └── my_info_page.py
│
├── locators/
│   └── locators.py
│
├── testdata/
│   ├── login_data.xlsx
│   └── latest_user.json
│
├── reports/
│   ├── allure-reports
│   ├── screenshots
│   └── allure-results/
├── utils/
│   └──driver_factory.py
│
├── requirements.txt
├── run_all_features.py
├── README.md
└── .gitignore
```

---

## 🧩 Design Pattern

### Page Object Model (POM)

The project uses the **Page Object Model** design pattern.

Each application page has a corresponding Python class containing:

* Web element locators
* Page-specific actions
* Reusable methods
* Synchronization logic

For example:

```text
Login Page
    ↓
LoginPage class
    ↓
Login methods
    ↓
Feature file / Step definition
```

This separates test logic from UI implementation and makes the framework easier to maintain.

---

## 📂 Test Data Management

The framework uses **JSON files for test data management**.

EXCEL is used to both **read test data** during test execution.

The framework also writes dynamically generated data to JSON files.

For example, after creating a new employee/user, details such as the employee name or username can be stored in:

```
testdata/latest_user.json

```

The stored data can then be read by subsequent test scenarios.

This allows test scenarios to share dynamically generated data without hardcoding values in the step definitions.

### Example flow

```
Create User
     ↓
Generate / capture user details
     ↓
Write details to latest_user.json
     ↓
Read details from JSON
     ↓
Search / Login using newly created user
     ↓
Validate result

```

This approach provides better test data reusability and supports data-driven testing. i created excel for login and latest_user.json for newly created user

---

# 🧪 Test Scenarios

## Test Case 1 – Validate Login Functionality

### Scenario

Validate login functionality using multiple sets of credentials.

### Description

* Read username and password from external EXCEL test data.
* Attempt login with valid credentials.
* Attempt login with invalid credentials.
* Validate the login result.
* Logout after successful login.

### Expected Result

* Valid credentials should successfully log in.
* Invalid credentials should be rejected.
* Appropriate validation/error messages should be displayed.
* User should be able to logout successfully.

---

## Test Case 2 – Verify Home URL Accessibility

### Scenario

Verify that the OrangeHRM home URL is accessible.

### Description

* Launch the browser.
* Navigate to the OrangeHRM application URL.

### Expected Result

The home/login page should load successfully without errors.

---

## Test Case 3 – Validate Login Fields

### Scenario

Validate the presence of username and password fields.

### Description

* Navigate to the login page.
* Verify username field visibility.
* Verify password field visibility.
* Verify that both fields are enabled.

### Expected Result

Username and password fields should be visible and enabled.

---

## Test Case 4 – Verify Main Menu Items

### Scenario

Verify the visibility and clickability of main menu items after login.

### Menu Items

* Admin
* PIM
* Leave
* Time
* Recruitment
* My Info
* Performance
* Dashboard

### Expected Result

Each expected menu item should be visible and clickable after successful login.

---

## Test Case 5 – Create New User and Validate Login

### Scenario

Create a new user and store in JSON and validate login using the newly created credentials.

### Description

1. Login as Admin.
2. Navigate to Admin.
3. Create a new user.
4. Store the newly created user details in JSON.
5. Logout.
6. Read the newly created credentials from JSON.
7. Login using the new credentials.
8. Validate successful login.

### Expected Result

The new user should be created successfully and should be able to log in.

---

## Test Case 6 – Verify Newly Created User in Admin

### Scenario

Verify that the newly created user appears in the Admin user list from JSON.

### Description

1. Login as Admin.
2. Navigate to Admin → User Management.
3. Read the newly created employee/user information from JSON.
4. Search for the user.
5. Validate the user record.

### Expected Result

The newly created user should be displayed in the user listing.

---

## Test Case 7 – Verify Forgot Password Functionality

### Scenario

Verify the Forgot Password functionality.

### Description

1. Navigate to the login page.
2. Click **Forgot your password?**
3. Enter the registered username.
4. Submit the request.
5. Validate the confirmation message.

### Expected Result

The application should display an appropriate confirmation message and redirect the user appropriately.

---

## Test Case 8 – Validate My Info Menu Items

### Scenario

Verify the menu items available under **My Info**.

### Menu Items

Examples include:

* Personal Details
* Contact Details
* Emergency Contacts
* Dependents
* Immigration
* Job
* Salary
* Qualifications

### Expected Result

Expected My Info sections should be displayed and should be clickable.

---

## Test Case 9 – Assign Leave and Verify Assignment

### Scenario

Assign leave to an employee and verify the assignment.

### Description

1. Login with Admin/HR credentials.
2. Navigate to Leave.
3. Select Assign Leave.
4. Select the employee.
5. Select leave type.
6. Enter leave duration.
7. Submit the request.
8. Validate the success message.
9. Verify the assigned leave in the employee's leave records.

### Expected Result

The leave should be successfully assigned and should appear in the employee's leave records.

---

## Test Case 10 – Initiate Claim Request

### Scenario

Create and verify a claim request.

### Description

1. Login as an employee.
2. Navigate to Claim.
3. Initiate a new claim.
4. Select the claim type.
5. Enter the claim amount.
6. Enter the required reason/details.
7. Submit the claim.
8. Validate the success message.
9. Verify the claim in the claim history.

### Expected Result

The claim should be successfully submitted and should appear in the user's claim history.

---

# ⏱️ Synchronization

The framework uses **explicit waits** with Selenium's `WebDriverWait` and expected conditions.

Examples include:

* `visibility_of_element_located`
* `presence_of_element_located`
* `presence_of_all_elements_located`
* `element_to_be_clickable`

Explicit waits are preferred over unnecessary hard-coded delays such as:

```python
time.sleep(5)
```

This improves test stability and reduces synchronization issues.

---

# 🛡️ Exception Handling

Exception handling is implemented wherever required to make the automation more reliable.

Examples include handling:

* Element not found
* Timeout while waiting for elements
* Stale elements
* Dropdown selection issues
* Unexpected application behavior

Meaningful error messages are used to make test failures easier to troubleshoot.

---

# 🔄 Test Data Flow

The project supports data sharing between test scenarios through JSON files.

For example:

```text
Admin Login
     ↓
Create New User
     ↓
Capture Username
     ↓
Write Username to JSON
     ↓
Logout
     ↓
Read Username from JSON
     ↓
Search User / Login
     ↓
Validate User
```

This reduces hardcoded test data and allows dynamically generated values to be reused across scenarios.

---

# 🌐 Cross-Browser Testing

The framework is designed to support execution across multiple browsers.

Browsers can include:

* Google Chrome

- Browser configuration can be maintained centrally so that the same test suite can be executed against different browsers.

---

# ▶️ Installation and Setup

## 1. Clone the Repository

```bash
git clone https://github.com/SowmiyaPalanisamy267/orange-HRM
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🚀 Running the Tests

Run all Behave scenarios:

```bash
python run_all_features.py
```

Run a specific feature:

```bash
behave features/login.feature
```

---

# 📊 Test Reports

Test execution results are generated separately from the source code.

The project supports test reporting through:

* Allure reports
* Example:

```bash
behave -f html -o reports/behave_report.html
```

Allure results can be generated and viewed using the configured Allure reporting setup.

The final test reports are shared separately through **Google Drive** as required for project submission.

---

# 📝 Logging

Test execution should provide meaningful logs for important operations such as:

* Login attempts
* User creation
* User search
* Leave assignment
* Claim submission
* Success/error messages
* Test failures

This helps in debugging failed test cases and understanding the execution flow.

---

# 🔐 Credentials and Sensitive Data

Credentials and test data should not be hardcoded directly into Python step definitions.

Test credentials are maintained in JSON files wherever applicable.

Sensitive information should not be committed to GitHub.

For example:

```text
login_data.xlsx
latest_user.json
```

can be excluded from Git tracking when they contain sensitive or environment-specific information by adding them to `.gitignore`.

---

# 📋 Coding Practices Followed

The framework follows good automation coding practices:

* Page Object Model
* Object-Oriented Programming
* Reusable methods
* Centralized locators
* Explicit waits
* EXCEL data management
* JSON-based test data management
* Exception handling
* Meaningful naming conventions
* Modular feature files
* Reusable step definitions
* Proper documentation
* Avoidance of unnecessary hardcoded waits
* Separation of test logic and page implementation

---

# 🧹 Browser Cleanup

The browser is properly closed after test execution using Behave's environment hooks.

This ensures that browser sessions do not remain open after test completion.

Example:

```python
def after_all(context):
    if hasattr(context, "driver") and context.driver:
        context.driver.quit()
```

---

# 📈 Future Enhancements

The framework can be further enhanced by adding:

* CI/CD integration using GitHub Actions
* Parallel test execution
* Selenium Grid
* Docker support
* More extensive negative test scenarios
* API testing
* Database validation
* Enhanced Allure reporting
* Environment-specific configuration
* Automated test report publishing

---

# 📁 Repository

The complete automation source code is maintained in the GitHub repository.

**GitHub Repository:**
https://github.com/SowmiyaPalanisamy267/orange-HRM

**Test Reports:**
Test execution reports are shared separately through Google Drive.

---

# 👩‍💻 Author

**Sowmiya P**

Automation Testing Project – OrangeHRM

---

# 📜 Disclaimer

This project is created for **educational and automation testing purposes** using the publicly available OrangeHRM demo application.

Application:

https://opensource-demo.orangehrmlive.com/
