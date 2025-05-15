from flask import Flask, render_template, request
from datetime import datetime

import utils.transport
import utils.session
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate_age():
    if request.method == 'POST':
        birth_date = request.form['birthdate']
        try:
            # Convert string to date object
            birth_date = datetime.strptime(birth_date, '%Y-%m-%d')
            today = datetime.today()
            
            # Calculate age
            years = today.year - birth_date.year
            months = today.month - birth_date.month
            days = today.day - birth_date.day
            
            # Adjust for negative months or days
            if days < 0:
                months -= 1
                # Get days in previous month
                if today.month == 1:
                    prev_month = 12
                else:
                    prev_month = today.month - 1
                days_in_prev_month = (datetime(today.year, prev_month + 1, 1) - datetime(today.year, prev_month, 1)).days
                days += days_in_prev_month
            
            if months < 0:
                years -= 1
                months += 12
                
            return render_template('index.html', 
                                years=years,
                                months=months,
                                days=days,
                                calculated=True)
        except ValueError:
            return render_template('index.html', error="Please enter a valid date!")
            
    return render_template('index.html', calculated=False)

if __name__ == '__main__':
    app.run(debug=True) 