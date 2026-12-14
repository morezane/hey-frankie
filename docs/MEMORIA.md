# Memoria del proyecto "Hey Frankie!" (PirateBox)

Bitácora técnica de la personalización. Versión pública y sanitizada (sin credenciales ni datos de red sensibles).

---

## 1. Contexto del dispositivo

- **PirateBox** accesible por el host `piratebox.lan` (AP WiFi local).
- **SO:** MIPS, Linux 3.3.8, **lighttpd**, **Dropbear SSH**, **solo Python 2.7.3** (`/usr/bin/python`), shell busybox `ash`. **Sin RTC** (la fecha arranca en 1970).
- **WiFi:** SSID `Frankie`, abierta (sin clave).
- **Almacenamiento:** USB montado en `/mnt/usb/PirateBox`.
  - `/opt/piratebox/www` = document root de lighttpd.
  - `/opt/piratebox/share` → `/mnt/usb/PirateBox` (symlink).
  - `/Shared` → `share/Shared` → `/mnt/usb/PirateBox/Shared`.
  - `/content` → `share/content` → `/mnt/usb/PirateBox/content`.
  - `/board` → `share/board` → `/mnt/usb/PirateBox/board`.

## 2. Acceso y mantenimiento

- Acceso administrativo por **SSH** con un usuario dedicado. Las credenciales se gestionan fuera de este repositorio.
- Como respaldo de recuperación ante fallos críticos existe acceso por **consola serie** (útil si SSH o la red no levantan). No se documentan aquí credenciales ni métodos sensibles.
- Buenas prácticas: usar estos accesos solo dentro de la red local del dispositivo.

## 3. Transferencia de archivos

El equipo suele tener solo Python 2; se sirve desde el computador con Python 3 y se descarga con `wget` desde la PirateBox.

```bash
# En el computador, dentro del proyecto
python3 -m http.server 8000 --bind <IP-DEL-PC> --directory .

# En la PirateBox
cd /tmp
wget -qO archivo http://<IP-DEL-PC>:8000/archivo

# Detener el servidor
fuser -k 8000/tcp
```

> **Importante:** no usar `pkill -f "http.server 8000"`, porque puede matar la propia shell remota.

## 4. Portada (front page)

- Instalada en `/mnt/usb/PirateBox/content/index.html`: **autocontenida** (HTML + CSS + JS), sin CDN.
- Se sirve en `http://piratebox.lan/` (redirect) y `/content/`.
- Estética net-art/terminal: fondo oscuro, tipografía mono, verde neón, amarillo y rojo.
- Logo: **bombillo blanco con filamento ámbar sobre libros apilados**; título **"Hey Frankie!"**.
- Secciones: `INICIO / CHAT / ARCHIVOS / FORO / SUBIR / ACERCA`.
- Barra lateral: `RED//INFO`, `ESTADO//STATUS`, `VISITANTES//VISITS`, `REGLAS//RULES`.
- **Privacidad:** no se muestra la IP del AP en la portada (se quitó a propósito); se usa el host `piratebox.lan`.
- **Footer eliminado** por preferencia de diseño.

## 5. Foro (Kareha)

- Tema en `/mnt/usb/PirateBox/board/css/futaba.css`, reemplazado por `heyfrankie.css`.
- El CSS oculta el logo viejo y usa `::before` con `"Hey Frankie! :: board :: share freely"`.
- **Ojo:** `/board/` sirve el **`index.html` estático** (por `index-file.names`), no el script `kareha.pl`. La portada del foro se edita en ese HTML.
- **Viewport:** se añadió `<meta name="viewport" content="width=device-width, initial-scale=1" />` en:
  - `board/templates.pl` (páginas dinámicas generadas por `kareha.pl`),
  - `board/index.html` (portada estática del foro).
- **Responsive:** en `heyfrankie.css`, breakpoint `640px`: formulario de posteo apilado (tabla → bloques), inputs/textarea al 100%, imágenes sin flotar, `overflow-wrap` para nombres largos y espaciados compactos. El mismo tema se copió a `burichan.css`, `gurochan.css` y `photon.css`, así cualquier selector de estilo es también responsivo.
- Verificado **sin desbordamiento** a 390, 360 y 320 px.

## 6. Contador de visitas

- CGI en `/opt/piratebox/www/cgi-bin/visits.py` (propietario `nobody:nogroup`, `chmod 755`).
- Compatible Python 2/3, shebang `/usr/bin/python`.
- Persistencia en `/opt/piratebox/share/visits.count` (→ `/mnt/usb/PirateBox/visits.count`), iniciado en **0**.
- Verificado el incremento (1 → 2 → 3).

