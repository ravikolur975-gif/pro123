from django.http import HttpResponse

def login(request):
    return HttpResponse("""
<html lang="en">
<head>
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.0/css/bootstrap.min.css">
<meta charset="UTF-8">
<title>User Authentication</title>

<style>
body{
    font-family: Arial, sans-serif;
    background:#dadedf;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}
.card{
    background:#cdc7c7;
    width:420px;
    padding:30px;
    border-radius:12px;
    box-shadow:0 6px 18px rgba(0,0,0,0.2);
    background-image:url(imagee.png);
}
h2{text-align:center;margin-bottom:20px;}
p{color:#555;}

label{font-weight:bold;display:block;margin-top:12px;}
input{
    width:95%;
    padding:12px;
    margin-top:6px;
    border:1px solid #ccc;
    border-radius:6px;
}
.gender{
    display:flex;
    flex-direction:row;
}
.gender label{font-weight:normal;}
button{
    width:100%;
    padding:12px;
    margin-top:25px;
    background:linear-gradient(to right,#797a7a,#131415);
    color:#fff;
    border:none;
    border-radius:6px;
    font-size:16px;
    cursor:pointer;
}
button:hover{
    opacity:0.9;
    background: rgb(35, 172, 236);
}
.links{text-align:center;margin-top:15px;}
.links a{color:#0a6fa6;cursor:pointer;display:block;margin-top:5px;}
.form{display:none;}
.form.active{display:block;}
</style>
</head>

<body>

<div class="card">

<!-- LOGIN -->
<div id="login" class="form active">

    <h2><b>User Login</b></h2>
    <label>Email</label>
    <span class="glyphicon glyphicon-envelope "></span>

    <input type="email" placeholder="Enter your email">


    <label>Password</label>

    <span class="glyphicon glyphicon-lock"></span>
    <input type="password" placeholder="Enter your password"maxlength="8">

    <button>Login</button>

    <div class="links">
        <a onclick="showForgot()">Forgot password?</a>
        <a onclick="showRegister()">New User?</a>
    </div>
</div>

<!-- REGISTER -->
<div id="register" class="form">

    <h2>User Registration</h2>

    <label>First Name:</label>
    <span class="glyphicon glyphicon-user"></span>
    <input type="text" placeholder="Enter first name">

    <label>Last Name:</label>
    <span class="glyphicon glyphicon-user"></span>
    <input type="text" placeholder="Enter last name">

    <label>Email id:</label>
    <span class="glyphicon glyphicon-envelope "></span>
    <input type="email" placeholder="Enter email">



    <label>Phone Number:</label>
    <span class="glyphicon glyphicon-earphone"></span>
    <input type="tel" placeholder="Enter phone number" maxlength="10">

    <label>Password:</label>
    <span class="glyphicon glyphicon-lock"></span>
    <input type="password" placeholder="Enter your password"maxlength="8">

    <label>Confirm Password:</label>
    <span class="glyphicon glyphicon-lock"></span>
    <input type="password" placeholder="Confirm password"maxlength="8">

    <button onclick="goLogin()">Save</button>
</div>

<!-- FORGOT PASSWORD -->
<div id="forgot" class="form">
    <h2>Reset Password</h2>
    Enter your registered emailss

    <label>Email id</label>
    <span class="glyphicon glyphicon-envelope "></span>
    <input type="email" placeholder="Enter your email">

    <label>New Password</label>
    <span class="glyphicon glyphicon-lock"></span>
    <input type="password" placeholder="Enter your password"maxlength="8">

    <label>Confirm Password</label>
    <span class="glyphicon glyphicon-lock"></span>
    <input type="password" placeholder="Confirm password "maxlength="8">

    <button onclick="goLogin()">update</button>


</div>

</div>

<script>
function hideAll(){
    document.querySelectorAll(".form").forEach(f=>{
        f.classList.remove("active");
    });
}

function showLogin(){
    hideAll();
    document.getElementById("login").classList.add("active");
}

function showRegister(){
    hideAll();
    document.getElementById("register").classList.add("active");
}

function showForgot(){
    hideAll();
    document.getElementById("forgot").classList.add("active");
}

// After submit/save → back to login
function goLogin(){
    showLogin();
}
</script>

</body>
</html>
                       """)



