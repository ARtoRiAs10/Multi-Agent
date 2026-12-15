Feature: Multi-agent market analysis workflow
  As an analyst
  I want researcher and writer agents with logged handoffs
  So that every claim in the report traces to a search result

  Scenario: Offline pipeline produces a sourced report
    Given a fake search backend returning two results
    When I run the offline workflow on "AI assistants"
    Then the report contains the search findings
    And both agent handoffs are logged

  Scenario: Search failure degrades gracefully
    Given a search backend that raises
    When I run the offline workflow
    Then the report contains an ERROR note instead of crashing