## 7. Biblioteca (`/Shared/`)

Se reestilizó el listado de archivos de lighttpd como **"Biblioteca"**, con el mismo lenguaje visual de la portada.

### 7.1 Configuración del dir-listing

En `/opt/piratebox/conf/lighttpd/lighttpd.conf`:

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

La cabecera y el pie de cada listado se inyectan desde **`HEADER.txt`** y **`README.txt`** de cada carpeta (se ocultan del listado). `HEADER.txt` abre `<div class="container"><div class="card">` y `README.txt` los cierra y añade el footer. **Hay que conservar esos `div` de cierre en el README.**

### 7.2 Cambios realizados

- **84 carpetas** en `/Shared/`; los 84 `HEADER.txt` eran idénticos y los 84 `README.txt` también (verificado por md5).
- Se reemplazaron **todos** por una cabecera y un pie unificados:
  - Cabecera: logo tipográfico `Hey Frankie!` + `PirateBox :: Biblioteca`, nav `INICIO/CHAT/ARCHIVOS/FORO/SUBIR/ACERCA` con pestaña activa.
  - Pie: `> Biblioteca Hey Frankie! | comparte libremente | sin internet, sin registros`.
- Se reemplazó `/content/css/page_style.css` (tema claro viejo) por el nuevo tema oscuro "biblioteca".
- El CSS incluye variables `:root`, borde rojo superior, scanlines, panel `BIBLIOTECA // LIBRARY` vía `.card::before`, tabla tipo catálogo/estantería, icono de libro dibujado en CSS (`td.n a::before`), hover y pie. **Sin JavaScript.**
- **Viewport:** se restauró `<meta name="viewport" content="width=device-width, initial-scale=1" />` en `HEADER.txt` (el original lo traía; al reemplazar la cabecera se perdió). Breakpoints: `820px` (oculta Fecha/Tipo) y `520px` (compacta nav, paddings y tipografía). Verificado **sin desbordamiento** a 390, 360 y 320 px.

## 8. Respaldos y restauración

| Elemento | Respaldo |
|---|---|
| CSS de archivos | `/mnt/usb/PirateBox/content/css/page_style.css.bak` |
| HEADER boilerplate original | `/mnt/usb/PirateBox/tmp/HEADER.txt.orig` |
| README boilerplate original | `/mnt/usb/PirateBox/tmp/README.txt.orig` |
| Portada original | `/mnt/usb/PirateBox/content/index.html.bak` |
| CSS foro original | `/mnt/usb/PirateBox/board/css/futaba.css.bak` |
| Template del foro | `/mnt/usb/PirateBox/board/templates.pl.bak` |
| Portada estática del foro | `/mnt/usb/PirateBox/board/index.html.bak` |
| CSS alternativos (originales) | `/mnt/usb/PirateBox/tmp/{burichan,gurochan,photon}.css.orig` |

```bash
# CSS de archivos
cp /mnt/usb/PirateBox/content/css/page_style.css.bak \
   /mnt/usb/PirateBox/content/css/page_style.css

# Cabeceras y pies originales en todas las carpetas
find /mnt/usb/PirateBox/Shared -name HEADER.txt \
  -exec cp -f /mnt/usb/PirateBox/tmp/HEADER.txt.orig {} \;
find /mnt/usb/PirateBox/Shared -name README.txt \
  -exec cp -f /mnt/usb/PirateBox/tmp/README.txt.orig {} \;

# Portada
cp /mnt/usb/PirateBox/content/index.html.bak /mnt/usb/PirateBox/content/index.html

# Foro (CSS, template y portada estática)
cp /mnt/usb/PirateBox/board/css/futaba.css.bak /mnt/usb/PirateBox/board/css/futaba.css
cp /mnt/usb/PirateBox/board/templates.pl.bak /mnt/usb/PirateBox/board/templates.pl
cp /mnt/usb/PirateBox/board/index.html.bak /mnt/usb/PirateBox/board/index.html

# CSS alternativos originales
for f in burichan gurochan photon; do
  cp /mnt/usb/PirateBox/tmp/$f.css.orig /mnt/usb/PirateBox/board/css/$f.css
done
```

## 9. Notas de seguridad

- Este repositorio **no contiene credenciales** (usuarios, claves, tokens ni configuración de acceso).
- No se publican detalles de accesos de recuperación ni de servicios administrativos.
- Si haces un fork, revisa tus propios respaldos antes de publicar: pueden contener configuración local.

---

_Fin de la memoria._
