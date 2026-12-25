# Python ofensivo

Ejercicios de seguridad ofensiva con Python 3.12.

## Escáner de puertos

`escaner-puertos.py` comprueba qué puertos TCP están abiertos en un equipo.

```bash
uv run escaner-puertos.py -t 127.0.0.1 -p 1-1000
```

| Opción | Descripción | Ejemplo |
| --- | --- | --- |
| `-t`, `--target` | Equipo que se analiza | `127.0.0.1` |
| `-p`, `--port` | Un puerto, un rango o una lista | `80`, `1-1000`, `22,80,443` |

Solo se muestran los puertos abiertos. Los cerrados o filtrados no aparecen.
