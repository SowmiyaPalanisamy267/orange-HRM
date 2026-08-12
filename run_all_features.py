import os

feature_order = [
    "features/login.feature",
    "features/user_management.feature",
    "features/menu.feature",
    "features/assign_leave.feature",
    "features/claim.feature",
    "features/forgot_password.feature"
]

for feature in feature_order:
    print(f"\n Running: {feature}")
    os.system(
        f"behave {feature} "
        f"-f allure_behave.formatter:AllureFormatter "
        f"-o reports/allure-results"
    )

# Generate static report after all features
os.system("allure generate reports/allure-results -o reports/allure-report --clean")