Feature: Enkel kalkylator
  För att undvika huvudräkning
  Som användare vill jag kunna addera och dividera tal

  Scenario Outline: Addera två tal ger korrekt summa
    Given att jag har en kalkylator
    When jag adderar <a> och <b>
    Then ska resultatet vara <summa>

    Examples:
      | a   | b   | summa |
      | 1   | 2   | 3     |
      | -1  | 5   | 4     |
      | 2.5 | 0.5 | 3.0   |
      | 0   | 0   | 0     |

  Scenario Outline: Dividera två tal ger korrekt kvot
    Given att jag har en kalkylator
    When jag dividerar <x> med <y>
    Then ska resultatet vara ungefär <kvot>

    Examples:
      | x   | y   | kvot  |
      | 6   | 3   | 2     |
      | 1   | 2   | 0.5   |
      | 5   | 2   | 2.5   |
      | 10  | 4   | 2.5   |

  Scenario: Dividera med noll ger fel
    Given att jag har en kalkylator
    When jag försöker dividera 1 med 0
    Then ska ett divisionsfel ha inträffat

