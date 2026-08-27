from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from projectapp.models import Post
from projectapp.forms import PostForm
# THIS IS IMPORTING USER FROM DJANGO SO IT WOULD BE AUTHENTICATED
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from projectapp.models import Students_Form
from django.contrib.auth.decorators import login_required
from django.contrib import auth

def about(request):
    about_message = "This message is from the page backend"
    best_players = ["Ronaldo", "Mbappe", "Messi"]
    context = {
                "taofeek": about_message,
                "programmer_name": "Lamzy"
    }
    print(context)
    return render(request, "about.html", context)

def home(request):
    return render(request, "index.html")



def profile(request):
    me = {
        "name": "Lamzy",
        "class": "Python",
        "age": "18"
    }

    return JsonResponse(me)

def posts(request):
    posts = Post.objects.all()
    context = {"posts": posts}
    return render(request, "posts.html", context)

def post(request,pk):
    the_post = Post.objects.get(pk=pk)
    context = {"post": the_post}
    return render(request, "post.html", context)



#this is defining the function and linking the user_login html to the urls.py
def display_form(request):
    return render(request, "user_login.html")

#This is defining the function and linking the submit button to the urls.py
def submit_form(request):
    if request.method == "POST":
         name = request.POST.get("name")
         dept = request.POST.get("Department")
    

    values = {"name": name, "department": dept}
    return JsonResponse(values)

    return redirect("user_form")

#this is for users to add post to the backend and sending it back to the front end
def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("posts")


    form = PostForm()

    context = {"post_form": form}  
    return render(request, "post_form.html", context)

def edit_post(request, pk):
    post = get_object_or_404(Post, pk = pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()

    
    form = PostForm(instance=post)
    
    context = {"post_form": form}
    return render(request, "post_form.html", context)


# THIS IS DEFINING THE FUNCTION FOR CREATING USERS WITH THEIR LOGINS
def create_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "User Added Successfully")
    else:
        form = UserCreationForm()
    
    context = {"form": form}
    return render(request, "create_user.html", context)
 

# THIS IS DEFINING THE FUNCTION FOR CREATING USERS WITH THEIR LOGINS
# WE CREATED USING  OUR OWN FORMS AND NOT PYTHON FORMS
def custom_create_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")


        is_valid = True
# 1- Check that they are no empty inputs
        if not (username and email and password and confirm_password):
            messages.error(request, "All fields are required")
            return redirect("custom_create_user")
        
# 2- See if the username exists already
        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, "Username taken")
            is_valid = False

        if User.objects.filter(username__iexact=email).exists():
             messages.error(request, "Email Already exists")
             return redirect("custom_user_create")

        if password != confirm_password:
            messages.error(request, "Password Must Match")
            is_valid = False

        if is_valid ==False:
            return redirect("custom_create_user")

# THIS IS FOR CREATING USERS LOGINS
        created_user = User.objects.create_user(
            username=username, email=email, password=confirm_password
        )
        messages.success(request, "YOUR ACCOUNT HAS BEEN CREATED")
        return redirect("login")

    
    return render (request, "custom_create_user.html")


#THIS IS FOR DEFINING THE STUDENT FORM DB CREATED IN MODELS.PY and now the data can be saved to the database 
def student_form(request):
    if request.method == "POST":
            name = request.POST.get("name")
            email = request.POST.get("email")
            Matric_number = request.POST.get("Matric_number")
            Department = request.POST.get("Department")

            Students_Form.objects.create(
                name = name,
                email =  email,
                matric_number = Matric_number,
                department = Department,
            )

            if not (name and email and Department and Matric_number):
                messages.error(request, "All fields are required")
                return redirect("custom_create_user")

            messages.success(request, "YOUR DETAILS HAS BEEN REGISTERED")

            is_valid = True


    return render(request, "student_form.html")

# THIS IS FOR USERS TO LOGIIN AFTER CREATING AN ACCOUNT
def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = auth.authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, "Invalid Credeentials")
            return redirect("login")

            auth.login(request, user)
        return redirect("home")

    return render(request, "login.html")

def logout(request):
    auth.logout(request)

    return redirect("login")