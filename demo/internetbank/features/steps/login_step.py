from behave.api.pending_step import StepNotImplementedError
from behave import given, when, then 

def login(username, password):
    correct_username = "test"
    correct_password = "letmein"
    return username == correct_username and password == correct_password

@given(u'användaren befinner sig på inloggningssidan')
def step_given_login_page(context):
    context.page = "login_sida"
    print("Användaren är på inloggningssidan.")


@when(u'användaren anger sitt användarnamn och lösenord')
def step_when_valid_user(context):
    context.username = "test"
    context.password = "letmein"
    context.login_result = login(context.username, context.password)
    print("Användarnamn och lösenord är korrekt")


@when(u'klickar på logga in knappen')
def step_when_press_login(context):
    context.button_pressed = True
    print("Knappen är tryckt")


@then(u'blir användaren inloggad och kan se saldot på startsidan')
def step_then_user_logged_in(context):
    assert context.login_result is True, "Inloggingen misslyckades"
    context.page = "start_sida"
    print("Inloggningen lyckades!")


@when(u'användaren anger felaktigt användarnamn och lösenord')
def step_impl(context):
    raise StepNotImplementedError(u'When användaren anger felaktigt användarnamn och lösenord')


@then(u'visa ett felmeddelande om användarnamn och lösenord')
def step_impl(context):
    raise StepNotImplementedError(u'Then visa ett felmeddelande om användarnamn och lösenord')

