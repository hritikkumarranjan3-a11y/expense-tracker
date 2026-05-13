# views.py handles what happens when the user visits a page
# It gets data, processes forms, and sends everything to the HTML template
from django.shortcuts import render, redirect
from .models import Expense
from .forms import ExpenseForm


def home(request):
    """
    This view handles TWO things on the same page:
    1. Shows the form to add a new expense
    2. Shows the list of all saved expenses
    """

    # -------------------------------------------------------
    # STEP 1: Handle the form when user clicks "Submit"
    # -------------------------------------------------------

    if request.method == 'POST':
        # User submitted the form â€” fill it with the submitted data
        form = ExpenseForm(request.POST)

        if form.is_valid():
            # Data is clean and valid â€” save it to the database
            form.save()

            # Redirect back to home so the page refreshes
            # This prevents duplicate submissions on browser refresh
            return redirect('home')

    else:
        # User just visited the page (GET request) â€” show an empty form
        form = ExpenseForm()

    # -------------------------------------------------------
    # STEP 2: Fetch all expenses from the database
    # -------------------------------------------------------

    # Gets all expenses, newest date first (set in model's Meta ordering)
    all_expenses = Expense.objects.all()

    # -------------------------------------------------------
    # STEP 3: Calculate the total of all expenses
    # -------------------------------------------------------

    total = 0
    for expense in all_expenses:
        total += expense.amount

    # -------------------------------------------------------
    # STEP 4: Send everything to the HTML template
    # -------------------------------------------------------

    # 'context' is a dictionary â€” it passes data from Python to HTML
    context = {
        'form':         form,           # The form to display
        'expenses':     all_expenses,   # List of all expenses
        'total':        total,          # Sum of all expenses
    }

    # Render the home.html template with the context data
    return render(request, 'home.html', context)
