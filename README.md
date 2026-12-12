# Stock de pisos - Corralón San Pío

Página pública que abren los QR de la exhibición de pisos, cerámicas y porcelanatos.
Muestra si hay stock y cuántos m² libres quedan (descontado lo acopiado), si está en liquidación o si hay que consultar, y el precio final con IVA.

- `index.html`: la página.
- El stock y los precios los lee en vivo de Cuentas a Pagar (`/api/publico/stock-pisos`), que se actualiza con la importación diaria de Apollo.
- `data.json`: copia de respaldo, por si el sistema no contesta.
- `ajustes.json`: el umbral de liquidación en m² (`umbral`) y los modelos forzados (`forzar`: código → `"si"` siempre en liquidación, `"no"` nunca).
