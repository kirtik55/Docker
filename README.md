# Docker Flask MySQL User Management

## Project Overview

A containerized user management dashboard built
using Python Flask, MySQL and phpMyAdmin.

The application demonstrates multi-container
deployment, database connectivity, persistent
storage and application troubleshooting.

## Technologies Used

- Docker
- Docker Compose
- Python 3.12
- Flask
- MySQL 8.4
- phpMyAdmin
- HTML and CSS
- Linux / Ubuntu WSL
- Git and GitHub

## Architecture

Browser --> Flask Application --> MySQL
Browser --> phpMyAdmin --> MySQL

All three containers communicate through
a custom Docker bridge network.

## Project Features

- Multi-container architecture
- Dynamic user dashboard
- MySQL database integration
- Database health checks
- Environment-based configuration
- Persistent Docker volumes
- Internal DNS resolution
- Database backup and restore
- Application log analysis
- Container failure troubleshooting

## Installation

Copy .env.example to .env and configure
your own database passwords.

Build and start the containers:

    sudo docker compose up -d --build

Check container status:

    sudo docker compose ps

## Application URLs

- Flask: http://localhost:5000
- phpMyAdmin: http://localhost:8080

## Database Setup

Open testdb in phpMyAdmin and execute:

    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100)
    );

## Troubleshooting

Check application logs:

    sudo docker compose logs --tail=50 web

Check database logs:

    sudo docker compose logs --tail=50 db

Check network configuration:

    sudo docker network inspect my-compose-app_mynet

## Practical Scenarios Completed

- Docker image pull failure troubleshooting
- MySQL authentication troubleshooting
- Python syntax error resolution
- Container recreation and volume preservation
- Docker DNS and port connectivity testing
- HTTP 200 application verification
- Database backup and restore of 13 records

## Author

Kirti Kulkarni

Application Support | Cloud | DevOps
