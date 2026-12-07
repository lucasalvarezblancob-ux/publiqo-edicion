# Enviar un email

Los correos de Reino (`correo_colaboraciones` y `correo_proveedores` de CONFIG) están alojados en **Arsys** (el dominio tiene el correo en `mx.serviciodecorreo.es`) y **Ramon los lee en Outlook** (Lucas, 07-12-2026).
Outlook es una aplicación de escritorio y desde Chrome no se maneja, así que **se envía desde el webmail del mismo buzón** en su Chrome. Si Outlook usa **IMAP**, todo lo que se envía y se recibe por el webmail aparece igual en su Outlook (Enviados incluidos).
Antes de pulsar Enviar, comprueba siempre **remitente**, destinatario, asunto y cuerpo.

## Primera vez (en el setup, con Ramon delante)
1. **IMAP o POP.** Pregúntale cómo está configurado Outlook o mira con él Archivo → Configuración de la cuenta. Con **POP**, Outlook puede bajarse los correos y borrarlos del servidor: el webmail no vería las respuestas de las marcas ni lo enviado desde Outlook. En ese caso, antes de empezar, que en Outlook se marque «Dejar una copia de los mensajes en el servidor» o que se pase la cuenta a IMAP (lo hace él o Lucas). Apúntalo en CONFIG (`outlook_conexion`).
2. **Webmail.** Abre con él el webmail de Arsys de su buzón (la dirección se la da Arsys; si no la sabe, en el panel de Arsys → Correo → Webmail). Que **inicie sesión él** (nunca escribas tú la contraseña). Apunta la URL en CONFIG (`webmail_url`).
3. **Los dos correos.** Si collabs@ y shop@ son buzones distintos, mira si el webmail deja usar los dos en la misma sesión (añadir otra cuenta, identidades o elegir el remitente en «De»). Si no deja, usa **un perfil de Chrome por buzón**, cada uno con la extensión de Claude conectada, y cambia con `switch_browser`. Apunta en CONFIG cómo se cambia de uno a otro (`como_cambiar_buzon`).
4. **Pasos que funcionan.** Localiza con `find` o `read_page` el botón de redactar, los campos Para y Asunto, el cuerpo (suele ser un `contenteditable` o un iframe: entra en `iframe.contentDocument`) y el botón Enviar. Si el cuerpo es un editor enriquecido, `execCommand('insertText', false, cuerpo)`. Guarda en CONFIG («Cómo enviar desde el webmail») la URL, los selectores y los pasos, para no tener que descubrirlos cada tanda.
5. **Firma.** Pídele que te enseñe la firma de Outlook (Archivo → Opciones → Correo → Firmas) o la del webmail si tiene una, y guárdala en CONFIG. El webmail **no pone la firma de Outlook**: hay que pegarla en cada email, salvo que el webmail tenga la suya activada.
6. **Prueba.** Un email de prueba de cada correo al otro: comprueba que llega bien (remitente, formato, firma) y que **en Outlook sale en Enviados**.
7. **Envío programado.** Mira si el webmail tiene «Enviar más tarde» o «Programar envío» y apúntalo (`envio_programado: sí/no`).

## Cada email
1. Abre el webmail del buzón de la pista (CONFIG → `webmail_url`; cambia de buzón como diga `como_cambiar_buzon`) y comprueba que la sesión es la de ese correo.
2. Redacta con los pasos guardados en CONFIG: Para, Asunto, cuerpo (texto plano) y, al final, «Ramon» + la firma.
3. Comprueba remitente, destinatario, asunto y cuerpo, y pulsa Enviar. Un email por llamada de JS.
4. Responder en un hilo (seguimientos y acuses): abre el mensaje de la marca en la bandeja, «Responder», y el cuerpo igual que en el paso 2.
5. **Programar** (cuando Ramon elige «Programar» en el informe): si el webmail lo permite, el día de `programar_fecha` a las **9:30** y comprueba que queda programado; si no, apúntalo en ⏰ Recordatorios de PLAN.md con esa fecha y se envía en la primera tanda de ese día.
6. **Revisar respuestas y Enviados** (§2 y la comprobación de duplicados): en la bandeja de entrada y en Enviados del webmail de cada buzón, con su buscador.

## Si el webmail no deja enviar de forma fiable
Deja los textos listos en el informe y en `mensajes.md` y avisa a Ramon, que los envía desde Outlook. Alternativa a medio plazo: pasar el correo a Google Workspace o a Microsoft 365 (se manejan bien desde Chrome).

## Gmail (solo si algún día pasa los correos a Google)
1. Abre `https://mail.google.com/mail/u/<N>/?fs=1&tf=cm&to=<email>&su=<asunto URL-encoded>`, con `<N>` el número de esa cuenta guardado en CONFIG (URL corta: no metas el cuerpo en la URL).
2. Con JS: cuerpo = `div[aria-label="Cuerpo del mensaje"]` (en inglés, `div[aria-label="Message Body"]`) → `focus()`, `document.execCommand('selectAll')`, `execCommand('delete')`, `execCommand('insertText', false, cuerpo)`. Espera ~4 s (autoguardado).
3. **Remitente**: si los dos correos están en la misma cuenta de Google (uno es alias «Enviar como»), elige en el campo "De" el de la pista antes de nada (clic en "De" → la dirección). Si son dos cuentas, cada una tiene su `/mail/u/<N>/` en CONFIG. Comprueba el remitente, el destinatario (`[email]`), el asunto (`input[name="subjectbox"]`) y el cuerpo. Después, clic en el botón cuyo aria-label empieza por "Enviar" (o "Send").
4. Un JS por email.
5. Responder en un hilo (seguimientos y acuses): abre el hilo, pulsa "Responder", y el cuerpo igual que en el paso 2.
6. **Envío programado** (cuando Ramon elige «Programar» en el informe): con el email listo, abre la flecha junto a «Enviar» → «Programar envío» → «Elegir fecha y hora» → el día de `programar_fecha` a las **9:30** → «Programar envío». Comprueba que aparece en la carpeta **Programados** y apúntalo en el registro como «programado DD-MM 9:30».
