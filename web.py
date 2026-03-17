from flask import Flask, render_template
from datetime import datetime
app = Flask(__name__)

@app.route("/")
def index():
	link = "<h1>歡迎加入吳泓毅的個人網站</h1>"
	link += "<a href=/mis>課程</a><hr>"
	link += "<a href=/today>今天日期</a><hr>"
	link += "<a href=/about>關於泓毅</a><hr>"
	return link

@app.route("/mis")
def course():
    return "<h1>資訊管理導論</h1>"

@app.route("/today")
def today():
    now = datetime.now()
    year = now.year
    month = now.month
    day = now.day
    date = str(year) + "年" + str(month) + "月" + str(day) + "日"
    return render_template("today.html", datetime=date)

@app.route("/about")
def about():
	return render_template("about.html")

if __name__ == "__main__":
	app.run()