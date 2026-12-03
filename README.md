# Catálogo de documentos administrativos

Aplicación local que muestra un catálogo simulado de documentos, permite filtrarlos por categoría y muestra el estado de la API. El frontend usa Nginx y consulta la API Flask a través de la red interna de Docker Compose. El frontend está disponible en `http://localhost:8080` y la API usa el puerto interno `5000`.

## Requisitos

- Git.
- Docker Desktop en ejecución, con Docker Compose.
- PowerShell y un navegador web.

## Configuración y ejecución

Clona el repositorio y abre su carpeta en PowerShell. Si todavía no existe un archivo `.env` local, créalo a partir de la plantilla:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
docker compose config
docker compose up -d --build
docker compose ps
```

La plantilla configura el puerto `8080`. El archivo `.env` queda en el equipo local y está excluido de Git mediante `.gitignore`. El repositorio incluye `.env.example` para reproducir la configuración.

## Pruebas y verificación

Comprueba que `api` y `frontend` aparezcan como `healthy` en `docker compose ps`. Abre `http://localhost:8080`, verifica que se muestre **API operativa** y selecciona **Compras**. Debe aparecer **Manual de compras**, versión `1.2`.

Para comprobar la API desde PowerShell:

```powershell
docker compose exec -T api python -c "from urllib.request import urlopen; print(urlopen('http://127.0.0.1:5000/health', timeout=5).read().decode())"
curl.exe -fsS "http://localhost:8080/api/documentos?categoria=Compras"
docker compose logs frontend api
```

Para detener el proyecto:

```powershell
docker compose down
```

## Integración continua

GitHub Actions valida `compose.yaml`, construye las imágenes, inicia ambos servicios, comprueba `/health` y el filtro **Compras**, y muestra el comando de despliegue simulado.