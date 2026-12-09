import json
def calculate_budget(weekly_pay, bills, savings):
    if weekly_pay <= 0:
        print("Error! You have not recieved your pay for the week!") 
        return None
    remaining = weekly_pay - bills
    toSave = remaining * savings
    spending = remaining - toSave
        
    return {"Savings": toSave, "Spending": spending}


def load_history():
    try:
        with open("history.json", "r") as file:
            return json.load(file)
        
    except FileNotFoundError:
        return []
    
def save_week(new_entry):
    record = load_history()
    record.append(new_entry)
    with open("history.json", "w") as file:
        json.dump(record, file, indent = 4)