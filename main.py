import typer

def main(name: str):
  print(f"Thanks {name} for your response!")

if __name__ == "__main__":
    typer.run(main)