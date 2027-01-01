<!-- markdownlint-disable MD013 --><!-- Tables cannot be split up over lines, hence will break 80 characters per line -->

# Requirements

These are the requirements of ProtonTank.
The status of a requirement is 'Done' or 'To do'.
Its proof links to the proof that it is done, or to its GitHub issue.

## 1. Requirements

The requirements of these requirements.

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R1.1 | All requirements are kept in `docs/requirements.md`, in a table for each section | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L191) |
| R1.1.1 | A table of requirements has the columns 'ID' (such as `R1.1`), 'Requirement' (its text), 'Status' and 'Proof' | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L199) |
| R1.1.2 | The status of a requirement is 'Done' or 'To do' | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L209) |
| R1.1.3 | The 'Proof' column links to one or more pieces of proof that the requirement is done: a test in the code, a screenshot or a GitHub issue that has been closed with success | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L219) |
| R1.1.4 | The pieces of proof are numbered, e.g. '1, 2, 3' | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L238) |
| R1.1.5 | The proof for a requirement with the 'To do' status always links to a GitHub issue | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L252) |
| R1.2 | Each requirement has a number, `Ra.b`, where `a` is its section and `b` its place in the section (and `Ra.b.c` for a part of a requirement) | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L262) |
| R1.2.1 | Each requirement that is done, and can be tested by code, is tested by one minimal test, of which the documentation says which requirement it tests, such as `/// Tests R1.2: ...` | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L272) |
| R1.3 | The section headings are numbered successively, starting at 1, such as '1. Requirements'. The requirements of a section start with the number of their section, such as `R1.`, and are numbered successively, as are their parts | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L288) |
| R1.4 | When a requirement mentions another section, such as [the screen](#4-screen) or [the website](#8-website), it links to that section | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L312) |

## 2. Game

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R2.1 | ProtonTank is a tank game for two teams of two players, in which each player controls one wheel and half of the cannon | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L331) |
| R2.2 | The goal is to shoot the tank of the other team | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L346) |
| R2.3 | Each player has three keys: forward, backward and shoot. [The page on how to play](play.md) shows these keys | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L357) |
| R2.4 | The goal of the game is to be simple and fun and not too serious | Done | [1](screenshots/protontank_1_4.png) |
| R2.5 | The name is short for 'Processing Team Operation Tank' | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L380) |

## 3. Rules

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R3.1 | The tanks start in the middle, looking away from each other | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L387) |
| R3.2 | A tank drives straight when both wheels go the same way | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L401) |
| R3.3 | A tank turns when only one wheel goes | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L418) |
| R3.4 | A tank shoots when both players want to and its previous bullet has left the arena | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L453) |
| R3.5 | A bullet goes straight, twice as fast as a tank. Bullets that hit each other disappear | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L481) |
| R3.6 | A team gets a point when its bullet hits the other tank. That bullet disappears | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L498) |
| R3.7 | The tanks cannot leave the arena | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L513) |

## 4. Screen

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R4.1 | The game is 680 x 400 pixels | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L528) |
| R4.2 | The first team has a red tank, the other team has a blue tank | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L544), [2](screenshots/protontank_1_4.png) |
| R4.3 | The scores are shown at the top, in the color of the team | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L556), [2](screenshots/protontank_1_4.png) |
| R4.4 | All that can be seen is drawn by the game itself | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L570) |

## 5. Technical

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R5.1 | The code is at <https://github.com/richelbilderbeek/ProtonTank> | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L578) |
| R5.2 | Written in Processing 4 | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L585) |
| R5.3 | The browser version is the same code, run by Processing.js | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L593) |
| R5.4 | The game is free software, with the GPL 3.0 license | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L601) |
| R5.5 | ProtonTank has a 100% code coverage | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L608) |
| R5.6 | Each requirement that can be tested by code, must be tested by code. Such requirements provide proof by a direct link to the test with which the requirement is tested | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L622) |

## 6. Platforms and release

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R6.1 | The game is cross-platform: it runs on Linux and Windows | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L636) |
| R6.2 | The Windows version can be downloaded and runs without installing Java or Processing | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L643) |
| R6.3 | The game can be played in a web browser | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L651) |
| R6.4 | The game can be played on [itch.io](https://richelbilderbeek.itch.io/protontank) | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L659) |
| R6.5 | Every change to the game is uploaded to itch.io automatically | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L666) |
| R6.6 | The game can be downloaded as a Debian package, for Debian 13 and Ubuntu 24.04 or newer | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L673) |

## 7. Continuous integration

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R7.1 | A CI script checks that the game builds and that its tests pass | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L682) |
| R7.2 | A CI script checks that the code coverage is 100% | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L690) |
| R7.3 | A CI script checks that the desktop versions start and keep running | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L697) |
| R7.4 | A CI script checks that the browser version works, by playing it in a browser | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L705) |
| R7.5 | A CI script checks the style of all Markdown files | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L712) |
| R7.6 | A CI script checks the spelling of all Markdown files | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L719) |
| R7.7 | A CI script checks for broken links | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L726) |
| R7.8 | A CI script checks that the Debian package installs, runs and uninstalls on clean Debian and Ubuntu systems | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L733) |
| R7.9 | The game's code coverage is displayed as a badge in the root `README.md` file | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L741) |

## 8. Website

| ID | Requirement | Status | Proof |
| ---- | ------------- | -------- | ------- |
| R8.1 | There is a Zensical website about the game, that is updated by a CI script | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L750) |
| R8.2 | The 'Play' page has the game, playable in the browser | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L757) |
| R8.3 | The 'Devlog' page has the posts of the devlog on itch.io, newest first | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L765) |
| R8.4 | The visitors of each page are counted with GoatCounter, without using cookies | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L776) |
| R8.5 | The website has a page called 'Screenshots', which shows screenshots of new features in later releases | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L784), [2](screenshots/protontank_1_4.png) |
| R8.6 | The website of the game matches the theme of the game and uses in-game sprites as elements of that theme | Done | [1](https://github.com/richelbilderbeek/ProtonTank/blob/main/tests/protontank_test.java#L802), [2](screenshots/website.png) |
| R8.7 | Upon a new release, the devlog post is posted to LinkedIn | To do | [1](https://github.com/richelbilderbeek/ProtonTank/issues/2) |

<!-- markdownlint-enable MD013 -->
