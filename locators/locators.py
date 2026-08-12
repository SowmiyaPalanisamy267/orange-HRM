from selenium.webdriver.common.by import By

class Locators:

    #leave locators
    LEAVE_MENU = (By.XPATH, "//span[text()='Leave']")
    ASSIGN_LEAVE = (By.XPATH, "//a[text()='Assign Leave']")
    EMPLOYEE_FIELD = (By.XPATH, "//input[@placeholder='Type for hints...']")
    LEAVE_TYPE_DROPDOWN = (By.XPATH, "//label[normalize-space()='Leave Type']/parent::div/following-sibling::div//div[contains(@class,'oxd-select-text')]")
    FROM_DATE_FIELD = (By.XPATH, "//label[normalize-space()='From Date']/parent::div/following-sibling::div//input")
    TO_DATE_FIELD = (By.XPATH, "//label[normalize-space()='To Date']/parent::div/following-sibling::div//input")
    PARTIAL_DAYS = (By.XPATH, "//label[normalize-space()='Partial Days']/parent::div/following-sibling::div[1]/div/div[contains(@class,'oxd-select-text')]")
    DURATION = (By.XPATH, "//label[normalize-space()='Duration']/parent::div/following-sibling::div[1]/div/div[contains(@class,'oxd-select-text')]")
    ASSIGN_BUTTON = (By.XPATH, "//button[normalize-space()='Assign']")
    TOAST_MESSAGE = (By.XPATH, "//div[contains(@class,'oxd-toast')]")
    OK_BUTTON = (By.XPATH, "//button[normalize-space()='Ok']")
    LEAVE_LIST = (By.XPATH, "//a[text()='Leave List']")
    EMPLOYEE_SEARCH = (By.XPATH, "//label[normalize-space()='Employee Name']/parent::div/following-sibling::div//input")
    STATUS_DROPDOWN = (By.XPATH, "//label[normalize-space()='Show Leave with Status']/parent::div/following-sibling::div//div[contains(@class,'oxd-select-text')]")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    TABLE_BODY = (By.XPATH, "//div[contains(@class,'oxd-table-body')]")
    ALERT_OK=(By.XPATH, "//button[normalize-space()='Ok']")

    # Claim locators
    CLAIM_MENU = (By.XPATH, "//span[text()='Claim']")
    ASSIGN_CLAIM = (By.XPATH, "//a[text()='Assign Claim']")
    EMPLOYEE_FIELD = (By.XPATH, "//input[@placeholder='Type for hints...']")
    DROPDOWN_OPTIONS = (By.XPATH, "//div[@role='option']")
    EVENT_DROPDOWN = (By.XPATH, "//label[text()='Event']/ancestor::div[@class='oxd-input-group__label-wrapper']/following-sibling::div/descendant::i")
    EVENT_OPTION = (By.XPATH, "//div[@role='option' and normalize-space()='Accommodation']")
    CURRENCY_DROPDOWN = (By.XPATH, "//label[text()='Currency']/ancestor::div[@class='oxd-input-group__label-wrapper']/following-sibling::div/descendant::i")
    CURRENCY_OPTION = (By.XPATH, "//div[@role='option' and normalize-space()='Indian Rupee']")
    CREATE_BUTTON = (By.XPATH, "//button[@type='submit']")
    TOAST = (By.XPATH, "//div[contains(@class,'oxd-toast')]")
    REF_FIELD = (By.XPATH, "//label[normalize-space()='Reference Id']/parent::div/following-sibling::div//input")
    EMPLOYEE_CLAIMS_TAB = (By.XPATH, "//a[text()='Employee Claims']")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    CLAIM_RESULT = lambda ref_id: (By.XPATH, f"//div[normalize-space()='{ref_id}']")

    # Forgot Password locators
    FORGOT_PASSWORD_LINK = (By.XPATH, "//p[@class='oxd-text oxd-text--p orangehrm-login-forgot-header']")
    USERNAME_FIELD = (By.NAME, "username")
    RESET_BUTTON = (By.XPATH, "//button[normalize-space()='Reset Password']")
    CONFIRMATION_MESSAGE = (By.XPATH, "//h6[@class='oxd-text oxd-text--h6 orangehrm-forgot-password-title']")
    
    # Login locators
    USERNAME_FIELD = (By.NAME, "username")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")
    USER_DROPDOWN = (By.XPATH, "//p[@class='oxd-userdropdown-name']")
    LOGOUT_LINK = (By.XPATH, "//a[text()='Logout']")
    ERROR_MESSAGE = (By.XPATH, "//p[@class='oxd-text oxd-text--p oxd-alert-content-text']")
    

    # Main menu items
    MENU_ITEM = lambda name: (By.XPATH, f"//span[text()='{name}']")    
    MY_INFO_MENU = (By.XPATH, "//span[text()='My Info']")
    SUBMENU_ITEM = lambda name: (By.XPATH, f"//*[normalize-space()='{name}']")

    # PIM / Add Employee
    PIM_MENU = (By.XPATH, "//span[text()='PIM']/parent::a")
    ADD_EMPLOYEE_MENU = (By.XPATH, "//a[contains(text(),'Add Employee')]")
    FIRSTNAME_FIELD = (By.NAME, "firstName")
    LASTNAME_FIELD = (By.NAME, "lastName")
    EMPLOYEE_ID_FIELD = (By.XPATH, "//label[text()='Employee Id']/following::input[1]")
    CREATE_LOGIN_TOGGLE = (By.XPATH, "//p[text()='Create Login Details']/following::div[1]")
    USERNAME_FIELD = (By.XPATH, "//label[text()='Username']/following::input[1]")
    PASSWORD_FIELD = (By.XPATH, "//label[text()='Password']/following::input[1]")
    CONFIRM_PASSWORD_FIELD = (By.XPATH, "//label[text()='Confirm Password']/following::input[1]")
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")
    PERSONAL_DETAILS_SECTION = (By.XPATH, "//*[contains(text(),'Personal Details')]")
    # Dynamic row locator
    @staticmethod
    def USER_ROW(employee_name):
        return (By.XPATH, f"//div[@role='row']//div[normalize-space(text())='{employee_name}']")

    # Admin User Management
    ADMIN_MENU = (By.XPATH, "//span[normalize-space()='Admin']")
    USER_MGMT_MENU = (By.XPATH, "//span[normalize-space()='User Management']")
    USERS_MENU = (By.XPATH, "//a[normalize-space()='Users']")
    SEARCH_USERNAME_FIELD = (By.XPATH, "//label[normalize-space()='Username']/following::input[1]")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    USER_ROW = lambda username: (By.XPATH, f"//div[@role='row']//div[normalize-space(text())='{username}']")
     # Logout
    PROFILE_MENU = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")
    LOGOUT_LINK = (By.XPATH, "//a[contains(@href,'auth/logout')]")
    # Login locators
    LOGIN_USERNAME = (By.NAME, "username")
    LOGIN_PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON   = (By.XPATH, "//button[@type='submit']")
    
    # Dashboard menu
    DASHBOARD_MENU = (By.XPATH, "//span[text()='Dashboard']/parent::a")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")
