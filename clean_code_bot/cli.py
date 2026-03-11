import click
import sys
from .analyzer import process_file

@click.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Path to save the cleaned source code.')
@click.option('--language', '-l', default='python', help='Target programming language (e.g., python, javascript).')
@click.option('--explain', '-e', is_flag=True, help='Print the full analysis and refactoring plan to the console.')
def run(input_file, output, language, explain):
    """The Clean Code Bot: Analyzes and refactors poorly written code."""
    try:
        process_file(input_file, output, language, explain)
    except Exception as e:
        click.echo(click.style(f"Error: {str(e)}", fg="red"), err=True)
        sys.exit(1)