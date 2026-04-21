# =============================================================================
# Name:        Umer Khatab
# Assignment:  A3 - Week 3: Lists, Dictionaries, and Files
# File:        Khatab_U_A3.py
# Purpose:     Reads SalesJan2009.csv, builds a list of dictionaries (one per
#              transaction), cleans the extra quote characters, and writes the
#              result out to transaction_data.json.
# =============================================================================

# The json module is used to serialize the list of dictionaries to a JSON file.
import json


# -----------------------------------------------------------------------------
# Requirement 1: Create an empty list called "sales_data"
# -----------------------------------------------------------------------------
sales_data = []


# -----------------------------------------------------------------------------
# Requirement 2: Open SalesJan2009.csv so its data can be converted to JSON.
# The fields in the file are, in order:
#   Transaction_date, Product, Price, Payment_Type, Name, City, State, Country
# -----------------------------------------------------------------------------
with open("SalesJan2009.csv", "r") as csv_file:

    # -------------------------------------------------------------------------
    # Requirement 3: Process the file line-by-line. For each line, build a
    # dictionary, clean up extra quote characters, and append it to sales_data.
    # -------------------------------------------------------------------------
    for line in csv_file:
        # Strip trailing newline/whitespace; skip any blank lines.
        line = line.strip()
        if not line:
            continue

        # Split the line on commas to get the individual field values.
        fields = line.split(",")

        # Clean up the extra quote characters around each value.
        cleaned_fields = [field.replace('"', '').strip() for field in fields]

        # Build a dictionary for this transaction, mapping each field name
        # (descriptive key -- not the data itself) to its cleaned value.
        transaction = {
            "Transaction_date": cleaned_fields[0],
            "Product":          cleaned_fields[1],
            "Price":            cleaned_fields[2],
            "Payment_Type":     cleaned_fields[3],
            "Name":             cleaned_fields[4],
            "City":             cleaned_fields[5],
            "State":            cleaned_fields[6],
            "Country":          cleaned_fields[7],
        }

        # Append the dictionary to the sales_data list.
        sales_data.append(transaction)


# -----------------------------------------------------------------------------
# Requirement 4: Save the sales_data list to a file called
# "transaction_data.json".
# -----------------------------------------------------------------------------
try:
    with open("transaction_data.json", "w") as json_file:
        json.dump(sales_data, json_file, indent=4)
    print("Processed " + str(len(sales_data)) + " transactions.")
    print("Output written to transaction_data.json")
except:
    print("Unable to write to file")
