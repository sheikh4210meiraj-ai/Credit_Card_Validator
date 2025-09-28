from flask import Flask, render_template, request

app = Flask(__name__)

# --- Paste your Luhn validator function here ---
def luhn_check(card_number):
    digits = [int(d) for d in card_number if d.isdigit()]
    checksum = 0
    dbl = False
    for i in range(len(digits)-1, -1, -1):
        num = digits[i]
        if dbl:
            num = num * 2
            if num > 9:
                num -= 9
        checksum += num
        dbl = not dbl
    return checksum % 10 == 0
# -----------------------------------------------

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        card_number = request.form.get("card_number", "")
        if luhn_check(card_number):
            result = "Valid Card Number"
        else:
            result = "Invalid Card Number"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
