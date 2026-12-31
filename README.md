# DataCenter Venezuela · io.enven.org

Sitio estático multipágina para **GitHub Pages**, dominio `io.enven.org`.

```
index.html
servicios/       índice + 9 servicios
certificacion/   pilar + 4 páginas (DTX-1800, parámetros, fibra Tier 1/2, reportes y garantía)
sectores/        índice + 5 sectores
recursos/        índice + 4 notas técnicas
contacto/ · 404.html · sitemap.xml · robots.txt · CNAME
css/ js/ img/      (publicados: styles.min.css y main.min.js, minificados)
src/             código fuente legible (css y js); edite aquí y minifique
llms.txt         descripción del sitio para asistentes de IA
```

## Publicar
1. Suba el contenido a la raíz del repositorio de `io` (reemplaza la versión anterior) y conserve el `CNAME`.
2. Settings → Pages: rama `main`, carpeta `/ (root)`, dominio `io.enven.org`, Enforce HTTPS.
3. Los recursos (css/js/img) usan rutas relativas; los enlaces de navegación usan rutas desde la raíz, pensadas para el dominio.
   Para recorrer el sitio en local: `py -m http.server 8000` dentro de la carpeta y abrir `http://localhost:8000`.

## Después de publicar
Envíe `https://io.enven.org/sitemap.xml` en Search Console y solicite indexación de la portada, `/certificacion/` y `/servicios/`.

## Formulario
`FORM_ENDPOINT` en `src/js/main.js` (luego minificar) (Formspree). Asunto: «Solicitud de cotización - DataCenter Venezuela».

## Nota sobre la sección de certificación
Menciona equipos de la clase Fluke DTX-1800 / DSX / Versiv como ejemplo de capacidades. Ajuste los textos al equipo que realmente utilice y mantenga la calibración vigente.

## Minificar tras editar css/js
```
npx esbuild src/css/styles.css --minify --outfile=css/styles.min.css
npx esbuild src/js/main.js --minify --target=es2015 --outfile=js/main.min.js
```
Las páginas cargan solo los archivos `.min`; los de `src/` no se enlazan desde ninguna página.

## Imágenes
Las fotos se publican en WebP en dos tamaños (`-480` y `-800`) con `srcset`. Cada `<img>` lleva `alt`, `width`, `height`, `loading="lazy"` y `decoding="async"`. Las fotos de la galería son **ilustrativas** y así se rotulan; reemplácelas por fotos de obras propias cuando las tenga. La imagen para redes sociales es `img/og-image.jpg`.

## Cómo se edita este sitio

Las páginas HTML de este repositorio **se generan** desde un repositorio privado (`ENVEN000/generador-io`),
donde viven las plantillas, los datos del sitio (teléfono, WhatsApp, correo) y las fuentes de estilos y scripts.
No se editan a mano aquí: se cambia el generador, se ejecuta `python build.py` y se sube el resultado a este repositorio.
