# ProtonTank

ProtonTank is a tank game for two teams of two players.
It is one of [Richèl Bilderbeek's games](https://richelbilderbeek.github.io/games).

![ProtonTank, version 1.4](screenshots/protontank_1_4.png)

- [Play it in your browser](play.md)
  or at [itch.io](https://richelbilderbeek.itch.io/protontank)
- [Download the Windows version](https://richelbilderbeek.github.io/ProtonTank/protontank_windows.zip): unzip it and run `protontank.exe`
- [Download the Debian package](https://richelbilderbeek.github.io/ProtonTank/protontank.deb), for Debian 13 and Ubuntu 24.04 or newer:
  see [how to install it](#install-on-debian-and-ubuntu)

ProtonTank is written in Processing.

## How to play

ProtonTank (short for 'Processing Team Operation Tank') is a four-player game,
in which a duo controls a tank and has to shoot the tank of the other team.

Controlling a tank is done as a team,
as each player controls a wheel and half of the cannon.

Player                      |Forward|Shoot|Backward
----------------------------|-------|-----|--------
Left wheel of the red tank  |`Q`    |`A`  |`Z`
Right wheel of the red tank |`U`    |`J`  |`M`
Left wheel of the blue tank |`R`    |`F`  |`V`
Right wheel of the blue tank|`P`    |`;`  |`/`

A tank drives straight when both its wheels go the same way,
and turns when only one wheel goes.
A tank shoots when both players want to
and its previous bullet has left the arena.

## Install on Debian and Ubuntu

Download and install the package:

```bash
wget https://richelbilderbeek.github.io/ProtonTank/protontank.deb
sudo apt install ./protontank.deb
```

Then start ProtonTank from the menu, or run `protontank`.
Press Escape to quit.
To remove it again, run `sudo apt remove protontank`.
