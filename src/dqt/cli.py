import click
from dqt.subcmd import status
from pyspark.sql import SparkSession
from trino.dbapi import TrinoConnection

@click.command()
def dqt():
    """ Unified CLI for data query admin"""
    click.echo("Welcome to the Data Query Admin Tool (DQT) CLI!")
    click.echo("Use the subcommands to interact with Trino and Spark query engines.")
    click.echo("Available commands: status, cost, lineage, config")
    click.echo(" Initialize the CLI with Spark and Trino connections as env variables")
    click.echo("Example: export TRINO_HOST='localhost' TRINO_PORT=8080 SPARK_SESSION'")
    
    return
@dqt.command()
def config():
    """ Configure the data query admin tool """
    click.echo("Configuration options are not implemented yet.")

    return

@click.option('--spark', is_flag=True, help='Include Spark cost estimation')
@dqt.command()
def cost(spark: bool, query: str = None, ):
    """ Estimate cost of SQL queries in Trino and Spark """
    if not spark:
        click.echo("Cost estimation for Trino is not implemented yet.")
        return
    if spark:
        click.echo("Cost estimation for Spark is not implemented yet.")
        return
    pass
@dqt.command()
def lineage():
    """ Get lineage information for SQL queries """
    click.echo("Lineage information is not implemented yet.")
    return

@click.option('--spark', is_flag=True, help='Include Spark status')
@dqt.command()
def get_status(spark: bool):
    """ Get status of connected query engines"""
    try:
        if not spark:
            trinoStatus = status.get_trino_status()
            click.echo(
                "Trino Status:" + trinoStatus if trinoStatus else "Trino connection is not available."
            )
            return
        if spark:
            trinoStatus = status.get_trino_status()
            click.echo (
                "Trino Status:" + trinoStatus if trinoStatus else "Trino connection is not available."
            )
            sparkStatus = status.get_spark_status()
            click.echo (
                "Spark Status:" + sparkStatus if sparkStatus else "Spark connection is not available."
            )
            return
    except Exception as e:
        click.echo(f"An error occurred while fetching status: {str(e)}")
    




if __name__ == "__main__":
    dqt()