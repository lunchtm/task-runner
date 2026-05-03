"""
Task Runner - CLI para ejecutar tareas automaticas
"""
import click
import json
import os
from pathlib import Path
from typing import Optional

TASKS_FILE = "tasks.json"

def get_tasks():
    """Carga las tareas desde el archivo"""
    if Path(TASKS_FILE).exists():
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_tasks(tasks):
    """Guarda las tareas en el archivo"""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

@click.group()
def cli():
    """Task Runner - Ejecutor de tareas automaticas"""
    pass

@cli.command()
@click.argument("name")
@click.option("--interval", "-i", type=int, required=True, help="Intervalo en minutos")
@click.option("--command", "-c", required=True, help="Comando a ejecutar")
def schedule(name: str, interval: int, command: str):
    """Agenda una tarea para ejecutarse periodicamente"""
    tasks = get_tasks()
    tasks[name] = {
        "command": command,
        "interval": interval,
        "status": "active"
    }
    save_tasks(tasks)
    click.echo(f"[OK] Tarea '{name}' agendada cada {interval} minutos")

@cli.command()
@click.argument("name")
def run(name: str):
    """Ejecuta una tarea inmediatamente"""
    tasks = get_tasks()
    if name not in tasks:
        click.echo(f"[ERROR] Tarea '{name}' no encontrada")
        return
    
    import subprocess
    cmd = tasks[name]["command"]
    click.echo(f"[RUN] Ejecutando: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    click.echo(result.stdout or result.stderr)

@cli.command()
def list():
    """Lista todas las tareas"""
    tasks = get_tasks()
    if not tasks:
        click.echo("[INFO] No hay tareas agendadas")
        return
    
    for name, task in tasks.items():
        click.echo(f"- {name}: {task['command']} (cada {task['interval']} min) [{task['status']}]")

@cli.command()
@click.argument("name")
def cancel(name: str):
    """Cancela una tarea"""
    tasks = get_tasks()
    if name in tasks:
        tasks[name]["status"] = "cancelled"
        save_tasks(tasks)
        click.echo(f"[OK] Tarea '{name}' cancelada")
    else:
        click.echo(f"[ERROR] Tarea '{name}' no encontrada")

@cli.command()
def start():
    """Inicia el scheduler de tareas"""
    click.echo("[INFO] Iniciando scheduler...")
    tasks = get_tasks()
    import time
    while True:
        for name, task in tasks.items():
            if task.get("status") == "active":
                click.echo(f"[SCHEDULE] Ejecutando {name}...")
                run(name)
        time.sleep(60)

if __name__ == "__main__":
    cli()