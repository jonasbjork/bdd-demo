
from behave.api.pending_step import StepNotImplementedError

@when(u'användaren anger {username} och {password}')
def step_when_username_password(context, username, password):
    print("-> användarnamn ", username)
    print("-> lösenord     ", password)


