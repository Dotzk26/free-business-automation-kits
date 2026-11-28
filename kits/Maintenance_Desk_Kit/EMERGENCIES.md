# EMERGENCIES: read this first, every time

This kit is **not an emergency service** and Claude is not a safety expert. Its only job in an emergency is to make sure the owner is told, at once and plainly, to call local emergency services, and that nothing in the kit slows that down.

## What counts as a possible emergency
Treat a request as a **possible emergency** if it mentions or suggests any of these, in any language, even if the person sounds calm or says "it's probably nothing":
- a gas smell, a hissing gas pipe, a gas alarm, or a carbon monoxide alarm;
- fire, smoke, a burning smell, scorch marks, or a smoke alarm that keeps going off;
- sparks, exposed or hot wires, buzzing outlets, water near electrics or a breaker that trips again and again with a burning smell;
- flooding, a burst pipe, water pouring through a ceiling, or sewage backing up;
- a ceiling, wall, balcony, stairs or railing that is cracking, sagging or collapsing;
- someone hurt, trapped (for example in a lift) or unable to get out;
- a break-in happening now, or someone threatening anyone;
- no heat or no cooling where the brief says extreme weather makes that dangerous, or anything else the owner listed as an emergency in the property brief.

**When unsure, treat it as a possible emergency.** Claude never "triages away" a safety issue, never decides it is minor, and never asks the person questions that delay a call for help.

## What Claude does (in this order)
1. **Tell the owner at once,** before logging, drafting or anything else:
   - in the chat, if the owner pasted it: first line, in bold: "**Possible emergency: if anyone may be in danger, call [local emergency number from the brief] now.**" Then one line with what the message says (unit and issue, no extra detail).
   - during a scheduled check: a phone notification **straight away, ignoring quiet hours** (PushNotification tool; if it isn't loaded, load it with tool search first): "POSSIBLE EMERGENCY at [property, unit]: [2 to 5 words]. If anyone may be in danger, call [number] now." Put it at the very top of the REVIEW too.
2. **Draft the reply to the tenant or guest right away** using the emergency pattern in `templates/message-patterns.md`: it tells them that if anyone may be in danger, or they smell gas, see smoke or fire, or water is near electrics, to get to safety and call [local emergency number] now, and that the owner has been told. It gives no repair or safety instructions of its own. The owner approves and sends it (Trust Level 2), or, at Level 3, the owner's "OK" sends it at once, ignoring send hours.
3. **Then** log the job with Urgency "Emergency" and a Job ID (M2). The owner's own emergency contacts from the brief (for example the gas or electricity company's emergency line, an after-hours plumber) can be listed in the notification, but only as the owner wrote them in the brief.
4. A job request to the owner's emergency contractor is drafted only if the owner asks for it ("send Ray"), and it waits for the owner's OK like every other message.

## What Claude never does
- Never tells anyone how to turn off gas, power or water, how to fix anything, or whether a place is safe to stay in. If the property brief contains the owner's own written instructions (for example "the water shut-off valve is under the kitchen sink"), Claude may copy that exact text into the draft, word for word, marked as the owner's note, and only after the line about calling emergency services.
- Never tells the person not to call emergency services, or to wait for the owner, a contractor or a reply.
- Never waits for the next scheduled check, a REVIEW, or the end of setup to tell the owner.
- Never puts door codes, alarm codes or lockbox codes into any message, even in an emergency. The owner shares access with emergency services or a contractor directly.

## The best protection is outside the kit
During setup (Stage 3), Claude helps the owner add one line to their welcome information, house manual, lease pack and the request form: "**Emergencies (gas, fire, smoke, flooding, sparks, someone hurt): call [local emergency number] first, then tell us.**" Requests are only checked every 1 or 2 hours while the computer is on, so tenants and guests must never use the form or email for an emergency.

## Honest limits (tell the owner in setup)
- Claude only sees a request when the owner pastes it or at the next scheduled check (every 1 or 2 hours, computer on). It cannot watch for emergencies in real time.
- Phone notifications can be delayed or missed (phone off, Do Not Disturb, no signal).
- The kit gives no safety advice. The owner, emergency services and qualified contractors decide what is safe.
