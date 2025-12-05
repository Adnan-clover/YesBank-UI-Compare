import os
import time
import re
import base64
import pandas as pd
from urllib.parse import urlparse
from selenium import webdriver
from PIL import Image, ImageChops, ImageStat
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


# def take_full_page_screenshot(driver, file_path):
#     """Capture full-page screenshot using Chrome DevTools Protocol (CDP)."""
#     metrics = driver.execute_cdp_cmd("Page.getLayoutMetrics", {})
#     width = 1688
#     height = 10000
#     print(f"📏 Capturing full page: {width}x{height}")

#     driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
#         "mobile": False,
#         "width": width,
#         "height": height,
#         "deviceScaleFactor": 1,
#         "screenWidth": width,
#         "screenHeight": height,
#     })

#     result = driver.execute_cdp_cmd("Page.captureScreenshot", {"fromSurface": True})
#     screenshot_data = base64.b64decode(result["data"])

#     with open(file_path, "wb") as f:
#         f.write(screenshot_data)
#     print(f"✅ Screenshot saved: {file_path}")


# def url_to_filename(url):
#     """Convert URL into a clean, unique filename."""
#     parsed = urlparse(url)
#     name = parsed.path.strip("/").replace("/", "_").replace("-", "_")
#     if not name:
#         name = "home"
#     return name


# def yes_bank_selenium_from_excel(excel_path):
#     """Read URLs from Excel and capture screenshots for each pair."""
#     df = pd.read_excel(excel_path)
#     if not {"Live URL", "UAT URL"}.issubset(df.columns):
#         raise ValueError("Excel must have columns: 'Live URL' and 'UAT URL'")

#     chrome_options = Options()
#     chrome_options.add_argument("--start-maximized")
#     chrome_options.add_argument("--disable-notifications")
#     chrome_options.add_argument("--disable-infobars")
#     chrome_options.add_argument("--disable-extensions")
#     chrome_options.add_argument("--disable-blink-features=AutomationControlled")
#     chrome_options.add_argument("--no-sandbox")
#     chrome_options.add_argument("--disable-dev-shm-usage")

#     output_dir = "priority_prod_and_uat_url"
#     os.makedirs(output_dir, exist_ok=True)

#     service = Service("/opt/homebrew/bin/chromedriver")
#     driver = webdriver.Chrome(service=service, options=chrome_options)

#     for index, row in df.iterrows():
#         live_url = row["Live URL"]
#         # uat_url = row["UAT URL"]
#         live_filename = row["LiveFilename"]
#         # uat_filename = row["UATFilename"]
#         print(f"\n🔹 Processing Row {index+1}")
#         print(f"   LIVE: {live_url}")
#         # print(f"   UAT : {uat_url}")

#         # --- Capture LIVE/PROD ---
#         driver.get(live_url)
#         time.sleep(15)
#         #prod_file = os.path.join(output_dir, f"prod_yes_bank_{name}.png")
#         prod_file = os.path.join(output_dir, f"{live_filename}")
#         take_full_page_screenshot(driver, prod_file)

#         # --- Capture UAT ---
#         # driver.get(uat_url)
#         # time.sleep(15)
#         # name = url_to_filename(uat_url)
#         # #uat_file = os.path.join(output_dir, f"uat_yes_bank_{name}.png")
#         # uat_file = os.path.join(output_dir, f"{uat_filename}")
#         # take_full_page_screenshot(driver, uat_file)


#     driver.quit()
#     print("\n✅ All screenshots captured and saved in:", os.path.abspath(output_dir))


# # --- Run script ---
# if __name__ == "__main__":
#     excel_path = "/Users/clover/Downloads/Yes Bank URL's.xlsx"  # <-- replace with your Excel file name
#     yes_bank_selenium_from_excel(excel_path)


import os
import time
import re
import csv
import base64
import pandas as pd
from urllib.parse import urlparse
from selenium import webdriver
from PIL import Image, ImageChops, ImageStat
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


import os
import time
import re
import base64
import pandas as pd
from urllib.parse import urlparse
from selenium import webdriver
from PIL import Image, ImageChops, ImageStat
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


def take_full_page_screenshot(driver, file_path):
    """Capture full-page screenshot using Chrome DevTools Protocol (CDP)."""
    metrics = driver.execute_cdp_cmd("Page.getLayoutMetrics", {})
    width = 1688
    height = 10000
    print(f"📏 Capturing full page: {width}x{height}")

    driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
        "mobile": False,
        "width": width,
        "height": height,
        "deviceScaleFactor": 1,
        "screenWidth": width,
        "screenHeight": height,
    })

    result = driver.execute_cdp_cmd("Page.captureScreenshot", {"fromSurface": True})
    screenshot_data = base64.b64decode(result["data"])

    with open(file_path, "wb") as f:
        f.write(screenshot_data)
    print(f"✅ Screenshot saved: {file_path}")


def url_to_filename(url):
    """Convert URL into a clean, unique filename."""
    parsed = urlparse(url)
    name = parsed.path.strip("/").replace("/", "_").replace("-", "_")
    if not name:
        name = "home"
    return name


