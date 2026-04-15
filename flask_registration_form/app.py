from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

users = []

@app.route('/', methods=['GET', 'POST'])
def register():
    error = None   
    
    if request.method == 'POST':
    
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not full_name or not email or not password or not confirm_password:
            error = "All fields are required!"
        elif password != confirm_password:
            error = "Passwords do not match!"
        else:
            
            new_user = {
                'full_name': full_name,
                'email': email,
                'password': password   
            }
            users.append(new_user)
            
           
            return redirect(url_for('success', name=full_name))
    
   
    return render_template('register.html', error=error)


@app.route('/success')
def success():
    name = request.args.get('name', 'User')
    return render_template('success.html', name=name, users=users)



if __name__ == '__main__':
    print("🚀 Server is running! Go to http://127.0.0.1:5000")
    app.run(debug=True)  