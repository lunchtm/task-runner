# Task Runner

Ejecutor de tareas automáticas con scheduling y detección de eventos.

## Características

- **Scheduling**: Ejecutar tareas en intervalos (cada X minutos/horas)
- **Eventos**: Ejecutar automáticamente cuando cambian archivos
- **Cola de tareas**: Con reintento automático en caso de fallos
- **CLI**: Gestión fácil de tareas desde línea de comandos

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
# Agendar una tarea
python cli.py schedule <nombre> --interval 60

# Ejecutar una tarea
python cli.py run <nombre>

# Listar tareas
python cli.py list

# Cancelar una tarea
python cli.py cancel <nombre>
```