def yes_bank_selenium_from_excel(excel_path):
    """Read URLs from Excel and capture screenshots for each pair."""
    df = pd.read_excel(excel_path)
    if not {"UAT URL"}.issubset(df.columns):
        raise ValueError("Excel must have columns: 'Live URL' and 'UAT URL'")

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    output_dir = "retest_prio_url"
    os.makedirs(output_dir, exist_ok=True)

    service = Service("/opt/homebrew/bin/chromedriver")
    # service = Service("/usr/local/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=chrome_options)

    for index, row in df.iterrows():
        # live_url = row["Live URL"]
        uat_url = row["UAT URL"]
        # live_filename = row["LiveFilename"]
        uat_filename = row["UATFilename"]
        print(f"\n🔹 Processing Row {index+1}")
        # print(f"   LIVE: {live_url}")

        # uaturl = f"https://webcug.yes.bank.in/{uat_url}"
        # print(f"   UAT : {uaturl}")

        # --- Capture UAT ---
        driver.get(uat_url)
        time.sleep(15)
        name = url_to_filename(uat_url)
        #uat_file = os.path.join(output_dir, f"uat_yes_bank_{name}.png")
        uat_file = os.path.join(output_dir, f"{uat_filename}")
        take_full_page_screenshot(driver, uat_file)

        # --- Capture LIVE/PROD ---
        # driver.get(live_url)
        # time.sleep(15)
        # #prod_file = os.path.join(output_dir, f"prod_yes_bank_{name}.png")
        # prod_file = os.path.join(output_dir, f"{live_filename}")
        # take_full_page_screenshot(driver, prod_file)

    driver.quit()
    print("\n✅ All screenshots captured and saved in:", os.path.abspath(output_dir))


# --- Run script ---
if __name__ == "__main__":
    excel_path = "/Users/clover/Downloads/Yes Bank URL's.xlsx"  # <-- replace with your Excel file name
    yes_bank_selenium_from_excel(excel_path)


def images_similar(path_a, path_b, threshold=0.0, mode="RGB", allow_resize=False):
    """
    Returns True if images are similar, else False.
 
    Args:
        path_a, path_b: file paths (or file-like objects)
        threshold: 0.0–1.0 (0 = only exactly identical passes; 0.01 is a good starting point)
        mode: color mode to compare in (e.g., "RGB", "L") to normalize inputs
        allow_resize: if True, resize the second image to match the first (LANCZOS)
    """
    img1 = Image.open(path_a).convert(mode)
    img2 = Image.open(path_b).convert(mode)
 
    if img1.size != img2.size:
        if not allow_resize:
            return False
        img2 = img2.resize(img1.size, Image.LANCZOS)
 
    # Fast path: exactly identical
    diff = ImageChops.difference(img1, img2)
    if diff.getbbox() is None:
        return True if threshold == 0 else True  # identical always passes
 
    if threshold == 0:
        # Caller wants only exact equality
        return False
 
    # Compute RMS difference across channels and normalize to 0..1
    stat = ImageStat.Stat(diff)
    # stat.rms is per-channel RMS in 0..255; average and normalize
    avg_rms_0_1 = (sum(stat.rms) / len(stat.rms)) / 255.0
 
    return avg_rms_0_1 <= threshold

# path_a = "/Users/clover/Desktop/needle_demo/uat_yesbank_full_screenshot23.png"
# path_b = "/Users/clover/Desktop/needle_demo/prod_yesbank_full_screenshot24.png"

# --- Directory path ---
base_dir = "retest_prio_url"
all_files = os.listdir(base_dir)
# --- Extract suffix (e.g., R14) from filenames ---
def extract_suffix(name):
    match = re.search(r'(\d+)\.png$', name)
    return f"R{match.group(1)}" if match else None

# --- Split prod & uat ---
prod_files = [f for f in all_files if f.startswith("Live")]
uat_files = [f for f in all_files if f.startswith("UAT")]

# --- Build suffix maps ---
prod_suffixes = {extract_suffix(f): f for f in prod_files if extract_suffix(f)}
uat_suffixes = {extract_suffix(f): f for f in uat_files if extract_suffix(f)}

# --- Find matching pairs ---
pairs = [
    (uat_suffixes[suffix], prod_suffixes[suffix])
    for suffix in uat_suffixes
    if suffix in prod_suffixes
]

# --- CSV output path ---
csv_path = os.path.join(base_dir, "retest_prio_url_check_minor_issue.csv")

# --- Compare and save results ---
with open(csv_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Live_File", "UAT_File", "Result"])

    for uat_file, prod_file in pairs:
        path_a = os.path.join(base_dir, uat_file)
        path_b = os.path.join(base_dir, prod_file)
        is_match = images_similar(path_a, path_b, threshold=0.0, allow_resize=True)

        result = "Match" if is_match else "Diff"
        writer.writerow([prod_file, uat_file, result])

        print(f"{prod_file}, {uat_file}, {result}")

print(f"\n✅ Results saved to: {csv_path}")