from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template('electricity.html')

    elif request.method == 'POST':
        Customer_Type = int(request.form['Customer_Type'])
        Units_Consumed = int(request.form['Units_Consumed'])
        Avg_Monthly_Usage = int(request.form['Avg_Monthly_Usage'])
        Bill_Amount = int(request.form['Bill_Amount'])
        Payment_Delay_Days = int(request.form['Payment_Delay_Days'])
        No_of_Past_Defaults = int(request.form['No_of_Past_Defaults'])
        Region = int(request.form['Region'])
        Income = int(request.form['Income'])


        op_arr = model.predict([[Customer_Type, Units_Consumed, Avg_Monthly_Usage,
                                 Bill_Amount, Payment_Delay_Days, No_of_Past_Defaults,
                                 Region, Income]])
        op = op_arr[0]

        if op == 0:
            result = 'The Person is not likely to default'
        else:
            result = 'The Person is likely to default'

        return render_template('pred_result.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)


