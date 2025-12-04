from django.shortcuts import render

# Create your views here.
def home(req):
    msg = "Welcome To Django Templates!"

    students = [
        {'name':'Priya Gour', 'email':'priya@gmail.com'},
        {'name':'Sonu Gour', 'email':'sonu@gmail.com'},
    ]
    return render(req, 'home.html', {'msg':msg, 'students':students})
