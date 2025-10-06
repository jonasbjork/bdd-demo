
# Demo av BDD

Installera beroenden:

```sh
$ pip install -r requirements.txt
```

## demo/internetbank

I katalogen demo/internetbank/features/ finns två scenarier: login och outline, i demo/internetbank/features/steps/ hittar du Python-koden för dessa. För att köra testerna med `behave` skall du vara i katalogen demo/internetbank/ och där skriver du:

```sh
$ behave
```

## Calculator

Calculator är en enkel applikation som består av klassen Calculator som finns i `src/calculator.py` och applikationen finns i `src/app.py`.

Testningen av Calculator finns i katalogen `features/` där du hittar `calculator.feature` som är en Gherkin feature. I `features/steps/` finns `calculator_steps.py` som innehåller Pythonkoden för testet.

