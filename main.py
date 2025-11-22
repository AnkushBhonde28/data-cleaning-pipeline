from pipeline.extract import load_json
from pipeline.transform import clean_users, map_pages_to_users
from pipeline.load import save_json

# Step 1: Extract
users = load_json("data/users.json")
pages = load_json("data/pages.json")

# Step 2: Transform
cleaned = clean_users(users)
transformed = map_pages_to_users(cleaned, pages)

# Step 3: Load
save_json("data/output_cleaned.json", transformed)

print("Pipeline executed successfully!")
