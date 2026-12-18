# 4. Adding your CV

Your CV lives inside your repository, so the link always works. Don't link to OneDrive or Google Drive. Last year many of those links asked employers to sign in.

## Steps

1. Export your CV as a PDF. Name it `Firstname-Surname-CV.pdf`.
2. In your repository, open `assets/downloads`, click **Add file > Upload files**, drag the PDF in and commit.
3. In `_config.yml`, set:
   ```yaml
   cv: "/assets/downloads/Firstname-Surname-CV.pdf"
   ```
4. Commit. **Download my CV** buttons appear on your Home, About and Contact pages.

To update your CV later, upload a new file with **the same name**. That replaces the old one, and every button keeps working.

## Keep the public version safe

A CV on a website can be read by anyone. For the public version:

- **Remove** your home address, phone number and date of birth.
- Keep your name, town or region, LinkedIn and portfolio links.
- Put full contact details only on versions you send directly to an employer.

**Next:** [Images and video](05-images-and-video.md)
