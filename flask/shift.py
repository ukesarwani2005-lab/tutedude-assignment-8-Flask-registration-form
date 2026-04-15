#importing
from flask import Flask,render_template
#INTERACTION
app=Flask(__name__)
#MAPPING
@app.route('/')
#INPUTS
def first():
    return render_template(home.html)
#MAINS
if __name__=='__main__':
    app.run()