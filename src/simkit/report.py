from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Shared console instance for styled terminal output
console = Console()


def show_report(env_now, resources, waits):
    """Display the simulation summary panel and per-resource wait-time table using Rich."""
    # Print total simulation time inside a styled header panel
    console.print(
        Panel(
            f"Total time: [bold]{env_now:.2f}[/bold]",
            title="SimKit Report",
            border_style="cyan",
        )
    )

    # Create and configure the results table columns
    table = Table(title="Simulation Results")
    table.add_column("Resource", justify="left", style="cyan", no_wrap=True)
    table.add_column("Capacity", justify="right", style="magenta")
    table.add_column("Avg Wait Time", justify="right", style="green")
    table.add_column("Total Waits", justify="right", style="yellow")
    table.add_column("Max Wait Time", justify="right", style="red")

    # Calculate wait-time statistics and add one row per resource
    for name, resource in resources.items():
        waits_list = waits.get(name, [])
        if not waits_list:
            avg_wait = 0
            max_wait = 0
        else:
            avg_wait = sum(waits_list) / len(waits_list)
            max_wait = max(waits_list)

        # Color-code rows by average wait time: green (low), yellow (medium), red (high)
        color = "green" if avg_wait < 5 else "yellow" if avg_wait < 10 else "red"
        table.add_row(
            name,
            str(resource.capacity),
            f"{avg_wait:.2f}",
            str(len(waits_list)),
            f"{max_wait:.2f}",
            style=color,
        )

    console.print(table)