Feature: Logga in på internetbanken
  Som kund i Nordea..

  Scenario: Användaren loggar in med korrekt användarnamn och lösenord
    Given användaren befinner sig på inloggningssidan
    When användaren anger sitt användarnamn och lösenord
    And klickar på logga in knappen
    Then blir användaren inloggad och kan se saldot på startsidan

  @wip
  Scenario: Användaren loggar in med felaktiga uppgifter
    Given användaren befinner sig på inloggningssidan
    When användaren anger felaktigt användarnamn och lösenord
    And klickar på logga in knappen
    Then visa ett felmeddelande om användarnamn och lösenord


