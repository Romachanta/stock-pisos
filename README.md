# Stock de pisos - Corralón San Pío

Página pública que abren los QR de la exhibición de pisos, cerámicas y porcelanatos.
Muestra si hay stock y cuántos m² libres quedan (descontado lo acopiado), si está en liquidación o si hay que consultar, y el precio final con IVA.

- `index.html`: la página.
- El stock y los precios los lee en vivo de Cuentas a Pagar (`/api/publico/stock-pisos`), que se actualiza con la importación diaria de Apollo.
- `data.json`: copia de respaldo, por si el sistema no contesta.
- `ajustes.json`: el umbral de liquidación en m² (`umbral`) y los modelos forzados (`forzar`: código → `"si"` siempre en liquidación, `"no"` nunca).

## Fotos de cada modelo

`imagenes.json` dice qué foto va con cada código. Son fotos de la pieza sacadas de la web
oficial de cada fábrica (Alberdi, Lourdes, Cerro Negro, Cañuelas, Tendenza, San Pietro, Vite,
Ilva) y se cargan desde ahí. Si una deja de cargar, la página muestra el dibujo de siempre.
Para rearmarlo: `python3 herramientas/armar_imagenes.py herramientas data.json imagenes.json`
(la lista de Alberdi se bajó de alberdi.com.ar el 12/12/2026). Modelo nuevo sin foto: agregar
su código en `MAPA` con la foto oficial del mismo diseño y color, y mirarla antes de subirla.
