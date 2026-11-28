# Repair request form (Google Forms): text, setup steps and the "email me each response" script

Claude adapts this text to the owner's properties and language in setup Stage 2, then guides the owner click by click. The owner creates the form in their own Google account. Claude never creates, edits or shares the form unless a tool in this session can and the owner says yes.

---

## 1. The form text (copy into Google Forms)

**Form title:** Repair request: [business or property name]

**Form description (at the top, keep the emergency line first):**
> **Emergencies (gas smell, fire or smoke, flooding, sparks or burning smell, someone hurt): call [local emergency number] first, then tell us.**
> This form is for repairs and maintenance. It is checked during [business hours, for example 8 AM to 6 PM, every day]. We'll reply to the email you give below.

**Questions** (type in brackets; * = required):
1. Your first name * [Short answer]
2. Your email (we'll reply here) * [Short answer, with response validation: Text, Email]
3. Property * [Dropdown: [list each property exactly as in the Units tab]]
4. Unit or room * [Dropdown: [list each unit], or Short answer]
5. What's the problem? * [Paragraph] Help text: "What's broken or not working, and where exactly?"
6. When did it start? [Short answer] Help text: "For example: this morning, 3 days ago."
7. How much is it affecting you? [Multiple choice: "I can't use something important (for example no water, no heating or cooling, a door that won't lock)" · "It's a problem but I can manage for now" · "It's minor, whenever suits"]
8. Best times for someone to come [Paragraph] Help text: "Days and times that work for you."
9. Anything we should know before visiting? [Paragraph] Help text: "For example pets at home, a gate, parking." (Optional. The owner decides whether to keep this question.)
10. Photos [Short answer] Help text: "Paste a link to photos, or reply to our email with photos attached." (See note on file uploads below.)

**Confirmation message (Settings, Presentation):**
> Thanks, we've received your request. We'll reply by email. If this becomes an emergency (gas, fire, smoke, flooding, sparks, someone hurt), call [local emergency number] now.

**Notes for the owner:**
- Don't add questions about who lives in the unit, family, age, health, nationality or similar. Keep it about the repair (fair housing).
- Don't ask for door codes, alarm codes or Wi-Fi passwords in the form.
- **File upload questions** only work if the person signs in with a Google account, and the files go into your Drive. Many tenants and guests won't have that, so the form asks for a link or an email reply instead. Add a File upload question only if you're happy with that limit.
- Question 7 is how the person feels about it. Claude still sets the urgency from the problem itself and your brief, and runs the emergency check on every answer.

---

## 2. Create the form (owner clicks; Claude guides)
1. Go to **forms.google.com** signed in with the account that will receive the requests. Click **Blank form**.
2. Type the title and description. Add each question with the type shown (the **+** button), and mark the required ones.
3. For question 2: click the three dots on the question, **Response validation**, choose Text, Email.
4. **Settings** (top): under Responses, turn off "Collect email addresses" (question 2 already asks), and leave "Limit to 1 response" off so people don't need to sign in.
5. **Send** (top right), the link icon, **Shorten URL**, Copy. This is the link for tenants and guests.

---

## 3. Option A (recommended): "email me each response" script
This small script runs in the owner's own Google account and emails every new response, with all the answers, to the owner's Gmail with the subject **Repair request (form)**. Then Claude finds form requests at each desk check like any email. The owner pastes it and authorizes it themselves; Claude never asks for or types any password.

1. In the form, click the three dots (top right), **Script editor** (or **Apps Script**).
2. Delete what's in the editor and paste exactly this:

```javascript
function onFormSubmit(e) {
  var lines = e.response.getItemResponses().map(function (r) {
    return r.getItem().getTitle() + ': ' + r.getResponse();
  });
  MailApp.sendEmail(
    Session.getEffectiveUser().getEmail(),
    'Repair request (form)',
    lines.join('\n') + '\n\nSent by your repair request form.'
  );
}
```

3. Click the **Save** icon. Name the project "Repair form email".
4. On the left, click the **clock icon (Triggers)**, then **Add trigger** (bottom right). Choose: function `onFormSubmit`, event source **From form**, event type **On form submit**. Click **Save**.
5. Google asks for permission: choose the same account, and if it shows "Google hasn't verified this app", that's normal for a script you made yourself: click **Advanced**, then **Go to Repair form email**, then **Allow**. (It's your own script in your own account.)
6. Send one test response through the form link. Within a minute an email "Repair request (form)" should arrive in Gmail. Claude finds it together with you.

If anything fails: HELP.md, "Form responses aren't reaching Gmail".
To stop it later: Script editor, Triggers, delete the trigger (the owner does this).

---

## 4. Option B: Claude reads the response sheet
In the form, **Responses**, **Link to Sheets**, create a new spreadsheet (owner's click). If a tool in this session can read Google Sheets, Claude reads new rows at each check, read only, and never edits that sheet. Test it once in setup.

---

## 5. "How to report a repair" text (for the welcome message, house manual or lease pack)
> **Emergencies first:** for gas smell, fire or smoke, flooding, sparks or a burning smell, or if anyone is hurt, call **[local emergency number]** first, then tell us.
> **Repairs and maintenance:** use our repair form: [short form link] (or email [address]). Please say what's wrong, where, since when, and the best times to visit. Photos help.
> We'll confirm we've received it and let you know what happens next.

For short-term rental guests, the owner can paste a shorter version into their house manual or check-in message. Claude never posts it on any platform; the owner does.
