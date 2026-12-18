# 6. Contact form (optional)

Your Contact page already lists your professional links and CV, and that's enough for most employers. If you also want a message form, use Google Forms.

## Make the form

1. Go to [Google Forms](https://forms.google.com) with a **personal** Google account. University accounts often block people outside the university from filling in forms.
2. Create a form with three questions: **Name** (short answer), **Email** (short answer, with response validation set to "Email"), and **Message** (paragraph). Make all three required.
3. Open **Settings > Responses**:
   - Turn **off** "Restrict to users in ..." if you see it, so anyone can reply.
   - Set **Collect email addresses** to "Do not collect", because you already ask for it.
4. Open the **Responses** tab, click the three dots and turn on **Get email notifications for new responses**.
5. Click **Send**, choose the link icon, and copy the short `forms.gle` link.

## Add it to your site

In `_pages/contact.md`, find the comment block at the bottom. Replace it with:

```liquid
{% include google-form title="Send me a message" src="https://forms.gle/YOUR-FORM-ID" height="800" %}
```

Commit, then test it yourself in a private browser window. Check that the notification email arrives.

**Next:** [Changing the look](07-changing-the-look.md)
