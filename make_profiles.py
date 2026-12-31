# This script makes 100 fake customers
# Input: -
# Output: data/profiles.jsonl (one person per line)
# both methods use these same people

from faker import Faker
import json 

fake = Faker("en_US")
Faker.seed(42)

all_ps = []

for i in range(1, 101):
      
    person = {
        "id": f"P{i:03d}",
        "NAME": f"{fake.first_name()} {fake.last_name()}",
        "EMAIL": fake.email(),
        "PHONE": fake.phone_number(),
        "CITY" : fake.city(),
        "ADDRESS": fake.street_address(),
        "ORGANIZATION" : fake.company(),
        "DATE": fake.date_between(start_date="-1y", end_date="today").strftime("%B %d, %Y")
        }
    
    all_ps.append(person)



# save it to json
with open("data/profiles.jsonl", "w", encoding="utf-8") as f:
    for p in all_ps:
        f.write(json.dumps(p) + "\n")

print(all_ps[0], all_ps[1])