from flask import Flask,render_template,request
from textblob import TextBlob
from textblob.en import polarity, sentiment, subjectivity

app = Flask(__name__)

def analyse_statement(text):
    blop = TextBlob(text)
    polarity = blop.sentiment.polarity
    subjectivity = blop.sentiment.subjectivity

    if polarity > 0:
        print("positive polarity")
        sentiment = "Positive"

    elif polarity < 0:
        print("negative polarity")
        sentiment = "Negative"

    else:sentiment = "neutral" , print("neutral Polarity")

    return polarity,sentiment,subjectivity
@app.route("/", methods=["GET","POST"])
def main():
    result = None

    if request.method == "POST":
        text = request.form["user_text"]

        polarity,sentiment,subjectivity = analyse_statement(text)

        result = {
            "text" : text,
            "polarity" : polarity,
            "sentiment" : sentiment,
            "subjectivity" : subjectivity
        }
    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug =True)