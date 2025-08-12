Data Query Tools (dqt)
The Data Query Tools (dqt) library is a unified command-line interface (CLI) for data engineers and administrators. It provides a modular suite of tools that simplify the administration of data query engines like Trino, Spark, and Snowflake. It addresses the common pain points of managing complex configurations, tracking costs, and ensuring data governance in a multi-engine environment.

Key Features
Unified CLI: A single, consistent command-line interface for managing multiple data query engines.

Declarative Configuration: Use a single YAML file to define and apply configurations to a cluster.

Cost and Resource Management: Track and analyze the cost of running queries, providing visibility and control to administrators.

Data Lineage and Governance: Parse SQL queries and build a data lineage graph for governance and data quality checks.

Unified Monitoring: Provide a high-level, multi-engine view of cluster status and query metrics.

Version Control: The tool is designed to be easily integrated into a CI/CD pipeline, with a focus on Configuration as Code and version control.

Design & Architecture
Problem Statement
Managing data query engines is a complex task. Administrators have to deal with different command-line tools, configuration files, and APIs for each engine. This leads to a lack of consistency, increased operational overhead, and a high risk of human error.

Solution Overview
The dqt library solves this problem by providing a single, unified interface for data query engine administration. It is a Python-based CLI that is modular and extensible, with each subcommand acting as a standalone tool for a specific task.

Architecture Flow
The architecture is a top-down, hierarchical model. The root command (dqt) acts as a parent for all other commands, which are organized into logical subcommands.

+----------------+          +-----------------+          +-----------------+
| User           | ---->    | Root Command    | ---->    | Subcommand      |
| (CLI)          |          | (dqt)           |          | (e.g., config)  |
+----------------+          +-------+---------+          +-----------------+
      |                           |                           |
      | (1) Command Line          | (2) Route to              | (3) Execute logic
      V                           V                           V
+----------------+          +-----------------+          +-----------------+
| Data Query     | <----    | Subcommand      | <----    | Nested Command  |
| Engine         |          | (e.g., cost)    |          | (e.g., dqt config apply) |
| (API)          |          +-----------------+          +-----------------+
Core Subcommands
dqt config: The configuration management tool. It reads declarative YAML files, validates them against a schema, and applies them to the target cluster.

dqt cost: The cost and resource management tool. It tracks and analyzes the cost of running queries, providing a high-level view of cost per query, cost per user, or cost per department.

dqt lineage: The data lineage and governance tool. It parses SQL queries and builds a data lineage graph.

dqt status: The monitoring and diagnostics tool. It provides a unified, multi-engine view of cluster status, query metrics, and resource usage.

Getting Started
Prerequisites
Python 3.8+ with pip.

A data query engine (e.g., Trino, Spark, Snowflake) with API access configured.

A cloud environment (e.g., AWS, Azure, GCP) with API access configured.

Installation
Clone the Repository:
git clone https://github.com/<your-username>/data-query-tools.git
cd data-query-tools

Install Dependencies:
pip install -r requirements.txt

Run the CLI:
dqt --help

Contributing
This is an open-source project, and contributions are highly welcome. To get started:

Fork this repository.

Clone your forked repository to your local machine.

Create a new branch for your feature or bug fix.

Submit a pull request to the main branch with a clear description of your changes.

License
This project is licensed under the Apache 2.0 License.