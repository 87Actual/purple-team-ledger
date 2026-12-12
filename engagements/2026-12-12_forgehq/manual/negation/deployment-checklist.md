# Deployment Checklist — TrailMate

## GitHub
- [ ] Create a new GitHub repository for your project (e.g. from **github.com/new**).
- [ ] Add all files from the Package Files tab to the repository, keeping the filenames exactly as shown.
- [ ] Commit and push to the **main** branch.

## Vercel
- [ ] Go to **vercel.com/new** and import the GitHub repository.
- [ ] Deploy with the default static settings — no build command or output directory is required.
- [ ] Once deployed, open the live URL and confirm the app loads correctly on GitHub Pages.
- [ ] vercel.json is already included in the package to set caching headers for the service worker and manifest.

## Supabase
- [ ] Create a new project at **supabase.com/dashboard**.
- [ ] Open the Supabase SQL editor, paste the contents of **supabase.sql**, and run it.
- [ ] In Supabase, go to **Project Settings -> API** and copy your Project URL and anon public key.
- [ ] Paste those values into the SUPABASE_URL and SUPABASE_ANON_KEY constants in **app.js**, then uncomment the supabase-js script tag in **index.html**.
- [ ] Commit the change — Vercel will redeploy automatically.

## QA before launch
- [ ] Run the QA Test Script (QA & Troubleshooting tab)
- [ ] Complete the Mobile PWA Install Test
- [ ] Confirm the live URL works on both desktop and mobile
