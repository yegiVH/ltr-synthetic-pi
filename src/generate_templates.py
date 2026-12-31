# This script makes Method A 
# Input: 100 people and 12 templates
# Output: 100 finished texts with labels in method_A.jsonl

# imports
import re
import json

# settings
N = 100 # num of texts to make for now

# templates
TEMPLATES = [
    # ---------- tickets
    {"type": "ticket",
     "template": "Hi, I'm {NAME} from {CITY}. My order still hasn't arrived. Please contact me at {EMAIL}."},

    {"type": "ticket",
     "template": "Login problem – I can't access my account since {DATE}. The account belongs to {NAME} at {ORGANIZATION}. Please reply to {EMAIL}."},

    {"type": "ticket",
     "template": "Wrong item received. I ordered a blue jacket on {DATE} but got a red one. You can reach me on {PHONE}. Thanks, {NAME}"},

    {"type": "ticket",
     "template": "Address change: please send all future orders to {ADDRESS}, {CITY} instead of my old address. Account email: {EMAIL}."},

    {"type": "ticket",
     "template": "Invoice error for {ORGANIZATION}. The invoice was sent to {ADDRESS}, but that is not our office. Contact person: {NAME}, {PHONE}."},

    {"type": "ticket",
     "template": "Damaged product – the coffee machine delivered to {CITY} on {DATE} was broken. Please call {NAME} at {PHONE} to arrange a return."},

    # ---------- emails 
    {"type": "email",
     "template": "Dear support team,\n\nI was charged twice on {DATE}. Please call me at {PHONE}.\n\nBest regards,\n{NAME}"},

    {"type": "email",
     "template": "Hello,\n\nThis is {NAME}. I recently moved to {ADDRESS}, {CITY}, and would like to update my delivery address.\n\nKind regards,\n{NAME}"},

    {"type": "email",
     "template": "Hi,\n\nMy colleague {NAME} recommended your service to us at {ORGANIZATION}. Could you send more information to {EMAIL}?\n\nThank you!"},

    {"type": "email",
     "template": "Dear Sir or Madam,\n\nI would like to cancel my subscription, which started on {DATE}. My registered email is {EMAIL} and my phone number is {PHONE}.\n\nSincerely,\n{NAME}"},

    {"type": "email",
     "template": "Good morning,\n\nWe at {ORGANIZATION} have not received the package that was supposed to arrive at {ADDRESS} in {CITY}. Could you check the status?\n\nBest,\n{NAME}"},

    {"type": "email",
     "template": "Hello,\n\nI forgot my password and the reset link never arrives at {EMAIL}. I live in {CITY}, if that helps to find my account.\n\nThanks,\n{NAME}"},
]


# filling
def fill(template, profile): # takes one template and one person, and returns the finished text plus the labels
    text = ""
    labels = []
    last = 0 # where the previous slot ended in the template

    for m in re.finditer(r"\{(\w+)\}", template):
        #add the plain text between the previous slot and this one
        text += template[last:m.start()] # everything before it

        label = m.group(1) # category     
        value = profile[label]      

        start = len(text) # where the value will start in text
        text += value
        end = len(text)# where the value ends

        labels.append([start, end, label])
        last = m.end()# remember where this slot ended in the template

    #  add whatever comes after the last slot
    text += template[last:]

    return text, labels


profiles = []
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/profiles.jsonl", encoding="utf-8") as f:
    for line in f:
        profiles.append(json.loads(line))
 
# profiles go in, each person is matched with a template, fill builds the text and records exact positions, and 100 labeled texts come out         
records = []
for i, profile in enumerate(profiles[:N]):
    t_id = i % len(TEMPLATES)
    t = TEMPLATES[t_id]
    text, labels = fill(t["template"], profile)
    
    slots = list(dict.fromkeys(re.findall(r"\{(\w+)\}", t["template"])))
    
    record = {
        "id": f"A{i+1:03d}",
        "method" : "template",
        "type" : t["type"],
        "profile_id" : profile["id"],
        "template_id" : t_id,
        "slots" : slots,
        "values" : {s: profile[s] for s in slots},
        "text" : text,
        "labels" : labels,
    }
    
    records.append(record)
    
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl", "w", encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r) + "\n")