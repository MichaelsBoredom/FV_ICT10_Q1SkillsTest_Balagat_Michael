from pyscript import document

def create_order(e):
    # Menu prices 
    prices = {
        "carbonara": 120,
        "garlicbread": 60,
        "caesarsalad": 100,
        "icedtea": 40,
        "sparklingwater": 50
    }

    # Selected menu items
    total = 0
    items = []
    for item in prices:
        if document.getElementById(item).checked:
            items.append(document.getElementById(item).value)
            total += prices[item]

    # Customer details
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value

    # Format order summary
    summary = f"Order for: {name}<br>Address: {address}<br>Contact number: {contact}<br>"
    if items:
        summary += "Order items: " + ", ".join(items) + "<br>"
    summary += f"Total: ₱ {total:.2f}"

    document.getElementById("output").innerHTML = summary