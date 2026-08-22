Recommended task list
1. Confirm client information
- Confirm business phone number
- Confirm email address
- Confirm office address
- Confirm office hours for each day
- Confirm accepted insurance plans
- Confirm session rates or approved wording
- Confirm booking/Headway URL
- Confirm social-media links
- Get the client’s preferred domain spelling
Keep these answers in one “Client Facts” document. Don’t rely on scattered texts and emails.
2. Collect missing assets
- Request the official logo
- Request Lilian’s approved headshot
- Confirm permission to use every photograph
- Replace the temporary hero image
- Obtain brand colors or approval for the current palette
- Record image sources and usage rights
The immediate technical issue is the missing assets/img/lilian-smith.webp, which is already referenced by the site.
3. Review content with the client
Have the client review one page at a time:
- Home
- Services
- Insurance and fees
- Contact
- Blog
- Privacy policy
- Error page
For every requested change, record:
- Page
- Exact text or image being changed
- Client’s requested replacement
- Status
- Date approved
Avoid accepting feedback like “make it pop.” Ask what outcome they want: warmer, more professional, easier to scan, more prominent booking action, and so on.
4. Handle legal and privacy items
- Have a qualified professional review the privacy policy
- Obtain or create the HIPAA Notice of Privacy Practices
- Decide whether Google Analytics should remain
- Consider self-hosting fonts
- Confirm no contact form collects health information
- Verify that the personal phone number appears nowhere
- Confirm the home-linked address is intended to be public
- Add an accessibility statement if desired
Treat these as client decisions requiring written approval—not assumptions you make as the developer.
5. Fix the project structure
- Update the README to match the actual seven-page site
- Remove references to nonexistent pages and functions
- Add the missing headshot
- Decide whether build.py remains the source of truth
- Stop editing generated HTML directly
- Run build.py after source changes
- Check generated files into Git
- Create a backup before major revisions
For this project, I recommend editing only build.py, CSS, JavaScript, and source images. Generated HTML should be treated as output.
6. Test before client review
- Run the local web server
- Test on desktop and mobile widths
- Click every navigation link
- Test every booking, email, phone, and social link
- Confirm the missing-image indicator never appears
- Test keyboard navigation
- Check heading order and image alt text
- Check the browser console for errors
- Validate the sitemap and redirects
- Test the 404 page
- Run Lighthouse or PageSpeed Insights
Local preview command:
cd C:\Users\ping2\Desktop\uigen\cardinalcounselingindiana
python -m http.server 8000
Then visit http://localhost:8000.
7. Client approval
- Deploy to a private or unindexed preview URL
- Send the client one review link
- Give them a feedback deadline
- Consolidate feedback into one revision round
- Complete agreed revisions
- Obtain written approval for content and launch
- Save the approved version with a Git tag
A useful approval message is:
Please confirm that the business details, wording, images, booking links, insurance information, and legal notices are accurate and approved for publication.

8. Launch
- Back up the old WordPress site
- Export any existing submissions or media
- Verify that email hosting will survive the migration
- Deploy the approved build
- Connect the custom domain
- Verify HTTPS
- Remove preview noindex headers
- Submit the sitemap to Google Search Console
- Test redirects from old URLs
- Test the live site on mobile and desktop
- Record the launch date and deployed Git commit
9. After launch
- Check the site after 24 hours
- Check again after one week
- Review analytics only if the client approved them
- Check for broken links monthly
- Update insurance, hours, and rates when they change
- Renew domain ownership and document who controls it
- Agree on a maintenance plan
A better client-management system
Use four simple documents:
1. Client Facts — authoritative business information.
2. Content Approval — each page and its approval status.
3. Task Tracker — owner, deadline, and status.
4. Decision Log — important choices such as analytics, privacy, and hosting.
Every task should have exactly one owner and one next action. For example:
Task	Owner	Status	Next action
Provide headshot	Client	Waiting	Client emails approved WebP/JPG
Add headshot	You	Blocked	Wait for approved image
Review privacy policy	Client/attorney	In review	Return approved text
Update README	You	Ready	Correct page inventory


Use only these statuses:
- Ready
- In progress
- Waiting on client
- Blocked
- Done
The main lesson is to separate three kinds of work: facts the client must confirm, implementation you control, and legal/business decisions that require professional or client approval. That keeps you from becoming responsible for decisions you were never qualified or authorized to make.