# Hey Frankie! — tema para PirateBox

> Modificación de entorno PirateBox.

Personalización completa de una PirateBox con estética **terminal / net-art**: fondo oscuro, tipografía monoespaciada y acentos neón. Incluye portada, tema del foro, listado de archivos tipo "biblioteca" y un contador de visitantes.

> Proyecto offline: pensado para una red WiFi local sin internet, sin registros y sin rastreo.

## Contenido

| Archivo | Qué es | Destino en la PirateBox |
|---|---|---|
| `index.html` | Portada autocontenida (sin CDN) | `/content/index.html` |
| `heyfrankie.css` | Tema del foro Kareha | `/board/css/futaba.css` |
| `page_style.css` | Tema "Biblioteca" del dir-listing | `/content/css/page_style.css` |
| `visits.py` | Contador de visitas (CGI) | `/cgi-bin/visits.py` |
| `library_header.txt` | Cabecera del dir-listing | `HEADER.txt` de `/Shared/` |
| `library_readme.txt` | Pie del dir-listing | `README.txt` de `/Shared/` |
| `docs/MEMORIA.md` | Bitácora técnica | — |
| `docs/dokuwiki_heyfrankie.txt` | Misma info en sintaxis DokuWiki | — |
| `patches/kareha-viewport.md` | Ajustes en el foro (viewport) | — |

## Características

- **Portada** autocontenida (HTML + CSS + JS en un solo archivo), sin dependencias externas.
- **Foro** (Kareha, modo futaba) reestilizado y **responsivo**.
- **Biblioteca**: los listados de `/Shared/` se ven como un catálogo, con iconos de libro dibujados en CSS.
- **Contador de visitas** persistente, compatible con Python 2 y 3.
- **Responsive** verificado sin desbordamiento horizontal a 390, 360 y 320 px.
- Sin JavaScript en las páginas de archivos; la portada es autocontenida.

## Instalación

1. Copia los archivos a sus destinos (ver tabla). Haz respaldo de los originales antes de reemplazar.
2. Habilita el dir-listing de lighttpd y apunta el CSS externo:

```
server.dir-listing = "enable"
dir-listing.external-css = "/content/css/page_style.css"
dir-listing.show-header = "enable"
dir-listing.encode-header = "disable"
dir-listing.hide-header-file = "enable"
dir-listing.show-readme = "enable"
dir-listing.encode-readme = "disable"
dir-listing.hide-readme-file = "enable"
dir-listing.set-footer = " "
```

3. Da permisos de ejecución al contador: `chmod 755 /cgi-bin/visits.py`.
4. Para el foro, aplica los ajustes de `patches/kareha-viewport.md` (viewport y CSS responsivo).

## Transferencia a la PirateBox

El equipo suele tener solo Python 2, así que se sirve desde el computador y se descarga con `wget`:

```bash
# En el computador, dentro de este repo
python3 -m http.server 8000 --bind <IP-DEL-PC> --directory .

# En la PirateBox
cd /tmp
wget -qO archivo http://<IP-DEL-PC>:8000/archivo

# Detener el servidor
fuser -k 8000/tcp
```

> Evita `pkill -f "http.server 8000"`: puede matar la propia shell remota.

## Notas

- `/board/` sirve el `index.html` **estático** de Kareha (por `index-file.names`), no el script en cada visita. La cabecera del foro se edita en ese HTML.
- Este repositorio **no incluye credenciales** ni datos de red sensibles.
- PirateBox y Kareha son proyectos independientes, con sus propias licencias.

## Licencia

El contenido original de este repositorio se publica bajo **MIT** (ver `LICENSE`). Las marcas y componentes de terceros (PirateBox, Kareha) conservan sus licencias originales.
