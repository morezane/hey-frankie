# Ajustes para el foro (Kareha)

El tema `heyfrankie.css` ya incluye el responsive (breakpoint `640px`). Para que el móvil lo aproveche hay que declarar el viewport.

## 1. Páginas dinámicas — `board/templates.pl`

Dentro del bloque `<head>`, justo después de la meta de contenido:

```html
<meta http-equiv="Content-Type" content="text/html;charset=<const CHARSET>" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
```

## 2. Portada estática — `board/index.html`

`/board/` sirve el `index.html` **estático** (por `index-file.names`), no el script `kareha.pl`. Añade la misma meta después de su `Content-Type`:

```html
<meta http-equiv="Content-Type" content="text/html;charset=utf-8" /> <meta name="viewport" content="width=device-width, initial-scale=1" />
```

## 3. Instalar el tema

```bash
cp heyfrankie.css /board/css/futaba.css
cp heyfrankie.css /board/css/heyfrankie.css
# Opcional: unificar los estilos alternativos
for f in burichan gurochan photon; do cp heyfrankie.css /board/css/$f.css; done
```

## 4. Verificar

```bash
curl -s http://piratebox.lan/board/ | grep -o viewport      # debe aparecer
curl -s http://piratebox.lan/board/css/futaba.css | grep -c "max-width:640px"
```

Si el foro no cambia, recarga forzada (el CSS puede estar en caché unos segundos).
