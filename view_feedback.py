import sqlite3
import pandas as pd

# 1. Connect to the database
connection = sqlite3.connect('sleep_data.db')

# 2. Query the feedback table
try:
    print("\n🔎 Checking for User Feedback...")
    
    # We use pandas to display it as a nice table
    df = pd.read_sql_query("SELECT * FROM feedback", connection)
    
    if df.empty:
        print("📭 No feedback found yet. Go to the website and submit some!")
    else:
        print("📝 HERE IS THE USER FEEDBACK:")
        print("------------------------------------------------")
        # Adjust display options to make sure long messages aren't cut off
        pd.set_option('display.max_colwidth', None)
        print(df)
        print("------------------------------------------------")

except Exception as e:
    print(f"❌ Error: {e}")
    print("Note: If the table 'feedback' does not exist, make sure you ran the updated app.py!")

# 3. Close connection
connection.close()
