# Enviar un email

Los correos de Reino (`correo_colaboraciones` y `correo_proveedores` de CONFIG) están alojados en **Arsys** y Ramon los usa desde su **webmail, https://serviciodecorreo.es/** (es un **Roundcube**) (Lucas, 07-12-2026). Se envía desde ahí, en su Chrome.
Antes de pulsar Enviar, comprueba siempre **remitente**, destinatario, asunto y cuerpo.

## Primera vez (en el setup, con Ramon delante)
1. **Sesión.** Abre https://serviciodecorreo.es/ y que **inicie sesión él** (nunca escribas tú la contraseña). Arriba a la derecha sale el correo con el que ha entrado.
2. **Los dos correos.** Roundcube abre **un buzón por sesión**: si entra con collabs@ en una pestaña y luego con shop@ en otra, la segunda cierra la primera. Para tener los dos abiertos a la vez:
   - **Recomendado: un perfil de Chrome por buzón** (p. ej. «Reino · Colaboraciones» y «Reino · Tienda»), con la extensión de Claude conectada en los dos, y en cada uno su sesión de serviciodecorreo.es. Instagram y TikTok, en el de colaboraciones. Se cambia con `switch_browser` (Ramon pulsa Connect la primera vez).
   - Si prefiere un solo perfil, cada vez que toque el otro buzón tendrá que cerrar sesión y entrar él: más lento; mejor el anterior.
   Apunta en CONFIG cómo quedó (`como_cambiar_buzon`).
3. **Firma.** Mira en Configuración → Identidades si cada correo tiene la firma. Si no la tiene, pídele permiso para ponerla ahí (con «Ramon» encima): así sale sola en cada email y no hay que pegarla. Si prefiere no tocarlo, se pega en cada email. Apúntalo (`firma_automatica: sí/no`).
4. **Modo del editor.** En Configuración → Preferencias → Redactar mensajes, comprueba que se redacta en **texto plano** (no HTML). Si está en HTML, pídele permiso para cambiarlo o usa el método HTML de abajo.
5. **Prueba.** Un email de prueba de cada correo al otro: que llega bien (remitente, formato, firma) y que sale en **Enviados**.
6. **Programar.** Roundcube no suele permitir programar envíos: «Programar» en el informe = ⏰ recordatorio en PLAN.md y se envía en la primera tanda de ese día (`envio_programado: no`, salvo que veas la opción).
7. Guarda en CONFIG («Cómo enviar desde el webmail») lo que haya funcionado, para no descubrirlo cada tanda.

## Cada email (Roundcube)
1. Estás en el perfil/sesión del buzón de la pista (compruébalo arriba a la derecha).
2. Abre `https://serviciodecorreo.es/?_task=mail&_action=compose&_to=<email>&_subject=<asunto URL-encoded>` (si no rellena Para o Asunto, rellénalos a mano: `input` de Para y `#compose-subject`).
3. Cuerpo, en texto plano: `const t=document.querySelector('#composebody'); t.focus(); t.value=cuerpo; t.dispatchEvent(new Event('input',{bubbles:true}));`. Si la firma sale sola, el cuerpo va **sin** firma (solo hasta «Ramon»), y comprueba que la firma queda debajo una sola vez. Si el editor es HTML (TinyMCE, dentro de un iframe), usa `iframe.contentDocument.body` + `execCommand('insertText', false, cuerpo)`.
4. Comprueba remitente (campo «De»), destinatario, asunto y cuerpo con `zoom`, y pulsa **Enviar**. Espera a que salga el aviso de «Mensaje enviado». Un email por llamada de JS.
4b. **Adjuntar el media kit** (solo si lo piden): en la pantalla de redactar, «Adjuntar» y sube el PDF con `file_upload` (ruta absoluta del PDF en `mediakit/` de esta skill). Espera a que termine de subir antes de enviar.
5. **Responder** (seguimientos y acuses): abre el mensaje de la marca en la Bandeja de entrada → «Responder», y el cuerpo igual que en el paso 3 (el texto citado queda debajo).
6. **Revisar respuestas y Enviados** (§2 y la comprobación de duplicados): buscador de arriba en Bandeja de entrada y en **Enviados** de cada buzón (por dominio y por nombre de la marca). Mira también **Spam**/«Correo no deseado»: a veces las respuestas caen ahí.

## Si el webmail no deja enviar de forma fiable
Deja los textos listos en el informe y en `mensajes.md` y avisa a Ramon, que los envía él. Alternativa a medio plazo: pasar el correo a Google Workspace o Microsoft 365.

## Gmail (solo si algún día pasa los correos a Google)
1. Abre `https://mail.google.com/mail/u/<N>/?fs=1&tf=cm&to=<email>&su=<asunto URL-encoded>`, con `<N>` el número de esa cuenta guardado en CONFIG (URL corta: no metas el cuerpo en la URL).
2. Con JS: cuerpo = `div[aria-label="Cuerpo del mensaje"]` (en inglés, `div[aria-label="Message Body"]`) → `focus()`, `document.execCommand('selectAll')`, `execCommand('delete')`, `execCommand('insertText', false, cuerpo)`. Espera ~4 s (autoguardado).
3. **Remitente**: si los dos correos están en la misma cuenta de Google (uno es alias «Enviar como»), elige en el campo "De" el de la pista antes de nada (clic en "De" → la dirección). Si son dos cuentas, cada una tiene su `/mail/u/<N>/` en CONFIG. Comprueba el remitente, el destinatario (`[email]`), el asunto (`input[name="subjectbox"]`) y el cuerpo. Después, clic en el botón cuyo aria-label empieza por "Enviar" (o "Send").
4. Un JS por email.
5. Responder en un hilo (seguimientos y acuses): abre el hilo, pulsa "Responder", y el cuerpo igual que en el paso 2.
6. **Envío programado** (cuando Ramon elige «Programar» en el informe): con el email listo, abre la flecha junto a «Enviar» → «Programar envío» → «Elegir fecha y hora» → el día de `programar_fecha` a las **9:30** → «Programar envío». Comprueba que aparece en la carpeta **Programados** y apúntalo en el registro como «programado DD-MM 9:30».
