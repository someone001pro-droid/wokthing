from flask import Flask, render_template, request

app = Flask(__name__)

# หน้าแรก
@app.route("/")
def home():
    return render_template("index.html")

# บันทึกข้อมูล
@app.route("/add", methods=["POST"])
def add():
    user = request.form["user"]
    name = request.form["name"]
    amount = request.form["amount"]
    type_ = request.form["type"]

    filename = f"{user}.txt"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{name},{amount},{type_}\n")

    return render_template("index.html", message="บันทึกข้อมูลเรียบร้อย")

# ดูยอดรวม
@app.route("/summary", methods=["POST"])
def summary():
    user = request.form["user"]
    filename = f"{user}.txt"
    total = 0

    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                name, amount, type_ = line.strip().split(",")
                if type_ == "income":
                    total += float(amount)
                else:
                    total -= float(amount)
    except:
        return render_template("summary.html", user=user, total="ยังไม่มีข้อมูล")

    return render_template("summary.html", user=user, total=total)


if __name__ == "__main__":
    app.run(debug=True)
