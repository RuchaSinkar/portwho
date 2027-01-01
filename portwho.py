
import psutil
import typer

from typing import Optional
from rich.console import Console
from rich.table import Table

app = typer.Typer()

@app.command()
def who(port: Optional[int]=typer.Argument(None), kill:bool=False):
    try:
        connections = psutil.net_connections(kind="inet")
    except psutil.AccessDenied:
        typer.echo("Permission denied. Try running as administrator.")
        raise typer.Exit(1)

    if port is None:
        table=Table("Port","Program","ID")
        busy={(c.laddr.port,c.pid) for c in connections
              if c.status==psutil.CONN_LISTEN}
        for number,pid in sorted(busy, key=lambda item: item[0]):
            try:
                name=psutil.Process(pid).name() if pid else "Unknown"
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                name="Unknown"
            table.add_row(str(number),name,str(pid or "-"))
        Console().print(table)
        return
    for c in connections:
        if c.status == psutil.CONN_LISTEN and c.laddr.port == port:
            if c.pid is None:
                typer.echo(f"Port {port} is busy, but I can't see who. Try admin rights.")
            else:
                p = psutil.Process(c.pid)
                typer.echo(f"Port {port}: {p.name()} (ID {p.pid})")
                if kill and typer.confirm(f"Stop {p.name()}?"):
                    try:
                        p.terminate()
                        p.wait(timeout=3)
                        typer.echo("Stopped.")
                    except psutil.TimeoutExpired:
                        typer.echo("It didn't stop in time.")
                    except psutil.AccessDenied:
                        typer.echo("Not allowed. Try admin rights.")
            return

    typer.echo(f"Port {port} looks free.")

if __name__ == "__main__":
    app()