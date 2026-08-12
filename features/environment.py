import os
from datetime import datetime
from utils.driver_factory import get_driver

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "..", "reports", "screenshots")
def take_screenshot(context, name="screenshot"):
    safe_name = name.replace(" ", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")
    context.driver.save_screenshot(screenshot_path)
    print(f"Screenshot captured: {screenshot_path}")

def before_all(context):
    """Runs once before the entire test run."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    context.config.setup_logging()


def before_feature(context, feature):
    """Runs before each .feature file."""
    print(f"Running feature: {feature.name}")
    pass  # hook point for per-feature setup if ever needed


def before_scenario(context, scenario):
    """
    Runs before EVERY scenario.
    Creates a fresh browser session so scenarios never leak state
    into one another (a core testing-independence principle).
    """
    print(f"Starting scenario: {scenario.name}")
    context.driver = get_driver()


def after_scenario(context, scenario):
    """
    Runs after EVERY scenario.
    - Takes a screenshot automatically if the scenario failed (huge time
      saver when debugging failures from a CI report).
    - Always quits the driver, even on failure, to avoid leaking
      browser processes.
    """
    if scenario.status == "failed" and hasattr(context, "driver"):
        safe_name = scenario.name.replace(" ", "_").replace("/", "_")
        screenshot_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}.png")
        try:
            context.driver.save_screenshot(screenshot_path)
            print(f"Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"Could not capture screenshot: {e}")

    if hasattr(context, "driver"):
        context.driver.quit()


def after_all(context):
    """Runs once after the entire test run."""
    print("All scenarios finished.")
    pass