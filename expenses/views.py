from django.shortcuts import render, redirect
from .models import Expense

def home(request):
    if request.method == "POST":
        category = request.POST.get("category")
        amount = request.POST.get("amount")
        note = request.POST.get("note")
        if category and amount:
            Expense.objects.create(category=category, amount=amount, note=note)
        return redirect("home")
    expenses = Expense.objects.all().order_by("-date")
    total = sum(e.amount for e in expenses)
    return render(request, "home.html", {"expenses": expenses, "total": total})

