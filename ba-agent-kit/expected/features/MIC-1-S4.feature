Feature: Regression gate before publish
  As a Medical Information specialist, I want every topic change tested against the golden set
  so that routing accuracy never drops below target.
  # Sources: MIC-3; RFP extract req. 1 and 8; kb/04-nfr-standards.md
  # Open questions: Q4

  Background:
    Given a validated topic change is loaded into the staging index
    And the current golden set version is available

  @NFR-A1 @NFR-A2
  Scenario: Change passes the gate
    When the regression gate runs
    Then routing accuracy on the golden set is at least 95%
    And the wrong-topic rate is at most 2% (proposed)
    And the result, golden set version and duration are written to the sync log

  @negative @NFR-A1
  Scenario: Change fails the gate
    Given the change lowers routing accuracy to 94%
    When the regression gate runs
    Then the change is not published
    And the Content owner sees the failed metric in the sync log

  @negative @C4
  Scenario: Wording-only change cannot bypass the gate
    Given the change only edits the wording of an approved answer
    When the content owner requests publishing without tests
    Then the regression gate still runs
    And the bypass request is recorded in the audit log
