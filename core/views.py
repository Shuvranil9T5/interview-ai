from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
import requests


# Home Page
def home(request):
    return render(request, 'index.html')


# Register Page
def register_view(request):

    form = RegisterForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('login')

    return render(request, 'register.html', {
        'form': form
    })


# Login Page
def login_view(request):

    form = AuthenticationForm(
        request,
        data=request.POST or None
    )

    if form.is_valid():

        user = form.get_user()

        login(request, user)

        return redirect('dashboard')

    return render(request, 'login.html', {
        'form': form
    })


# Dashboard
def dashboard(request):
    return render(request, 'dashboard.html')


# AI Mock Interview
def ai_interview(request):

    question = "Tell me about yourself"

    ai_response = ""

    if request.method == "POST":

        user_answer = request.POST.get("answer")

        headers = {
            "Authorization": "Bearer ",
            "Content-Type": "application/json"
        }

        data = {
            "model":"llama-3.3-70b-versatile",

            "messages": [

                {
                    "role": "system",

                    "content": """
                    You are a professional placement interview evaluator.

                    Analyze the answer and provide:
                    1. Strengths
                    2. Weaknesses
                    3. Confidence Score out of 10
                    4. Improvement Suggestions
                    """
                },

                {
                    "role": "user",
                    "content": user_answer
                }

            ]
        }

        try:

            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json=data
            )

            if response.status_code == 200:

                result = response.json()

                ai_response = result["choices"][0]["message"]["content"]

            else:

                ai_response = f"Error: {response.status_code}"

        except Exception as e:

            ai_response = str(e)

    return render(request, 'interview.html', {
        'question': question,
        'ai_response': ai_response
    })