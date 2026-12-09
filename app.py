from flask import Flask, render_template, request, jsonify
from CareCash1 import calculate_budget, load_history, save_week

app = Flask(__name__)
@app.route("/")

def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])

def calculate():
    data = request.get_json()
    pay = float(data["weekly_pay"])
    bills = float(data["bills"])
    rate = float(data["savings"])
    
    result  = calculate_budget(pay, bills, rate)
    if result is  not None:
        save_week(result)
        return jsonify(result)
    else: 
        return jsonify({"Error": "Please enter a weekly pay greater than 0."})
    
@app.route("/history", methods=["GET"])
def history():
     return jsonify(load_history())
 
if __name__ == "__main__":
    app.run(debug = True)