# Enviar un email desde el webmail

Siempre desde el buzón de la pista (`correo_colaboraciones` o `correo_proveedores` de `CONFIG.md`). Antes de pulsar Enviar, comprueba **remitente**, destinatario, asunto y cuerpo.

## Gmail o Google Workspace
0. **La primera vez**: si CONFIG no dice si los dos correos son **cuentas distintas o un alias**, míralo antes de enviar: el selector de cuentas de Gmail (foto de arriba a la derecha) y Configuración → Cuentas → «Enviar como». Apúntalo en CONFIG (`/mail/u/N/` o alias) y mira si Gmail ya pone la firma sola en cada correo. Después, un email de prueba de cada correo al otro.
1. Abre `https://mail.google.com/mail/u/<N>/?fs=1&tf=cm&to=<email>&su=<asunto URL-encoded>`, con `<N>` el número de esa cuenta guardado en CONFIG (URL corta: no metas el cuerpo en la URL).
2. Con JS: cuerpo = `div[aria-label="Cuerpo del mensaje"]` (en inglés, `div[aria-label="Message Body"]`) → `focus()`, `document.execCommand('selectAll')`, `execCommand('delete')`, `execCommand('insertText', false, cuerpo)`. Espera ~4 s (autoguardado).
3. **Remitente**: si los dos correos están en la misma cuenta de Google (uno es alias «Enviar como»), elige en el campo "De" el de la pista antes de nada (clic en "De" → la dirección). Si son dos cuentas, cada una tiene su `/mail/u/<N>/` en CONFIG. Comprueba el remitente, el destinatario (`[email]`), el asunto (`input[name="subjectbox"]`) y el cuerpo. Después, clic en el botón cuyo aria-label empieza por "Enviar" (o "Send").
4. Un JS por email.
5. Responder en un hilo (seguimientos y acuses): abre el hilo, pulsa "Responder", y el cuerpo igual que en el paso 2.
6. **Envío programado** (cuando Ramon elige «Programar» en el informe): con el email listo, abre la flecha junto a «Enviar» → «Programar envío» → «Elegir fecha y hora» → el día de `programar_fecha` a las **9:30** → «Programar envío». Comprueba que aparece en la carpeta **Programados** y apúntalo en el registro como «programado DD-MM 9:30».

## Otro webmail (Arsys, Outlook, OX, Roundcube…), solo si algún día deja de entrar con Google
La primera vez, con Reino delante:
1. Abre el webmail (URL en CONFIG), comprueba que la sesión es la del correo de la pista.
2. Localiza con `find` o `read_page`: el botón de redactar, los campos Para y Asunto, el cuerpo (suele ser un `contenteditable` o un iframe) y el botón Enviar. Si el cuerpo es un editor enriquecido, usa `execCommand('insertText')` como en Gmail; si está en un iframe, entra en `iframe.contentDocument`.
3. Envía **un email de prueba al otro correo de Reino** y comprueba que llega bien (formato, firma, remitente).
4. **Guarda en CONFIG** (sección "Cómo enviar desde el webmail") la URL, los selectores y los pasos que han funcionado, para no tener que descubrirlos cada tanda.
5. Si no hay forma fiable de rellenar el cuerpo, deja los textos listos en `mensajes.md` y avisa a Reino. Alternativa: que el dominio pase a Google Workspace, o añadir el buzón a un Gmail con "Enviar como".

## Después de enviar
- Mira en **Enviados** que salió, desde la dirección correcta.
- Apunta fecha y hora en el registro de la pista, en `CONTACTOS.md` y en `METRICAS.md` (variante, tipo de destinatario).
