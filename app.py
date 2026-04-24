import sqlite3
import csv
from flask import Flask, render_template, request, redirect, Response, jsonify
from textblob import TextBlob

app = Flask(__name__)

# ---------------- HOME ---------------- #
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- SUBMIT ---------------- #
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    message = request.form['message']
    rating = request.form['rating']

    sentiment = "Positive" if TextBlob(message).sentiment.polarity > 0 else "Negative"

    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("INSERT INTO feedback (name, message, rating, sentiment) VALUES (?,?,?,?)",
              (name, message, rating, sentiment))
    conn.commit()
    conn.close()

    return redirect('/')

# ---------------- ADMIN ---------------- #
@app.route('/admin')
def admin():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("SELECT * FROM feedback")
    data = c.fetchall()
    conn.close()
    return render_template('admin.html', data=data)

# ---------------- CHART DATA ---------------- #
@app.route('/stats')
def stats():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM feedback WHERE sentiment='Positive'")
    positive = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM feedback WHERE sentiment='Negative'")
    negative = c.fetchone()[0]

    conn.close()

    return jsonify({
        "positive": positive,
        "negative": negative
    })

# ---------------- EXPORT CSV ---------------- #
@app.route('/export')
def export():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("SELECT * FROM feedback")
    data = c.fetchall()
    conn.close()

    def generate():
        yield 'ID,Name,Message,Rating,Sentiment\n'
        for row in data:
            yield f"{row[0]},{row[1]},{row[2]},{row[3]},{row[4]}\n"

    return Response(generate(), mimetype='text/csv',
                    headers={"Content-Disposition": "attachment;filename=feedback.csv"})

# ---------------- RUN ---------------- #
if __name__ == '__main__':
    app.run(debug=True)
@app.route('/stats')
def stats():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM feedback WHERE sentiment='Positive'")
    positive = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM feedback WHERE sentiment='Negative'")
    negative = c.fetchone()[0]

    conn.close()

    return jsonify({
        "positive": positive,
        "negative": negative
    })