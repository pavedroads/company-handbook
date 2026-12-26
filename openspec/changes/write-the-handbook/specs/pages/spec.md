# Spec Delta

## Purpose

What kinds of page the handbook has, which of them are made from the contracts, and how we know every morning that they are still right.

## ADDED Requirements

### Requirement: Four kinds of page, never mixed

Each page SHALL be of one kind, and say which. Learn: we take you by the hand. Do: the steps of one task. Look up: the exact answer. Understand: why it is like this. A page that wants to be two of them SHALL be two pages.

#### Scenario: Owen has something to finish

- **WHEN** Owen opens "Add a database"
- **THEN** it holds the steps and what to do if one fails
- **AND** the reasons stand on another page, one link away

### Requirement: One page for each path and each no

Each path SHALL have a page that shows how to do it, with the promise and the undo from its path file. Each refusal of Pave SHALL have a page too: what it means, who decides, what to do next. The refusal names the address of its page. A new refusal without a page can't go out.

#### Scenario: SEC-04 says no

- **WHEN** an old flaw holds refunds up, and Leila opens the address in the answer
- **THEN** the page shows how to bring in the fix, and how to ask for an exception

### Requirement: What a contract says is not written again

Pages about commands, keys, exit codes, the API, rules, types and paths SHALL be made from the contracts, each time the site is built. An edit by hand SHALL be refused, with the name of the file to change instead.

#### Scenario: A new flag

- **WHEN** a new version of `pave` with one more flag is published
- **THEN** the page of that command shows it, and nobody wrote it there

#### Scenario: Tom mends the wrong file

- **WHEN** Tom wants to add an exit code to the page of exit codes
- **THEN** the check refuses, and names the file in `company-specs`

#### Scenario: Owen looks for the code of payments

- **WHEN** Owen wants to clone payments on the first day
- **THEN** one page names its repository, `product-api-payments`, and says what the name is made of
- **AND** another page says at most what the first word means, and leads there

### Requirement: Every example is run

Each command and each file that a page shows SHALL be tried every night against what teams use now. One that no longer works SHALL be a card for Platform in the morning, with its page and line.

#### Scenario: An old word

- **WHEN** a page still says `replicas: 3` in an app file
- **THEN** a card names the page, the line and the right word, `copies`

### Requirement: 65 questions, each with a test

The handbook SHALL answer 65 questions about the platform, from what a team can do alone to when we would stop. Each answer names the test that proves it, and the day it last passed. An answer without a test counts as no.

#### Scenario: Priya wants to know where we stand

- **WHEN** Priya opens the questions
- **THEN** the page says how many have passed, and lists the others first

### Requirement: Written pages have an owner and a day

A page that a person wrote SHALL name an owner, and the day on which somebody looks at it again. On that day a card asks whether it is still true. A page that moves SHALL leave a pointer, so that no link breaks.

#### Scenario: A page that nobody has looked at

- **WHEN** the day of "Architecture" has passed
- **THEN** a card in Platform's Inbox asks whether it is still true
- **AND** until somebody says so, the page says since when it waits

### Requirement: The README opens with the four doors

The README SHALL open with a drawing of the four doors, each with its question, and of the pages for whoever comes because of a no, of an alarm, or to find a team. A door SHALL have the same name and the same question there as on the front page of the site.

#### Scenario: A door gets another name

- **WHEN** somebody gives a door on the front page another name, and leaves the drawing as it was
- **THEN** the test fails, and names the door

#### Scenario: Owen finds the repository before the site

- **WHEN** Owen comes from the list of our repositories with one question
- **THEN** the drawing shows the door for it, and the line above it leads to the site

### Requirement: The README shows where each page comes from

Below "Where each page comes from" the README SHALL show a drawing that says which pages people write here, and which are made from another repository. It SHALL name every repository whose files the build reads for a page.

#### Scenario: A page from one more repository

- **WHEN** somebody makes a page from a repository that the drawing does not name
- **THEN** the test fails, and names the repository

#### Scenario: Tom finds a wrong exit code

- **WHEN** Tom looks at the drawing in the README
- **THEN** they see that such lists are mended in their own repository, and not here

### Requirement: One page says how a drawing is changed

The handbook SHALL have one page for whoever changes a drawing in any of our repositories: where its source lies, how the picture is made from it, and what the check says. Each README with a drawing SHALL lead there.

#### Scenario: Ben finds a box that is wrong

- **WHEN** Ben follows the line below the drawing of payments
- **THEN** the page leads them from the source to a pull request with both files
