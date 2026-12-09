document.getElementById("calc-btn").addEventListener("click", async () => {
    const pay = document.getElementById("weekly_pay").value;
    const bills = document.getElementById("bills").value;
    const savings = document.getElementById("savings").value;

    const response = await fetch("/calculate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ weekly_pay: pay, bills: bills, savings: savings })
    });
    const result = await response.json();
    if(result.Error){
        alert(result.Error);
    }
    else{
        document.getElementById("savings-out").textContent = "Savings: $" + result.Savings;
        document.getElementById("spending-out").textContent = "Spending: $" + result.Spending;
        loadHistory(); // refreshes the list right after saving!
    }

})
 async function loadHistory() {
    const res = await fetch("/history");
    const records = await res.json();
    const list = document.getElementById("history-list");
    list.innerHTML = "";
    records.forEach((week, index) => {
        const li = document.createElement("li");
        li.textContent = "week" + (index + 1) + ": Saved $" + week.Savings + " | Spending $" + week.Spending;
        list.appendChild(li);
    })
 }

 loadHistory();

