# Configuración: Reino Selva, colaboraciones y proveedores

Viene ya con las respuestas del brief de Publiqo (07-12-2026). Lo que pone «(se rellena en el setup)» no se guarda en GitHub (es público): la skill se lo pregunta a Ramon la primera vez y lo guarda solo en su ordenador.

- version_datos: 2026-12-07   <!-- última entrada de plantilla/ACTUALIZACIONES.md aplicada a esta carpeta -->
- setup: pendiente   <!-- la skill lo cambia a «hecho DD-MM-AAAA» al acabar el setup inicial (§0) -->
- comprobacion_navegador: pendiente   <!-- repaso en Chrome antes de la primera tanda (§0, 1c); «ok DD-MM-AAAA» cuando todo funciona -->

## Modo de envío
- modo_envio: aprendizaje
  <!-- aprendizaje = los mensajes nuevos se le enseñan en el informe y salen cuando les da a «Enviar así» (o con su corrección).
       automatico  = los mensajes nuevos, seguimientos y acuses salen solos; las negociaciones siguen pasando siempre por él.
       Se pasa a automatico solo cuando Ramon dice que sí (la skill se lo propone tras 2 tandas seguidas sin correcciones). -->
- tandas_aprobadas_sin_cambios: 0
- ritmo: lunes a viernes, tanda completa · sábado y domingo, solo revisar respuestas
- quien_negocia: Ramon (contesta en el informe; nada que negocie sale sin su respuesta)

## Informe (artifact donde Ramon contesta)
- artifact_informe:   <!-- slug del artifact; se rellena solo la primera vez -->
- url_informe:

## Correos de envío (Arsys; Ramon los usa desde el webmail)
- webmail_url: https://serviciodecorreo.es/   (Roundcube; un buzón por sesión)
- como_cambiar_buzon:   <!-- recomendado: un perfil de Chrome por buzón (switch_browser); se apunta en el setup -->
- firma_automatica:   <!-- sí si la firma está en Configuración → Identidades de cada buzón -->
- envio_programado: no   <!-- Roundcube no suele permitirlo; «Programar» = recordatorio y se envía ese día -->

| Pista | Correo | Cómo se llega a él en el webmail | Nombre que firma |
|---|---|---|---|
| C · Colaboraciones | correo_colaboraciones: collabs@reinoselva.com | (se mira en el setup) | Ramon · Equipo REINO SELVA |
| P · Proveedores | correo_proveedores: shop@reinoselva.com | (se mira en el setup) | Ramon · Equipo REINO SELVA |

### Firma (texto plano)
La misma para los dos correos. El mensaje acaba con «Ramón» (en inglés, «Ray») y debajo va la firma de la empresa («Equipo REINO SELVA» con el aviso legal). **No se guarda en este repo**: en el setup se mira en el webmail (Configuración → Identidades); si no está, se le pide a Ramon y, con su permiso, se pone ahí para que salga sola.
```
(se rellena en el setup)
```

## Instagram y TikTok
- cuenta_dm: @reinoselva, para todas las marcas, también las de fuera de España (es la que más seguidores tiene; todo el setup en el mismo Chrome: webmail, Instagram, TikTok)
- tiktok: @reinoselva (solo para revisar si alguna marca escribe por ahí)
- dm_por_pista: 3   <!-- DMs nuevos por pista y tanda: 3 las dos primeras semanas (6 al día); 5 desde la tercera si no hay avisos (10 al día). Lo cambia la skill (§7) -->
- dm_inicio:   <!-- fecha de la primera tanda con DMs (DD-MM-AAAA) -->
- dm_ultimo_aviso:   <!-- fecha del último aviso o bloqueo de Instagram; vacío si nunca -->

## Datos para los mensajes (solo estos, nunca inventados)
- stats (con fecha; de los media kits de dic-2026, seguidores a 07-12-2026):
  - **Reino Selva** (español): **+115K seguidores en 3 redes** y **1,05 M de visualizaciones en 30 días**.
    - YouTube @ReinoSelva10: 55,2K suscriptores, 886 vídeos, 25,7K visualizaciones en 28 días.
    - Instagram @reinoselva: 40K seguidores (+2,7K en 30 días, +7,5 %), 740,5K visualizaciones en 30 días.
    - TikTok @reinoselva: 20,1K seguidores, 286,3K visualizaciones en 28 días.
  - **RayWild** (inglés): ~70K visualizaciones al mes (Instagram 65,2K, YouTube 5,1K); YouTube @raywild10 3,08K suscriptores y 564 vídeos; Instagram @raywild10 1.277 seguidores (+10,5 % en 30 días; el 96 % de las visualizaciones son de no seguidores).
  - Para los mensajes, lo fuerte es Reino Selva: «+115K seguidores y más de 1 millón de visualizaciones al mes», y RayWild como su canal en inglés con público global.
