import pandas as pd
import requests
import time
import os

# ==============================
# ThingSpeak Configuration
# ==============================

WRITE_API_KEY = "58WQDUR7TQPWLK2C"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

CSV_FILE = "feeds.csv"

print("======================================")
print(" ThingSpeak Data Sender Started ")
print("======================================")

# Check CSV exists
if not os.path.exists(CSV_FILE):
    print(f"Error: {CSV_FILE} not found!")
    exit()

# Infinite loop
while True:

    # Read CSV every cycle
    df = pd.read_csv(CSV_FILE)

    print(f"\nLoaded {len(df)} rows from CSV.\n")

    # Send each row
    for index, row in df.iterrows():

        payload = {
            "api_key": WRITE_API_KEY,
            "field1": row["field1"],
            "field2": row["field2"],
            "field3": row["field3"],
            "field4": row["field4"],
            "field5": row["field5"],
            "field6": row["field6"],
        }

        try:
            response = requests.post(THINGSPEAK_URL, data=payload)

            if response.status_code == 200:
                print(f"Row {index+1} Sent Successfully | Entry ID: {response.text}")
            else:
                print(f"Failed to send Row {index+1}")

        except Exception as e:
            print("Error:", e)

        print("Waiting 30 seconds...\n")
        time.sleep(30)

    print("======================================")
    print("CSV Completed. Restarting from Row 1...")
    print("======================================")