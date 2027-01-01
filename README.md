# portwho
Find out which program is using a port, and stop it if you want.

## Install

```
pipx install git+https://github.com/RuchaSinkar/portwho.git
```

## Use
| Command | What it does |
|---|---|
| `portwho` | Lists busy ports |
| `portwho 8000` | Shows who is using port 8000 |
| `portwho 8000 --kill` | Asks, then stops that program |

## Notes
Some systems need admin rights to show or stop programs. Only stop programs you recognise.

## Built with
Python, Typer, psutil and Rich.
