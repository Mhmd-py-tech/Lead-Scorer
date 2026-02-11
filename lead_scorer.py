import csv


# --- THE TOOLS ---

# Checks if the email looks real by looking for '@' and '.'
def is_valid_email(email):
    if '@' in email and '.' in email:
        return True
    else:
        return False


# Checks if the email is a professional business email
def is_business_email(email):
    # We list common "personal" sites to ignore
    personal_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com"]

    if "@" in email:
        # We cut the email in half and look at the part after the '@'
        domain = email.split("@")[1]
        # If it's NOT in our personal list, it's a business email!
        if domain not in personal_domains:
            return True
    return False


# --- THE BRAIN ---

# This is where we decide how many points each person gets
def score_lead(row):
    score = 0
    email_to_check = row["email"]

    # If email is valid, they get 10 points
    if is_valid_email(email_to_check):
        score += 10

    # If it's a company email, they get another 10 points
    if is_business_email(email_to_check):
        score += 10

    # If they actually provided a name, they get 5 points
    if row["name"] != "":
        score += 5

    # If they provided a company name, they get 5 points
    if row["company"] != "":
        score += 5

    return score


# --- THE MAIN PROCESS ---

all_scored_leads = []

# Step 1: Open the original file and read the data
with open("leads.csv", "r") as f:
    data = csv.DictReader(f)

    for row in data:
        # Calculate the score for this specific person
        current_score = score_lead(row)

        # Add a new "score" column to their information
        row["score"] = current_score

        # Put this person into our master list
        all_scored_leads.append(row)

# Step 2: SORTING - Move the highest scores to the top of the list
all_scored_leads.sort(key=lambda x: x["score"], reverse=True)

# Step 3: SAVING - Write our results into a brand new file
with open("scored_leads.csv", "w", newline="") as f:
    # Tell Python the order of the columns we want
    column_names = ["name", "email", "company", "score"]

    # Set up the 'Writer' tool
    writer = csv.DictWriter(f, fieldnames=column_names)

    # Create the top row (headers) and dump all the data in!
    writer.writeheader()
    writer.writerows(all_scored_leads)
print(f"✅ Processed {len(all_scored_leads)} leads")
