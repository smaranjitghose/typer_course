import typer
from datetime import datetime

def check_age(birth_year: int, min_age: int = 18):
    """
    Calculate age from birth year and check eligibility 
    """
    current_year = datetime.now().year
    age = current_year - birth_year

    # Error handling
    if age < 0:
        typer.echo("❌ Birth year cannot be in the future!")
        raise typer.Exit(code=1)

    typer.echo(f"✅ Calculated Age: {age} years")

    # Check platform eligibility
    if age < min_age:
        typer.echo(f"⚠️ Access Denied: User is under {min_age}.")
    else:
        typer.echo(f"🎉 Access Granted: User meets the age requirement ({min_age}+).")

if __name__ == "__main__":
    typer.run(check_age)