- audiencia (cómo describirla): Reino Selva, sobre todo España (57 %), Argentina (20 %) y México (8 %); el 77 % entre 25 y 54 años. RayWild, público angloparlante global (EE. UU., India, Australia, Reino Unido), sobre todo 25–44 años. Adultos con casa, jardín y mascotas. En frío, sin porcentajes: los detalles van en el media kit.
- presentación: las dos cuentas juntas (Reino Selva + RayWild), con Reino Selva (español) primero porque es la que más alcance tiene
- media_kit: <carpeta de la skill>/mediakit/: «Reino Selva - Media Kit 2026.pdf» (español) y «Ray Wild - Media Kit 2026.pdf» (inglés). Ver mediakit/LEEME.md.
- datos_si_piden_mas: el media kit se manda directamente. Seguidores y visualizaciones por red, países, edad y sexo, resultados de vídeos y capturas de estadísticas se pueden mandar, pero **preguntando antes a Ramon cada vez** (lo marcó en el brief, 07-12-2026)

## Pista C · Colaboraciones
- tarifas (todo + IVA): (se rellena en el setup; nunca en frío, solo si preguntan y con el OK de Ramon. Extras: versión en RayWild +30 %, uso en anuncios de la marca +30 %, exclusividad aparte)
- valor_minimo_producto: (se rellena en el setup; por debajo, solo de pago; en producto siempre contenido orgánico, nunca vídeo dedicado)
- comision_por_ventas: avisar a Ramon y lo decide él
- categorías que quiere: todas las del brief (reptiles, terrarios y acuarios; comida y pienso; plantas, sustratos y jardín; herramientas y construcción; maquinaria y vehículos de finca; cámaras, drones y fototrampeo; óptica; ropa y calzado outdoor y de trabajo; divulgación y plataformas de documentales; viajes y turismo de naturaleza; educación y juguetes para familias; seguros y veterinaria) + productos de limpieza. En general le vale cualquier marca salvo las vetadas.
- vetadas: alcohol, juego y apuestas, y marcas que vendan animales de captura salvaje
- marcas con las que ya ha trabajado: comidaparatortugas.com (Mazuri, semillas y flores; código REINOSELVA10, #publi) y DFT REPTILE (lámpara UVB en un vídeo en inglés). Ninguna grande de pago. No escribirles en frío.
- exclusividad: avisar a Ramon y lo decide él
- documentales: uno cada semana o cada 15 días. Próximo: Hillary, la tortuga cuello de serpiente argentina
- próximas series y proyectos: la laguna de Grandes Lagos; un viaje a las islas Galápagos; nuevos habitantes para La Várzea

## Pista P · Proveedores
- condiciones con DFT REPTILE: aún por concretar (brief, 07-12-2026). No sirve todavía de modelo: compara con el descuento mínimo de abajo
- países de los proveedores: España y cualquier país, mientras el producto llegue bien (brief)
- categorías que quiere en la tienda: todas: comida y pienso (reptiles y tortugas, perros y gatos), acuarios y peces, terrarios y decoración, iluminación y calefacción, estanques y jardín acuático, plantas vivas, sustratos, suplementos y vitaminas, higiene y cuidado, accesorios y juguetes, aves y pequeños mamíferos
- otros productos y marcas que ya usa y querría vender: (no lo dijo; preguntar cuando haga falta)
- marcas o productos vetados: los mismos que en colaboraciones (alcohol, juego, animales de captura salvaje)
- descuento mínimo sobre PVP: (se rellena en el setup)
- si no hacen envío directo: avisar a Ramon y lo valora
- quién pasa los pedidos al proveedor y cómo: que sea automático si se puede → preguntar siempre a cada proveedor si puede recibir los pedidos solos (integración con Shopify, app de dropshipping, API o email automático)
- forma de pago a proveedores: pedido a pedido
- contenido que ofrece a cambio de producto para los vídeos: lo decide Ramon en cada caso, según quién sea y cuánto envíe → siempre como decisión en el informe
- datos de la empresa para altas de distribuidor: los da Ramon cada vez

## Cómo enviar desde el webmail
<!-- URL, selectores y pasos que han funcionado (se rellena en el setup; references/enviar-email.md) -->
