#IMORTING
from flask import Flask,render_template,request
#constructor/INTERACTION
web=Flask(__name__)
#MAPPING
@web.route('/')
@web.route('/register')

#INPUTS
def homepage():
    return render_template('register.html')

#mapping
@web.route("/confirmation",methods=['POST','GET'])

#inputs
def register():
    if request.method=="POST":
        n=request.form.get('name')
        c=request.form.get('city')
        p=request.form.get('phone_number')
        return render_template('confir.html',name=n,city=c,phone_number=p)

if __name__=="__main__":
        #debug help to reload page automatic
    web.run(debug=True)