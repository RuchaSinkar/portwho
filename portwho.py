import psutil
import typer

app = typer.Typer()

@app.command()
def who(port: int, kill:bool=False):
    try:
        connections = psutil.net_connections(kind="inet")
    except psutil.AccessDenied:
        typer.echo("Permission denied. Try running as administrator.")
        raise typer.Exit(1)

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