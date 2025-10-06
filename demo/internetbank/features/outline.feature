Feature: Inloggning med Outline
  Vi testar på Scenario Outline

  @wip
  Scenario Outline: Ogiltiga inloggningar ger fel
    Given användaren befinner sig på inloggningssidan
    When användaren anger <username> och <password>
    And klickar på logga in knappen
    Then visa ett felmeddelande om användarnamn och lösenord

    Examples:
      | username | password      |
      | jonas    | jonas         |
      | jonas    | jonas2        |
      | bandit   | gemigpengarna |

