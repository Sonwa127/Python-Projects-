
import pandas as pd

# CSV file Import 
contact = "c:/Users/USER/Documents/Python/contact.csv"
df = pd.read_csv(contact)
print(df.head())
print(df["Phone Number"].head())

# Function to clean and classify phone numbers
def clean_number(raw):
    num = str(raw).strip()
    for ch in [" ", "(", ")", "-", "."]:
        num = num.replace(ch, "")

    if num.startswith("6104"):  
        num = "+614" + num[4:]
    elif num.startswith("0"):
        num = "+61" + num[1:]
    elif num.startswith("61") and not num.startswith("+61"):
        num = "+61" + num[2:]
    elif num.startswith("+61"):
        pass
    elif num.startswith("4") and len(num) == 9:   # 👈 new fix
        num = "+61" + num
    else:
        return None, "Invalid"

    if num.startswith("+614"):
        return num, "Mobile"
    elif num.startswith(("+612", "+613", "+617", "+618")):
        return num, "Landline"
    else:
        return num, "Invalid"
df["CleanPhone"], df["Type"] = zip(*df["Phone Number"].map(clean_number))

# Save results into a new file
df.to_csv(r"C:\Users\USER\Documents\Python\contact_cleaned.csv", index=False)

print("✅ Cleaning done! Check contact_cleaned.csv")
import os
print("Saved file to:", os.getcwd())
