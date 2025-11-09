from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

memories = []
plans = []

@app.route('/')
def index():
    return render_template('index.html', memories=memories, plans=plans)

@app.route('/add_memory', methods=['POST'])
def add_memory():
    content = request.form['memory']
    memories.append(content)
    return redirect(url_for('index'))

@app.route('/add_plan', methods=['POST'])
def add_plan():
    content = request.form['plan']
    plans.append(content)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
