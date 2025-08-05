

from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
number_list = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/data', methods=['POST', 'GET'])
def data():
    if request.method == 'POST':
        number = request.form['number']
        number_list.append(number)
        return '''
        <h3>Number added!</h3>
        <form action="/">
        <button type="submit">Go Back</button>
        </form>
'''

        
    return jsonify(number_list)

if __name__ == '__main__':
    app.run(debug=True)
