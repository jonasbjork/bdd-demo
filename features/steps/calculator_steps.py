import os
import sys
from behave import given, when, then
import math

# Lägger till src/ i sys.path så att vi kan importera Calculator
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from calculator import Calculator

@given("att jag har en kalkylator")
def step_impl_have_calculator(context):
    context.calc = Calculator()
    context.error = None
    context.result = None


# :g gör att vi kan använda flyttal
@when('jag adderar {a:g} och {b:g}')
def step_impl_add(context, a, b):
    context.result = context.calc.add(a, b)


@then('ska resultatet vara {expected:g}')
def step_impl_result_exact(context, expected):
    assert context.result == expected, f"Fick {context.result}, förväntade mig {expected}"


@when('jag dividerar {x:g} med {y:g}')
def step_impl_divide(context, x, y):
    try:
        context.result = context.calc.divide(x, y)
        context.error = None
    except Exception as e:
        context.result = None
        context.error = e


# Vi tillåter att svaret är ungefär, eftersom vi får flera decimaler..
@then('ska resultatet vara ungefär {expected:g}')
def step_impl_result_approx(context, expected):
    assert context.result is not None, "Inget resultat att jämföra."
    assert math.isclose(context.result, expected, rel_tol=1e-9, abs_tol=1e-12), \
        f"Fick {context.result}, förväntade mig ungefär {expected}"


@when('jag försöker dividera {x:g} med {y:g}')
def step_impl_divide_may_fail(context, x, y):
    try:
        context.result = context.calc.divide(x, y)
        context.error = None
    except Exception as e:
        context.result = None
        context.error = e


@then('ska ett divisionsfel ha inträffat')
def step_impl_error(context):
    assert context.error is not None, "Ingen ZeroDivisionError."
    assert isinstance(context.error, ZeroDivisionError), \
        f"Fel av typ: {type(context.error)}"

