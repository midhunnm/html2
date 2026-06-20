from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/add')
def g():
    return render_template("add.html")
@app.route('/addpost',methods=['POST'])
def addpost():
    a= request.form['a']
    b= request.form['b']
    c=int(a)+int(b)
    return str(c)
app.run(port=3000)